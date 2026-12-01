#!/usr/bin/env python3
"""Measure training throughput on this machine -> time estimate per epoch.

Three numbers decide epoch time = N_train / min(loader, gpu):

* ``gpu``    — train steps/s per model on synthetic uint8 batches (bf16 autocast,
               channels_last), i.e. the ceiling if data were free;
* ``cold``   — rows/s for full preprocessing from original images (decode +
               quad crop + fold + letterbox), per source, with a process pool —
               this is the one-time cost of ``make cache`` (or every epoch
               without the cache);
* ``cached`` — rows/s for the cached path (decode 384px JPEG + train augment).

Run: ``uv run python scripts/benchmark.py [--models baseline_cnn,hgnetv2]``
Writes ``experiments/benchmark.json``.
"""

from __future__ import annotations

import argparse
import json
import os
import random
import sys
import time
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "src"))

import cv2  # noqa: E402
import numpy as np  # noqa: E402

from lr_model.data.build_manifest import MANIFEST_PATH, PROCESSED_DIR  # noqa: E402
from lr_model.data.dataset import augment_uint8  # noqa: E402
from lr_model.data.preprocess import preprocess_row  # noqa: E402

SIZE = 384


def _cold(row: dict) -> float:
    t = time.perf_counter()
    img = preprocess_row(row, PROCESSED_DIR, SIZE)
    if img is not None:  # include the cache's JPEG encode cost
        cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, 93])
    return time.perf_counter() - t


def _cached(blob: bytes) -> float:
    t = time.perf_counter()
    img = cv2.imdecode(np.frombuffer(blob, np.uint8), cv2.IMREAD_COLOR)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    augment_uint8(img, np.random.default_rng())
    return time.perf_counter() - t


def bench_gpu(models: list[str], steps: int, size: int) -> dict:
    import torch
    import torch.nn.functional as F

    from lr_model.models.build import build_model

    torch.backends.cudnn.benchmark = True
    out = {}
    for name in models:
        bs = 128 if name == "baseline_cnn" else 64
        model = build_model(
            {"name": name, "num_classes": 30, "pretrained": False, "image_size": size}
        )
        model = model.cuda().to(memory_format=torch.channels_last).train()
        opt = torch.optim.AdamW(model.parameters(), lr=1e-4)
        x = torch.randint(0, 255, (bs, 3, size, size), dtype=torch.uint8, device="cuda")
        x = x.contiguous(memory_format=torch.channels_last)
        y = torch.randint(0, 30, (bs,), device="cuda")

        def step(model=model, opt=opt):
            with torch.autocast("cuda", dtype=torch.bfloat16):
                logits = model(x)
            loss = F.cross_entropy(logits.float(), y)
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()

        for _ in range(10):
            step()
        torch.cuda.synchronize()
        torch.cuda.reset_peak_memory_stats()
        t = time.perf_counter()
        for _ in range(steps):
            step()
        torch.cuda.synchronize()
        dt = time.perf_counter() - t
        out[name] = {
            "batch_size": bs,
            "img_s": round(steps * bs / dt, 1),
            "peak_mem_gb": round(torch.cuda.max_memory_allocated() / 1e9, 2),
            "params_m": round(sum(p.numel() for p in model.parameters()) / 1e6, 2),
        }
        print(f"gpu {name}: {out[name]}", flush=True)
        del model, opt
        torch.cuda.empty_cache()
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--models", default="baseline_cnn,hgnetv2,mobilevit")
    ap.add_argument("--steps", type=int, default=50)
    ap.add_argument("--per-source", type=int, default=150, help="rows sampled per source")
    ap.add_argument("--workers", type=int, default=12)
    ap.add_argument("--skip-gpu", action="store_true")
    args = ap.parse_args(argv)

    result: dict = {"workers": args.workers, "size": SIZE}
    if not args.skip_gpu:
        result["gpu"] = bench_gpu(args.models.split(","), args.steps, SIZE)

    rows = [json.loads(line) for line in MANIFEST_PATH.open(encoding="utf-8") if line.strip()]
    by_src: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by_src[r["source"]].append(r)
    rng = random.Random(0)
    sample = []
    for src, rs in by_src.items():
        sample.extend(rng.sample(rs, min(args.per_source, len(rs))))
    rng.shuffle(sample)

    # cold path: per-row CPU seconds (single core), then wall rate with the pool
    with Pool(args.workers) as pool:
        t = time.perf_counter()
        secs = pool.map(_cold, sample, chunksize=8)
        wall = time.perf_counter() - t
    per_src_ms: dict[str, list[float]] = defaultdict(list)
    for r, s in zip(sample, secs):
        per_src_ms[r["source"]].append(s * 1000)
    src_ms = {s: round(float(np.mean(v)), 2) for s, v in per_src_ms.items()}
    # manifest-weighted mean CPU cost per row
    total = sum(len(v) for v in by_src.values())
    w_ms = sum(src_ms[s] * len(by_src[s]) / total for s in src_ms)
    result["cold"] = {
        "sample_rows": len(sample),
        "pool_rows_s_sample": round(len(sample) / wall, 1),
        "weighted_ms_per_row_1core": round(w_ms, 2),
        "est_rows_s_pool": round(args.workers * 1000 / w_ms, 1),
        "per_source_ms": dict(sorted(src_ms.items(), key=lambda kv: -kv[1])),
    }
    print(f"cold: {json.dumps({k: v for k, v in result['cold'].items() if k != 'per_source_ms'})}")

    # cached path: 384px JPEG decode + augment
    blobs = []
    for r in sample[:500]:
        img = preprocess_row(r, PROCESSED_DIR, SIZE)
        if img is not None:
            blobs.append(cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, 93])[1].tobytes())
    with Pool(args.workers) as pool:
        t = time.perf_counter()
        csecs = pool.map(_cached, blobs * 4, chunksize=32)
        cwall = time.perf_counter() - t
    result["cached"] = {
        "ms_per_row_1core": round(float(np.mean(csecs)) * 1000, 2),
        "pool_rows_s": round(len(csecs) / cwall, 1),
    }
    print(f"cached: {result['cached']}")
    out = REPO_ROOT / "experiments" / "benchmark.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"-> {out}")
    return 0


if __name__ == "__main__":
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    raise SystemExit(main())
