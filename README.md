<img src="assets/icon.svg" width="64" height="64" alt="">

# LR model

Rozpoznawanie języka z tekstu pisanego na obrazach — OCR, który zamiast tekstu
zwraca **język**, w jakim tekst jest napisany. Cel: 25+ języków (europejskie + azjatyckie),
dane in the wild (notatki odręczne, tablice, szyldy, bilboardy, książki).

Pełny plan: [PLAN.md](PLAN.md) · katalog datasetów: [docs/data-catalog.md](docs/data-catalog.md)

## Quickstart

```bash
make setup        # uv sync --extra dev (środowisko lekkie, bez ML)
make setup-ml     # + torch / paddleocr — na maszynie z GPU
python download.py  # pobierz dane P0 (72+ GB; opcje: --list, --only, --budget-gb; szczegóły w docs/DOWNLOADING.md)
python scripts/download_p1.py -- --list   # kolejna runda źródeł (P1: rejestracje/gated/większe capy)
make data         # zbuduj manifest danych (data/processed/manifest.jsonl)
make splits       # split train/val/test per źródło (bez leakage) + balans klas
make augment      # augmentacja inpaintingowa próbki manifestu -> rows/augmented.jsonl
make lint         # ruff check + format check
make test         # pytest
make train        # trening baseline CNN (configs/example.yaml)
make train-paddle # model B: PaddleOCR backbone bez dekodera (configs/paddle.yaml)
make eval         # ewaluacja: macro-F1, per-language F1, confusion.png
make serve        # demo API (FastAPI)
```

Trening end-to-end na wynajętym GPU (per-sekunda): `bash scripts/gpu_run.sh` — szczegóły w [docs/GPU-RUN.md](docs/GPU-RUN.md).

## Struktura

```
configs/            # YAML-e eksperymentów
src/lr_model/
  data/             # loadery, manifesty, split train/val/test
  augment/          # detekcja OCR -> inpainting -> render tekstu
  models/           # baseline CNN, PaddleOCR bez dekodera, lekkie ViT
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
