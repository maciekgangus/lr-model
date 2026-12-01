"""Paddle-native training for model B — disabled.

The previous implementation could not work:

* it used the PaddleOCR 2.x API (``PaddleOCR(det=..., use_gpu=...)``,
  ``.text_detector``) while paddleocr 3.x is installed — 3.x ships static
  inference graphs via PaddleX, not a trainable dygraph backbone;
* the classification head was created lazily inside ``forward`` after the
  optimizer was built, so it was never trained;
* it loaded the whole train split into RAM as float32 (~1.8 MB/image ->
  hundreds of GB) and validated in a single forward pass;
* the installed paddlepaddle wheel is CPU-only.

Model B now runs in torch: ``hgnetv2`` = PP-HGNetV2 (the PP-OCRv5 detection
backbone family) from timm, ImageNet-SSLD pretrained (not OCR-detection
pretrained). Train it with ``make train-hgnet`` (configs/hgnetv2.yaml).
"""

from __future__ import annotations


def main(argv: list[str] | None = None) -> int:
    raise SystemExit(
        "train_paddle is disabled (see module docstring). Model B runs in torch: "
        "'uv run python -m lr_model.train.train --config configs/hgnetv2.yaml' (make train-hgnet)"
    )


if __name__ == "__main__":
    raise SystemExit(main())
