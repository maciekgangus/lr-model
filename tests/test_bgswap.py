"""Background-swap augmentation (lr_model.augment.bgswap)."""

import cv2
import numpy as np

from lr_model.augment.bgswap import BackgroundPool, elastic_alpha, ink_alpha, redraw_strokes, swap_background


def _text_image(size=384, paper=(235, 225, 200), ink=(20, 20, 90)):
    img = np.empty((size, size, 3), np.uint8)
    img[:] = paper
    cv2.putText(img, "Handwriting", (20, 200), cv2.FONT_HERSHEY_SCRIPT_SIMPLEX, 2.2, ink, 4)
    return img


def test_ink_alpha_finds_strokes():
    img = _text_image()
    a = ink_alpha(img)
    assert a is not None and a.dtype == np.float32
    ys, xs = np.nonzero(a > 0.5)
    assert 150 < ys.mean() < 220  # strokes, not paper


def test_ink_alpha_rejects_blank_and_light_on_dark_works():
    assert ink_alpha(np.full((384, 384, 3), 200, np.uint8)) is None
    inv = 255 - _text_image()
    assert ink_alpha(inv) is not None


def test_swap_changes_background_keeps_ink(tmp_path):
    bg = np.zeros((500, 600, 3), np.uint8)
    bg[:] = (90, 140, 200)
    cv2.imwrite(str(tmp_path / "b.jpg"), bg)
    pool = BackgroundPool(tmp_path)
    assert len(pool) == 1
    img = _text_image()
    rng = np.random.default_rng(0)
    for _ in range(10):
        out = swap_background(img, pool, rng)
        assert out.shape == img.shape and out.dtype == np.uint8
    a = ink_alpha(img) > 0.5
    # ink and paper stay distinguishable after the swap
    gray = cv2.cvtColor(out, cv2.COLOR_RGB2GRAY).astype(float)
    assert abs(gray[a].mean() - gray[~a].mean()) > 20


def test_empty_pool_falls_back_to_paper(tmp_path):
    out = swap_background(_text_image(), BackgroundPool(tmp_path / "none"), np.random.default_rng(1))
    assert out.shape == (384, 384, 3)


def test_restyle_keeps_ink_near_original():
    img = _text_image()
    a = ink_alpha(img)
    rng = np.random.default_rng(3)
    e = elastic_alpha(a, rng)
    assert e.shape == a.shape and 0.5 < e.sum() / a.sum() < 1.5
    r = redraw_strokes(a, rng)
    assert r.shape == a.shape and r.max() <= 1.0
    out = swap_background(img, BackgroundPool(None), rng, restyle_p=1.0)
    assert out.shape == img.shape


def test_stroke_radius_separates_thick_and_thin():
    from lr_model.augment.bgswap import stroke_radius

    thick = np.zeros((100, 100), np.float32)
    thick[40:50, 10:90] = 1.0
    thin = np.zeros((100, 100), np.float32)
    thin[45, 10:90] = 1.0
    assert stroke_radius(thick) >= 3 and stroke_radius(thin) < 1.5
