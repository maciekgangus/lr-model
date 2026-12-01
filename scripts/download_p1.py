#!/usr/bin/env python3
"""P1 download list — next round after P0 (see docs/data-catalog.md and
docs/data-download-report.md for the full picture).

Two kinds of entries:

* ``P1_NEW`` — genuinely new sources. Entries with ``"from": <p0-name>`` clone
  that P0 spec and only override ``name``/``cap`` (bigger subset of a mega-set);
  the rest are plain specs (handler ``record`` = register status/URL only).
* ``P1_UPGRADES`` — extra notes merged into existing P0 record entries
  (registration URLs etc.), so ``--list`` and REGISTRY.md carry the details.

This does NOT download anything unless you run it: it extends
``scripts/download_p0.py``'s SOURCES and calls its main().

Usage:
    uv run --with huggingface_hub --with datasets python scripts/download_p1.py -- --list
    uv run --with huggingface_hub --with datasets python scripts/download_p1.py -- --only mlt2019,docatlas_subset_xl
"""

from __future__ import annotations

import sys
from pathlib import Path

# --- new sources -----------------------------------------------------------
P1_NEW: list[dict] = [
    {
        "name": "docatlas_subset_xl",
        "from": "docatlas_subset",
        "cap": 5000,
        "notes": "bigger docatlas cap for thin languages (hu/sk/nl/...)",
    },
    {
        "name": "synthdog_subset_xl",
        "from": "synthdog_subset",
        "cap": 10000,
        "notes": "bigger synthetic scene-text cap (all 30 langs)",
    },
    {
        "name": "icdar2025_mlt_stdr",
        "handler": "record",
        "status": "TODO",
        "notes": "ICDAR 2025 MLT-STDR: 10 Indic languages, word-level language-ID task; "
        "val set open: https://ilocr.iiit.ac.in/",
        "license": "research",
    },
    {
        "name": "textocr_images",
        "handler": "record",
        "status": "TODO",
        "notes": "TextOCR images live in Open Images V7 (annotations already in textocr_en); "
        "fetch via OIDv7: https://storage.googleapis.com/openimages/",
        "license": "cc-by-4.0",
    },
]

# --- enriched notes for P0 record entries ----------------------------------
P1_UPGRADES: dict[str, str] = {
    "mlt2017": "register at rrc.cvc.uab.es; downloads: https://rrc.cvc.uab.es/?ch=8&com=downloads "
    "(9 langs, word-level language tags, ~12 GB)",
    "mlt2019": "register at rrc.cvc.uab.es; downloads: https://rrc.cvc.uab.es/?ch=15&com=downloads "
    "(10 langs incl. ar/bn/hi, ~12 GB real + 400k synth); synth HF mirror: "
    "gas.graviti.com/dataset/graviti/MLT2019",
    "pero_haczech_cs": "LINDAT registration: https://lindat.mff.cuni.cz/repository/xmlui/handle/11234/1-4734 "
    "(CC BY-NC-SA 4.0 — train only, no redistribution)",
    "scut_hccdoc_zh": "signed agreement + encrypted train set: "
    "https://github.com/HCIILAB/SCUT-HCCDoc_Dataset_Release (12,253 camera-captured zh docs)",
    "khayyam_fa": "Harvard Dataverse + GitHub mirror (44K fa words / 400 writers)",
    "nust_uhwr_ur": "Zenodo (search 'NUST-UHWR', 7,401 ur lines / 80,059 words); HF mirror: nubuwwat/khatt-urdu",
    "iiit_indic_hw_words": "official form: https://cvit.iiit.ac.in/research/projects/cvit-projects/iiit-indic-hw-words "
    "(HF mirror already used: evanilalitha/IIIT-INDIC-HW-WILD)",
    # gated HF repos already recorded in P0; auto-download once HF_TOKEN is set:
    "ivrit_ai_he": "gated=auto; accept card + set HF_TOKEN to download (he line-level benchmark)",
    "viet_htr_vi": "gated=manual, CC BY-NC-ND (5CD-AI/VietHTR-Line, 60k vi lines) — train only",
}


def apply_p1(dp0) -> list[str]:
    """Merge P1 into download_p0.SOURCES in place. Returns added source names."""
    existing = {s["name"]: s for s in dp0.SOURCES}
    added: list[str] = []
    for spec in P1_NEW:
        name = spec["name"]
        if name in existing:
            continue
        if "from" in spec:
            base = existing[spec["from"]]
            new = dict(base)
            new["name"] = name
            new["cap"] = spec.get("cap", base.get("cap"))
            if spec.get("notes"):
                new["notes"] = spec["notes"]
            dp0.SOURCES.append(new)
        else:
            dp0.SOURCES.append({k: v for k, v in spec.items() if k != "from"})
        existing[name] = dp0.SOURCES[-1]
        added.append(name)
    for name, extra in P1_UPGRADES.items():
        if name in existing:
            cur = existing[name]
            if extra not in cur.get("notes", ""):
                cur["notes"] = (cur.get("notes", "") + " | " + extra).strip(" |")
    return added


def main() -> int:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import download_p0 as dp0

    if sys.argv[1:2] == ["--"]:  # allow `download_p1.py -- --list`
        del sys.argv[1]
    added = apply_p1(dp0)
    print(f"P1 applied — new sources: {added}")
    return dp0.main()


if __name__ == "__main__":
    raise SystemExit(main())
