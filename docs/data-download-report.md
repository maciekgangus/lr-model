# Data download report — P0 v1 corpus (LR model)

Date: 2026-11-28 · Downloader: `scripts/download_p0.py` (idempotent/resumable; state in
`data/raw/state.json`, registry in `data/raw/REGISTRY.md`) · Manifest: `make data` →
`data/processed/manifest.jsonl`.

## TL;DR

- **Total on disk: 72.8 GB** (budget was 80 GB; raw archives + normalized images + manifest).
- **Manifest rows: 301,460**, 0 invalid, 0 duplicates; schema validated by
  `tests/test_data_manifest.py` (44 tests pass).
- **All 30 target languages covered — 0 missing.**
- Every OK source verified: 5/5 sampled images per source decode with PIL and match the
  manifest `width`/`height` (33 sources, 0 bad decodes).

## What was downloaded

| group | sources | rows | size |
|---|---|---|---|
| Mega-sets as subsets | docatlas_instruct (per-lang cap 1200 via datasets-server `/filter`, 30 langs), Synthdog-Multilingual-100 (cap 2500/lang, 15 langs reached before budget; chained tar shards) | 54,497 | 8.4 GB |
| Handwriting lines/words/pages (HF) | IAM-line (en), RIMES-2011-line (fr), CASIA-HWDB2-line (zh), KHATT lines + paragraphs (ar), thai (th), de (fhswf), et (Rahvusarhiiv), cs synth, hi lines, vi lines, tr/it words, pt images, ko notes, he chars, kmnist (ja), pl samogita pages, da DiEm + aarhus, el greek-ocr-lines, rukopys (uk, word regions), HWR200 (ru pages), IIIT-INDIC-HW-WILD (hi words) | ~193,000 | ~13 GB |
| Scene text in the wild (word-level boxes) | ICDAR2015 (mirror dlxjj, 12k word quads), HierText (mirror 1398listener + GT from google-research-datasets, 20k word quads), Total-Text (8k word polygons→quads), COCO-Text (9k word boxes) + COCO-Text v2 STR (6k), EvArEST (ar scene pages) | 55,014 | ~3.9 GB |
| Recorded only | TextOCR annotations (jsons kept, images from OpenImages), gated/BLOCKED/NEEDS-REGISTRATION/TODO sets | — | 0.3 GB |

Row types: line/word datasets → one row per image; MLT/scene word-level sets → one row per
word box (`boxes` = quad in the page image, image path shared); page datasets → one row per page.

## Per-language row counts (manifest.jsonl)

| lang | rows | lang | rows | lang | rows |
|---|---|---|---|---|---|
| en | 67,617 | sv | 125 | zh | 14,651 |
| pl | 804 | da | 7,614 | ja | 32,592 |
| de | 13,452 | fi | 126 | ko | 2,610 |
| fr | 9,136 | et | 20,095 | hi | 18,600 |
| es | 361 | lt | 142 | th | 14,533 |
| it | 626 | ru | 6,190 | vi | 7,179 |
| pt | 267 | uk | 11,703 | ar | 18,784 |
| nl | 121 | bg | 5,114 | he | 9,069 |
| cs | 14,626 | el | 13,036 | | |
| sk | 102 | tr | 12,030 | | |
| hu | 38 | ro | 117 | | |

Missing of the 30: **none**. Thinnest classes (by design — small open sets exist): hu 38,
sk 102, nl 121, sv 125, fi 126, ro 117, lt 142, es 361, pt 267, pl 804 — all still covered by
docatlas pages; see "next downloads" for more.

## Blockers / not downloaded (see REGISTRY.md for full table)

- **GATED** (no HF_TOKEN in env): `ivrit-ai/hebrew-handwriting-ocr-benchmark` (he lines),
  `5CD-AI/VietHTR-Line` (60k vi lines). Re-run with `HF_TOKEN=...` to fetch.
- **BLOCKED**: `interfaze-ai/ocr-mlt-50m` — HF repo is a placeholder (50-row sample, all card
  links dead; the real 50.2M pairs / ~2.3 TB are not publicly hosted). rrc.cvc.uab.es refused
  direct connections (bot-block) — used HF mirrors `dlxjj/ICDAR2015`, `1398listener/Hiertext`.
- **NEEDS-REGISTRATION** (RRC account, exact URLs in REGISTRY): ICDAR 2017 MLT ch=8
  (`https://rrc.cvc.uab.es/?ch=8&com=downloads`, word-level language tags, 9 langs),
  ICDAR 2019 MLT ch=15 (`?ch=15&com=downloads`, 10 langs incl. ar/bn/hi + 400k synthetic;
  synth mirror https://gas.graviti.com/dataset/graviti/MLT2019).
- **TODO**: PERO/HaCzech (cs, LINDAT registration), SCUT-HCCDoc (zh camera docs, signed form),
  Khayyam (fa), NUST-UHWR (ur), IIIT-INDIC-HW-WORDS official form (mirror used).
- **SKIPPED**: tadad/kat57-ground-truth (no per-row language column).
- TextOCR: annotations-only (images live in OpenImages V7, too big to mirror).

## Next downloads (priority order)

1. MLT-2019 ch=15 (RRC account) — biggest single win: 10 languages in-the-wild with word-level
   language tags, incl. ar/bn/hi; MLT-2017 ch=8 likewise.
2. Gated HF sets with HF_TOKEN: ivrit-ai (he lines ~10k), 5CD-AI/VietHTR-Line (vi 60k),
   Bhashini Bharat-Scene-Text (bn/hi/ta… scene).
3. Thin European languages via HF search per language (pl cs sk hu ro nl sv fi lt es pt):
   e.g. Roboflow Universe sign/scene sets, or more docatlas/Synthdog cap raise (currently
   1200/2500 per lang — budget headroom exists after pruning synthdog shards in
   `data/raw/synthdog_subset/`).
4. SCUT-HCCDoc (zh in-the-wild camera docs) via signed form; COCO-Text official images
   (cocodataset.org, val2014 13 GB) to join the COCO-Text word boxes to full photos.
5. HWR200 remaining shards (hwr200_20_39.zip … 45 GB total) for more ru pages.

## Reproducing

```bash
uv run --with huggingface_hub --with datasets python scripts/download_p0.py   # resumable
uv run python -m lr_model.data.build_manifest                                # == make data
uv run pytest -q                                                             # manifest tests included
```
