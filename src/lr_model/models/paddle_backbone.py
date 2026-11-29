"""Model B — PaddleOCR backbone without the decoder + classification heads
(PLAN.md section 7). Paddle-native: we take the PP-OCRv5 *detection* model,
remove its DB head and put a language-classification head on the backbone
feature map (global pool -> linear -> num_classes), plus an optional script
head for the hierarchical script->language setup.

NOT FUNCTIONAL (kept for reference): uses the PaddleOCR 2.x API and builds
its head lazily after the optimizer — see lr_model.train.train_paddle. Model B
runs in torch as ``hgnetv2``.

paddle/paddleocr are imported lazily — this module imports fine without the
``ml`` extra; training runs on the GPU box via
``uv run python -m lr_model.train.train_paddle``.
"""

from __future__ import annotations

try:
    import paddle
    import paddle.nn as nn

    _HAS_PADDLE = True
except ImportError:  # pragma: no cover - depends on environment
    paddle = None
    nn = None
    _HAS_PADDLE = False


def build_det_backbone():
    """Return the PP-OCRv5 detection model (backbone + DB head) from PaddleOCR."""
    if not _HAS_PADDLE:
        raise ImportError("paddle + paddleocr are required — install the 'ml' extra on the GPU box")
    from paddleocr import PaddleOCR

    ocr = PaddleOCR(det=True, rec=False, cls=False, use_gpu=True, show_log=False)
    return ocr.text_detector.model  # the det network (backbone + head)


if _HAS_PADDLE:

    class LangHead(nn.Layer):
        """Classification head on top of backbone features."""

        def __init__(self, in_channels: int, num_classes: int, num_scripts: int = 0):
            super().__init__()
            self.pool = nn.AdaptiveAvgPool2D(1)
            self.fc_lang = nn.Linear(in_channels, num_classes)
            self.fc_script = nn.Linear(in_channels, num_scripts) if num_scripts else None

        def forward(self, x):
            f = self.pool(x).flatten(1)
            out = {"lang": self.fc_lang(f)}
            if self.fc_script is not None:
                out["script"] = self.fc_script(f)
            return out

    class PaddleBackboneClassifier(nn.Layer):
        """PP-OCRv5 det backbone (decoder/DB head removed) + LangHead."""

        def __init__(self, num_classes: int = 30, num_scripts: int = 0) -> None:
            super().__init__()
            det = build_det_backbone()
            self.backbone = det.backbone
            # infer backbone output channels lazily on first forward
            self._head: LangHead | None = None
            self._num_classes = num_classes
            self._num_scripts = num_scripts

        def forward(self, x):
            feats = self.backbone(x)
            if isinstance(feats, (list, tuple)):
                feats = feats[-1]
            if self._head is None:
                self._head = LangHead(feats.shape[1], self._num_classes, self._num_scripts)
                self._head.to(feats.dtype)
            return self._head(feats)

else:

    class PaddleBackboneClassifier:  # pragma: no cover - placeholder without paddle
        def __init__(self, *args, **kwargs) -> None:
            raise ImportError(
                "paddle + paddleocr are required for PaddleBackboneClassifier — "
                "install the 'ml' extra on the GPU box"
            )
