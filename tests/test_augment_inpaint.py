"""Tests for lr_model.augment.inpaint (CPU, no optional deps)."""

import numpy as np

from lr_model.augment.detect import Quad
from lr_model.augment.inpaint import (
    LaMaBackend,
    SDInpaintBackend,
    TeleaBackend,
    build_erase_all_mask,
    build_mask,
    get_inpainter,
)


def _quad(x: int, y: int, w: int, h: int) -> Quad:
    return Quad(np.array([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], dtype=np.float32))


def test_build_mask_covers_quads_and_dilates() -> None:
    shape = (100, 200, 3)
    quads = [_quad(20, 20, 60, 20)]
    mask = build_mask(shape, quads, dilate=0, feather=0)
    assert mask.shape == (100, 200)
    assert mask.dtype == np.float32
    assert mask[30, 50] == 1.0  # inside quad
    assert mask[5, 5] == 0.0  # outside
    mask_d = build_mask(shape, quads, dilate=5, feather=0)
    assert mask_d[22, 22] > 0.9  # dilated border
    assert mask_d.sum() > mask.sum()


def test_build_mask_feather_softens_edges() -> None:
    shape = (60, 60, 3)
    mask = build_mask(shape, [_quad(20, 20, 20, 20)], dilate=0, feather=5)
    # somewhere on the geometric border the value should be strictly between 0 and 1
    edge = mask[20, 30]
    assert 0.0 < edge < 1.0


def test_erase_all_masks_every_quad() -> None:
    shape = (100, 300, 3)
    quads = [_quad(10, 10, 50, 20), _quad(100, 10, 50, 20), _quad(200, 10, 50, 20)]
    mask = build_erase_all_mask(shape, quads, dilate=2, feather=3)
    for q in quads:
        cx, cy = int(q.points[:, 0].mean()), int(q.points[:, 1].mean())
        assert mask[cy, cx] > 0.9


def test_telea_backend_erases_dark_text() -> None:
    img = np.full((80, 200, 3), 240, np.uint8)
    img[30:50, 40:160] = 20  # dark "text" block
    mask = build_mask(img.shape, [_quad(40, 30, 120, 20)], dilate=3, feather=0)
    out = TeleaBackend(radius=4).inpaint(img, mask)
    assert out.shape == img.shape
    inside = mask > 0.5
    # masked region moved toward the background brightness
    assert out[inside].mean() > img[inside].mean() + 50
    # outside region untouched
    assert np.array_equal(out[5:15, 5:15], img[5:15, 5:15])


def test_telea_backend_empty_mask_is_noop() -> None:
    img = np.full((50, 50, 3), 200, np.uint8)
    out = TeleaBackend().inpaint(img, np.zeros((50, 50), dtype=np.float32))
    assert np.array_equal(out, img)


def test_get_inpainter_factory() -> None:
    assert get_inpainter("telea").name == "telea"
    sd = get_inpainter("sd-inpaint")
    assert isinstance(sd, SDInpaintBackend)
    with np.testing.assert_raises(NotImplementedError):
        sd.inpaint(np.zeros((10, 10, 3), np.uint8), np.ones((10, 10), np.float32))
    try:
        import torch  # noqa: F401

        has_torch = True
    except Exception:
        has_torch = False
    if not has_torch:
        with np.testing.assert_raises(RuntimeError):
            LaMaBackend()
