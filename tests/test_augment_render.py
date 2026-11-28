"""Tests for lr_model.augment.render (CPU, no optional deps)."""

from pathlib import Path

import cv2
import numpy as np
import pytest

from lr_model.augment.detect import Quad
from lr_model.augment.render import (
    FontPool,
    guess_script,
    quad_size,
    raqm_available,
    render_into_quad,
    render_text_layer,
    sample_ink_color,
)

FONTS = Path(__file__).resolve().parents[1] / "assets" / "fonts"

pytestmark = pytest.mark.skipif(
    not (FONTS / "Caveat-wght.ttf").is_file(), reason="fonts not vendored"
)


def _quad(x: int, y: int, w: int, h: int) -> Quad:
    return Quad(np.array([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], dtype=np.float32))


def test_guess_script() -> None:
    assert guess_script("Zażółć gęślą jaźń") == "latin"
    assert guess_script("Привет мир") == "cyrillic"
    assert guess_script("Γεια σου κόσμε") == "greek"
    assert guess_script("مرحبا بالعالم") == "arabic"
    assert guess_script("שלום עולם") == "hebrew"
    assert guess_script("नमस्ते दुनिया") == "devanagari"
    assert guess_script("สวัสดี") == "thai"
    assert guess_script("こんにちは") in {"hiragana", "japanese"}
    assert guess_script("你好世界") == "han"
    assert guess_script("안녕하세요") == "hangul"


def test_font_pool_finds_vendored_fonts() -> None:
    pool = FontPool([FONTS])
    assert len(pool) >= 5
    assert pool.for_script("latin").path.suffix == ".ttf"
    ar_font = pool.for_script("arabic")
    assert "arabic" in ar_font.scripts or "latin" in ar_font.scripts
    with np.testing.assert_raises(FileNotFoundError):
        FontPool(["/nonexistent-dir"])


def test_render_text_layer_produces_ink() -> None:
    pool = FontPool([FONTS])
    layer = render_text_layer(
        "Hello world", pool.for_script("latin").path, 300, 60, (10, 10, 10), lang="en"
    )
    assert layer.shape == (60, 300, 4)
    assert int((layer[..., 3] > 0).sum()) > 100
    # ink color is applied
    ys, xs = np.where(layer[..., 3] > 200)
    assert len(ys) > 0
    assert tuple(layer[ys[0], xs[0], :3].tolist()) == (10, 10, 10)


def test_render_text_layer_shrinks_long_text_to_fit() -> None:
    pool = FontPool([FONTS])
    long_text = "This is a very long sentence that must be shrunk to fit into a narrow quad"
    layer = render_text_layer(long_text, pool.for_script("latin").path, 200, 50, (0, 0, 0))
    assert layer.shape == (50, 200, 4)
    assert int((layer[..., 3] > 0).sum()) > 50


def test_render_text_layer_shaped_scripts_with_raqm() -> None:
    if not raqm_available():
        pytest.skip("libraqm not available in this Pillow build")
    pool = FontPool([FONTS])
    for text, script, lang in [
        ("مرحبا بالعالم", "arabic", "ar"),
        ("שלום עולם", "hebrew", "he"),
        ("नमस्ते दुनिया", "devanagari", "hi"),
        ("สวัสดีชาวโลก", "thai", "th"),
    ]:
        font = pool.for_script(script)
        layer = render_text_layer(text, font.path, 320, 70, (20, 20, 20), lang=lang)
        assert int((layer[..., 3] > 0).sum()) > 100, f"no ink rendered for {script}"


def test_render_into_quad_places_pixels_inside_quad() -> None:
    img = np.full((200, 400, 3), 240, np.uint8)
    q = _quad(50, 60, 250, 50)
    pool = FontPool([FONTS])
    w, h = quad_size(q)
    assert (w, h) == (250, 50)
    layer = render_text_layer("Scene text here", pool.for_script("latin").path, w, h, (15, 15, 15))
    out, mask = render_into_quad(img, q, layer)
    assert out.shape == img.shape
    inside = np.zeros(img.shape[:2], np.uint8)
    cv2.fillPoly(inside, [np.round(q.points).astype(np.int32)], 255)
    n_in = int((inside > 0).sum())
    n_rendered_in = int(((mask > 10) & (inside > 0)).sum())
    assert n_rendered_in > 0
    assert n_rendered_in / n_in > 0.02  # >2% of the quad covered by new text
    # background outside quad untouched
    assert np.array_equal(out[:20, :20], img[:20, :20])
    # rendered pixels differ from background
    assert out[(mask > 10)].mean() < 240


def test_render_into_quad_perspective() -> None:
    img = np.full((300, 400, 3), 240, np.uint8)
    # slanted quad (trapezoid)
    q = Quad(np.array([[50, 80], [350, 60], [360, 120], [40, 140]], dtype=np.float32))
    pool = FontPool([FONTS])
    w, h = quad_size(q)
    layer = render_text_layer("Perspective text", pool.for_script("latin").path, w, h, (0, 0, 0))
    out, mask = render_into_quad(img, q, layer)
    assert out.shape == img.shape
    assert int((mask > 10).sum()) > 100


def test_sample_ink_color_dark_on_light_background() -> None:
    img = np.full((100, 200, 3), 240, np.uint8)
    q = _quad(50, 30, 100, 40)
    ink = sample_ink_color(img, q, np.random.default_rng(0))
    assert max(ink) < 120  # dark ink on light bg
    dark_img = np.full((100, 200, 3), 30, np.uint8)
    ink2 = sample_ink_color(dark_img, q, np.random.default_rng(0))
    assert min(ink2) > 150  # light ink on dark bg
