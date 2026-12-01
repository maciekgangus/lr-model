<img src="assets/icon.svg" width="64" height="64" alt="">

# LR model

Rozpoznawanie języka z tekstu pisanego na obrazach — OCR, który zamiast tekstu
zwraca **język**, w jakim tekst jest napisany. Cel: 25+ języków (europejskie + azjatyckie),
dane in the wild (notatki odręczne, tablice, szyldy, bilboardy, książki).

Pełny plan: [PLAN.md](PLAN.md) · katalog datasetów: [docs/data-catalog.md](docs/data-catalog.md)

## Quickstart

```bash
make setup        # uv sync --extra dev (środowisko lekkie, bez ML)
make setup-ml     # + torch / timm / fastapi — na maszynie z GPU
python download.py  # pobierz dane P0 (72+ GB; opcje: --list, --only, --budget-gb; szczegóły w docs/DOWNLOADING.md)
python scripts/download_p1.py --list   # kolejna runda źródeł (P1: rejestracje/gated/większe capy)
make data         # zbuduj manifest danych (data/processed/manifest.jsonl)
make augment      # (opcjonalnie) augmentacja inpaintingowa -> wiersze source=augmented (tylko train)
make splits       # split train/val/test per źródło i per strona (bez leakage) + cap 20k / język
make cache        # jednorazowy resize obrazów do 384 px (szybkie epoki)
make lint         # ruff check + format check
make test         # pytest
make smoke        # 1-epokowy test całego toru treningowego
make bench        # pomiar img/s (GPU + ładowanie danych) -> experiments/benchmark.json
make train        # model A: baseline CNN (configs/example.yaml)
make train-hgnet  # model B: PP-HGNetV2-B4, rodzina backbone'u PP-OCRv5 (configs/hgnetv2.yaml)
make train-mobilevit  # model C: MobileViTv2 (configs/mobilevit.yaml)
make eval         # ewaluacja: macro-F1, per-language F1, per-source acc, confusion.png
make serve        # demo API (FastAPI, MODEL_DIR=experiments/<run>)
```

Trening lokalny i estymata czasu: [docs/LOCAL-TRAINING.md](docs/LOCAL-TRAINING.md).
Trening end-to-end na wynajętym GPU (per-sekunda): `bash scripts/gpu_run.sh` — szczegóły w [docs/GPU-RUN.md](docs/GPU-RUN.md).
Albo interaktywnie: [notebooks/train.ipynb](notebooks/train.ipynb) — notebook odpalający skrypty `.py` krok po kroku (dane pobierasz sam: `python download.py`).

## Struktura

```
configs/            # YAML-e eksperymentów
src/lr_model/
  data/             # loadery, manifesty, split train/val/test
  augment/          # detekcja OCR -> inpainting -> render tekstu
  models/           # baseline CNN, PP-HGNetV2 (model B), MobileViT
  train/ eval/      # pętla treningowa / ewaluacja
  api/              # FastAPI demo
data/               # gitignored — dane przez DVC / HF datasets
docs/               # PLAN, katalog datasetów, research
tests/
```

## Dane

Dane nie są w repo (`.gitignore`). Źródła i licencje: [docs/data-catalog.md](docs/data-catalog.md).
Treningowe zbiory buduje `make data` z manifestu `data/processed/manifest.jsonl`.

## Licencja

MIT — [LICENSE](LICENSE)

Created in [T3 Code](https://t3.codes).
