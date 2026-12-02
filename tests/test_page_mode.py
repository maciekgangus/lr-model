"""page_mode=block: full pages are replaced by their densest ink block."""

import numpy as np
import pytest

from lr_model.data.cache import cache_dir_for
from lr_model.data.preprocess import BLOCK_W, ink_block, is_page, preprocess_bgr


def _page(h=3000, w=2000, block=(2000, 2400, 300, 1700)):
    """White page with a dark text-like block at rows y0:y1, cols x0:x1."""
    img = np.full((h, w, 3), 245, np.uint8)
    y0, y1, x0, x1 = block
    img[y0:y1:20, x0:x1] = 20  # ruled "strokes"
    img[y0:y1, x0:x1:15] = 20
    return img


def test_is_page():
    assert is_page(_page())
    assert not is_page(np.zeros((300, 3000, 3), np.uint8))  # wide line
    assert not is_page(np.zeros((400, 600, 3), np.uint8))  # small crop


def test_ink_block_finds_text_and_has_fixed_shape():
    img = _page()
    blk = ink_block(img)
    assert blk.shape[1] == int(2000 * BLOCK_W)
    assert blk.shape[0] == int(2000 * BLOCK_W / 2)
    # the crop sits on the inked region (rows 2000-2400), not on blank paper
    assert (blk < 128).mean() > 0.03  # max possible for this pattern is ~0.05; blank paper is 0


def test_ink_block_blank_page_falls_back_to_centre():
    blk = ink_block(np.full((3000, 2000, 3), 250, np.uint8))
    assert blk.shape[:2] == (800, 1600)


def test_preprocess_modes():
    img = _page()
    full = preprocess_bgr(img, 128)
    block = preprocess_bgr(img, 128, "block")
    assert full.shape == block.shape == (128, 128, 3)
    assert not np.array_equal(full, block)
    line = np.full((200, 2400, 3), 240, np.uint8)
    assert np.array_equal(preprocess_bgr(line, 128), preprocess_bgr(line, 128, "block"))
    with pytest.raises(ValueError):
        preprocess_bgr(img, 128, "bogus")


def test_cache_dir_per_mode():
    assert cache_dir_for(384).name == "s384"
    assert cache_dir_for(384, "block").name == "s384_block"


def test_drop_sources_removes_children():
    from lr_model.train.train import drop_sources

    rows = [
        {"id": "a", "source": "x"},
        {"id": "b", "source": "y"},
        {"id": "c", "source": "augmented_format", "parent_id": "a"},
        {"id": "d", "source": "augmented_format", "parent_id": ["b", "a"]},
        {"id": "e", "source": "augmented_format", "parent_id": "b"},
    ]
    assert [r["id"] for r in drop_sources(rows, {"x"})] == ["b", "e"]
    assert drop_sources(rows, set()) == rows
