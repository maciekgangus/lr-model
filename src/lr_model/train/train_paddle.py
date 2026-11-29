"""Paddle-native training for model B (PaddleOCR backbone, no decoder).

Same data/splits as the torch loop, but the model lives in paddle. All
paddle imports are lazy — module imports fine without the ``ml`` extra.

Run on the GPU box:
    uv run python -m lr_model.train.train_paddle --config configs/paddle.yaml
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from lr_model.train.train import EXPERIMENTS, REPO_ROOT, TrainConfig


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", default="configs/paddle.yaml")
    ap.add_argument("--run-name", default=None)
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args(argv)

    cfg = TrainConfig.from_yaml(args.config, run_name=args.run_name or "paddle")
    if args.smoke:
        cfg.train.update(
            {"epochs": 1, "max_train_samples": 256, "batch_size": 32, "num_workers": 0}
        )
        cfg.run_name += "-smoke"

    try:
        import numpy as np
        import paddle
    except ImportError as e:
        raise SystemExit(
            "paddle is not installed here — run on the GPU box: 'uv sync --extra dev --extra ml'"
        ) from e

    from lr_model.data.dataset import label_map, load_split
    from lr_model.data.splits import SPLITS_DIR
    from lr_model.models.paddle_backbone import PaddleBackboneClassifier

    paddle.seed(cfg.seed)
    splits_dir = Path(cfg.data["splits_dir"])
    if not splits_dir.is_absolute():
        splits_dir = REPO_ROOT / splits_dir
    size = cfg.data.get("image_size", 384)
    langs = label_map()

    def rows_to_arrays(rows):
        xs, ys = [], []
        import cv2

        for r in rows:
            img = cv2.imread(str(SPLITS_DIR.parent / r["image"]))
            if img is None:
                continue
            img = cv2.cvtColor(cv2.resize(img, (size, size)), cv2.COLOR_BGR2RGB)
            xs.append(img.astype(np.float32).transpose(2, 0, 1) / 255.0)
            ys.append(langs.get(r["language"], -1))
        return np.stack(xs), np.array(ys, dtype=np.int64)

    train_rows = load_split(splits_dir / "train.jsonl")
    val_rows = load_split(splits_dir / "val.jsonl")
    if cfg.train.get("max_train_samples"):
        train_rows = train_rows[: cfg.train["max_train_samples"]]
    x_train, y_train = rows_to_arrays(train_rows)
    x_val, y_val = rows_to_arrays(val_rows)

    model = PaddleBackboneClassifier(num_classes=cfg.model.get("num_classes", 30))
    opt = paddle.optimizer.AdamW(
        learning_rate=cfg.train["lr"],
        weight_decay=cfg.train.get("weight_decay", 1e-4),
        parameters=model.parameters(),
    )

    run_dir = EXPERIMENTS / cfg.run_name
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "config.json").write_text(json.dumps(cfg.to_dict(), indent=2), encoding="utf-8")
    (run_dir / "label_map.json").write_text(json.dumps(langs, indent=2), encoding="utf-8")

    bs = cfg.train["batch_size"]
    best = -1.0
    t0 = time.time()
    with (run_dir / "metrics.jsonl").open("w", encoding="utf-8") as mf:
        for epoch in range(cfg.train["epochs"]):
            model.train()
            perm = np.random.default_rng(cfg.seed + epoch).permutation(len(x_train))
            running = 0.0
            for i in range(0, len(perm), bs):
                idx = perm[i : i + bs]
                xb = paddle.to_tensor(x_train[idx])
                yb = paddle.to_tensor(y_train[idx])
                out = model(xb)["lang"]
                loss = paddle.nn.functional.cross_entropy(out, yb)
                loss.backward()
                opt.step()
                opt.clear_grad()
                running += float(loss)
            model.eval()
            with paddle.no_grad():
                pred = model(paddle.to_tensor(x_val))["lang"].argmax(1).numpy()
            acc = float((pred == y_val).mean())
            rec = {
                "epoch": epoch,
                "train_loss": running / max(len(perm) // bs, 1),
                "val_acc": acc,
                "secs": round(time.time() - t0, 1),
            }
            mf.write(json.dumps(rec) + "\n")
            print(json.dumps(rec), flush=True)
            paddle.save(
                {"model": model.state_dict(), "config": cfg.to_dict(), "langs": langs},
                run_dir / f"epoch{epoch}.pdparams",
            )
            if acc > best:
                best = acc
                paddle.save(
                    {"model": model.state_dict(), "config": cfg.to_dict(), "langs": langs},
                    run_dir / "best.pdparams",
                )
    print(f"done: best val acc={best:.4f} -> {run_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
