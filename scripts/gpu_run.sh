#!/usr/bin/env bash
# End-to-end run on a rented GPU box (RunPod / Vast.ai / Lambda / GCP spot).
# Training is billed per second — this script does everything and exits, so the
# instance can be stopped immediately after. Artifacts land in ./artifacts.tar.gz.
#
# Usage on a fresh Ubuntu GPU instance:
#   git clone git@github.com:maciekgangus/lr-model.git && cd lr-model
#   bash scripts/gpu_run.sh                      # full: download P0+P1, data, splits, augment, train, eval
#   bash scripts/gpu_run.sh --skip-download      # data already on disk / mounted volume
#   bash scripts/gpu_run.sh --smoke              # 1-epoch smoke train
#   COST_PER_HOUR=2.5 bash scripts/gpu_run.sh    # cost estimate at the end
set -euo pipefail
cd "$(dirname "$0")/.."

SKIP_DOWNLOAD=0
SMOKE=0
for a in "$@"; do
  case "$a" in
    --skip-download) SKIP_DOWNLOAD=1 ;;
    --smoke) SMOKE=1 ;;
  esac
done

T0=$SECONDS
log() { echo "[$((SECONDS - T0))s] $*"; }

log "install uv + deps (ml extra: torch cu*, paddle, paddleocr)"
curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
uv sync --extra dev --extra ml --extra serve

if [ "$SKIP_DOWNLOAD" -eq 0 ]; then
  log "download datasets P0 (budget-capped) + P1"
  uv run --with huggingface_hub --with datasets python download.py --budget-gb "${BUDGET_GB:-80}"
  uv run --with huggingface_hub --with datasets python scripts/download_p1.py --budget-gb "${BUDGET_GB:-80}" || log "P1 had failures (recorded in REGISTRY.md) — continuing"
else
  log "skipping download"
fi

log "build manifest"
make data

log "augmentation sample over manifest (inpainting pipeline)"
uv run python -m lr_model.augment.sentences --download   # Tatoeba corpora (target-language text)
uv run python scripts/run_augmentation.py \
  --detector "${DETECTOR:-paddleocr}" --inpainter "${INPAINTER:-telea}" \
  --limit-per-lang "${AUG_PER_LANG:-50}" --seed 0 || log "augmentation failed — continuing without it"
make data  # re-merge augmented rows

log "splits (after augmentation, so augmented rows land in train)"
uv run python -m lr_model.data.splits --max-per-lang-train "${MAX_PER_LANG:-20000}"

log "preprocess cache (one-time resize -> fast data loading)"
uv run python -m lr_model.data.cache --config "${CONFIG:-configs/example.yaml}"

log "train"
if [ "$SMOKE" -eq 1 ]; then
  uv run python -m lr_model.train.train --config "${CONFIG:-configs/example.yaml}" --smoke
else
  uv run python -m lr_model.train.train --config "${CONFIG:-configs/example.yaml}"
fi

log "evaluate"
uv run python -m lr_model.eval.evaluate || log "eval failed — checkpoints still saved"

log "package artifacts"
tar -czf artifacts.tar.gz experiments/ data/processed/manifest.jsonl data/processed/splits data/raw/REGISTRY.md 2>/dev/null || true
log "DONE in $((SECONDS - T0))s ; artifacts: $(pwd)/artifacts.tar.gz"
if [ -n "${COST_PER_HOUR:-}" ]; then
  python3 - "$COST_PER_HOUR" "$SECONDS" <<'PY'
import sys
cost = float(sys.argv[1]) * int(sys.argv[2]) / 3600
print(f"estimated cost: ${cost:.2f} (at ${sys.argv[1]}/h for {sys.argv[2]}s)")
PY
fi
log "next: scp artifacts.tar.gz off this box, then stop the instance"
