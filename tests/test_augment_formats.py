"""Format-mixing augmentation primitives (numpy/cv2 only)."""

import numpy as np

from lr_model.augment.formats import (
    compose_line,
    crop_line_window,
    crop_page_block,
    has_ink,
    image_kind,
    lowres,
    make_variant,
)


def _text_like(h, w, seed=0):
    rng = np.random.default_rng(seed)
    img = np.full((h, w, 3), 235, np.uint8)
    for _ in range(max(1, w * h // 400)):  # dark strokes everywhere
        y, x = rng.integers(0, h - 3), rng.integers(0, w - 6)
        img[y : y + 3, x : x + 6] = 20
    return img


def test_image_kind():
    assert image_kind(np.zeros((60, 900, 3), np.uint8)) == "line"
    assert image_kind(np.zeros((2000, 1500, 3), np.uint8)) == "page"
    assert image_kind(np.zeros((28, 28, 3), np.uint8)) == "char"
    assert image_kind(np.zeros((300, 400, 3), np.uint8)) == "other"


def test_crops_have_expected_geometry():
    rng = np.random.default_rng(0)
    line = _text_like(60, 1200)
    word = crop_line_window(line, rng, (1.5, 4.0))
    assert word.shape[0] == 60 and 90 <= word.shape[1] <= 240
    page = _text_like(2000, 1500)
    block = crop_page_block(page, rng)
    assert 375 <= block.shape[1] <= 750 and block.shape[0] <= block.shape[1]


def test_blank_crops_are_rejected():
    blank = np.full((60, 1200, 3), 230, np.uint8)
    assert not has_ink(blank)
    assert make_variant(blank, "line", np.random.default_rng(0)) is None
    assert make_variant(_text_like(60, 1200), "other", np.random.default_rng(0)) is None


def test_compose_and_lowres():
    rng = np.random.default_rng(1)
    chars = [_text_like(28, 28, s) for s in range(5)]
    line = compose_line(chars, rng)
    assert line.shape[0] == 28 and line.shape[1] >= 5 * 23
    small = lowres(_text_like(120, 600), rng)
    assert 16 <= small.shape[0] <= 40
    tiny = _text_like(12, 60)
    assert lowres(tiny, rng) is tiny  # never upscales
