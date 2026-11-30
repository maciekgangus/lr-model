"""Tests for lr_model.augment.detect (CPU, no optional deps)."""

from pathlib import Path

import cv2
import numpy as np
import pytest
from PIL import Image, ImageDraw, ImageFont

from lr_model.augment.detect import (
    MockBackend,
    Quad,
    get_detector,
    order_corners,
    paddleocr_available,
)

FONTS = Path(__file__).resolve().parents[1] / "assets" / "fonts"


def make_scene_image(
    lines: list[str] | None = None, size: tuple[int, int] = (800, 300)
) -> np.ndarray:
    """Synthetic 'scene' image: light background + dark handwriting-font lines."""
    w, h = size
    img = np.full((h, w, 3), 235, np.uint8)
    pil = Image.fromarray(img)
    draw = ImageDraw.Draw(pil)
    font_path = FONTS / "Caveat-wght.ttf"
    if font_path.is_file():
        font = ImageFont.truetype(str(font_path), 40)
    else:
        font = ImageFont.load_default()
    default = ["Hello world this is a test", "Another line of text", "Third line 123"]
    for i, line in enumerate(lines or default):
        draw.text((40, 40 + i * 80), line, font=font, fill=(30, 30, 30))
    return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)


def test_order_corners_axis_aligned() -> None:
    pts = np.array([[326, 29], [0, 29], [0, 0], [326, 0]], dtype=np.float32)
    ordered = order_corners(pts)
    assert ordered[0].tolist() == [0.0, 0.0]  # TL
    assert ordered[1].tolist() == [326.0, 0.0]  # TR
    assert ordered[2].tolist() == [326.0, 29.0]  # BR
    assert ordered[3].tolist() == [0.0, 29.0]  # BL


def test_quad_normalizes_corners() -> None:
    q = Quad(np.array([[10, 10], [0, 10], [0, 0], [10, 0]], dtype=np.float32))
    assert q.points[0].tolist() == [0.0, 0.0]
    assert q.width == pytest.approx(10.0)
    assert q.height == pytest.approx(10.0)
    assert q.area == pytest.approx(100.0)


def test_mock_backend_finds_text_lines() -> None:
    img = make_scene_image()
    quads = MockBackend().detect(img)
    assert len(quads) >= 2
    # quads should be wide text lines, roughly where the text was drawn
    for q in quads:
        assert q.width > q.height
        assert 20 < q.points[:, 0].min() < 60
    # sorted top-to-bottom
    ys = [float(q.points[:, 1].mean()) for q in quads]
    assert ys == sorted(ys)


def test_mock_backend_ignores_blank_image() -> None:
    blank = np.full((200, 400, 3), 255, np.uint8)
    assert MockBackend().detect(blank) == []


def test_get_detector_auto_falls_back_to_mock_without_paddle() -> None:
    det = get_detector("auto")
    if paddleocr_available():
        assert det.name == "paddledet"  # detection-only is the fast default
    else:
        assert det.name == "mock"


def test_get_detector_unknown_raises() -> None:
    with pytest.raises(ValueError):
        get_detector("does-not-exist")


def test_paddle_backend_requires_paddle() -> None:
    if paddleocr_available():
        pytest.skip("paddle installed — construction would succeed")
    from lr_model.augment.detect import PaddleOCRBackend

    with pytest.raises(RuntimeError, match="paddleocr"):
        PaddleOCRBackend()
