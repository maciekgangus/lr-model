# Trening na wynajętym GPU (per-sekunda)

Założenie: instancja GPU (RunPod / Vast.ai / Lambda / GCP spot) jest płatna za
sekundę, więc **jeden skrypt robi wszystko end-to-end i kończy pracę** —
artefakty pakuje do `artifacts.tar.gz`, który ściągasz, a instancję wyłączasz.

## Szybki start

```bash
# na świeżej maszynie Ubuntu z GPU (CUDA 12.x):
git clone git@github.com:maciekgangus/lr-model.git && cd lr-model
bash scripts/gpu_run.sh                          # pełny run: download P0+P1 -> data -> splits -> augment -> train -> eval
bash scripts/gpu_run.sh --skip-download          # gdy dane już są na wolumenie
bash scripts/gpu_run.sh --smoke                  # 1 epoka, 256 próbek — test pipeline'u
COST_PER_HOUR=2.5 BUDGET_GB=80 bash scripts/gpu_run.sh   # z estymacją kosztu na końcu
```

## Co robi `scripts/gpu_run.sh` (kolejność = kolejność w logu)

1. `uv sync --extra dev --extra ml --extra serve` (torch cu*, paddle, paddleocr, fastapi)
2. `python download.py -- --budget-gb 80` — P0; `scripts/download_p1.py` — P1 (gated/registration; bez `HF_TOKEN` tylko rejestruje status)
3. `make data` → `manifest.jsonl`; `python -m lr_model.data.splits` → split per źródło (bez leakage), cap per język
4. `scripts/run_augmentation.py --detector paddleocr --inpainter lama` — augmentacja inpaintingowa próbki manifestu, re-merge do manifestu
5. `python -m lr_model.train.train --config configs/example.yaml` — baseline CNN (torch); model B: `make train-paddle` (configs/paddle.yaml)
6. `python -m lr_model.eval.evaluate` — macro-F1, per-language F1, confusion.png, eval.md
7. `tar -czf artifacts.tar.gz experiments/ ...` + estymacja kosztu

## Zmienne środowiskowe

| zmienna | default | znaczenie |
|---|---|---|
| `BUDGET_GB` | 80 | budżet dysku na download |
| `MAX_PER_LANG` | 20000 | cap wierszy per język w train |
| `AUG_PER_LANG` | 50 | ile obrazów per język augmentować |
| `DETECTOR` / `INPAINTER` | paddleocr / lama | backendy augmentacji |
| `CONFIG` | configs/example.yaml | config treningu |
| `HF_TOKEN` | — | odblokowuje gated HF (ivrit-ai, VietHTR) |
| `COST_PER_HOUR` | — | estymacja $ na końcu |

## Artefakty

`experiments/<run>/`: `config.json`, `metrics.jsonl`, `checkpoints/best.pt|last.pt`,
`label_map.json`, `eval.md`, `eval.json`, `confusion.png`.
Serwowanie: `MODEL_DIR=experiments/<run> uv run uvicorn lr_model.api.app:app --port 8000`
(POST /predict z obrazem → `{language, confidence, top3}`).

## Uwaga kosztowa

Per-sekunda billing: rób **smoke run najpierw** (`--smoke`), potem pełny.
Duże downloady rób raz na wolumenie i montuj między instancjami (stąd `--skip-download`).
