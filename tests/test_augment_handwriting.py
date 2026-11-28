"""Tests for lr_model.augment.handwriting (CPU, no optional deps)."""

from pathlib import Path

import numpy as np
import pytest

from lr_model.augment.handwriting import HandwritingStyle, render_handwriting_layer
from lr_model.augment.render import FontPool, raqm_available

FONTS = Path(__file__).resolve().parents[1] / "assets" / "fonts"

pytestmark = pytest.mark.skipif(
    not (FONTS / "Caveat-wght.ttf").is_file(), reason="fonts not vendored"
)


def _pool() -> FontPool:
    return FontPool([FONTS])


def test_handwriting_layer_has_ink() -> None:
    font = _pool().for_script("latin")
    layer = render_handwriting_layer(
        "Handwritten note 42",
        str(font.path),
        300,
        60,
        (10, 10, 10),
        lang="en",
        rng=np.random.default_rng(0),
    )
    assert layer.shape == (60, 300, 4)
    assert int((layer[..., 3] > 0).sum()) > 100


def test_handwriting_is_deterministic_with_seed() -> None:
    font = _pool().for_script("latin")
    kw = {"font_path": str(font.path), "width": 200, "height": 50, "ink_color": (0, 0, 0)}
    a = render_handwriting_layer("Same text", rng=np.random.default_rng(7), **kw)
    b = render_handwriting_layer("Same text", rng=np.random.default_rng(7), **kw)
    assert np.array_equal(a, b)
    c = render_handwriting_layer("Same text", rng=np.random.default_rng(8), **kw)
    assert not np.array_equal(a, c)


def test_handwriting_bleed_softens_alpha() -> None:
    font = _pool().for_script("latin")
    sharp = render_handwriting_layer(
        "Bleed test",
        str(font.path),
        200,
        50,
        (0, 0, 0),
        style=HandwritingStyle(bleed_sigma=0.0, bleed_noise=0.0),
        rng=np.random.default_rng(0),
    )
    soft = render_handwriting_layer(
        "Bleed test",
        str(font.path),
        200,
        50,
        (0, 0, 0),
        style=HandwritingStyle(bleed_sigma=1.5, bleed_noise=0.0),
        rng=np.random.default_rng(0),
    )
    # blur spreads ink: fewer fully-opaque pixels, more faint ones
    assert int((soft[..., 3] == 255).sum()) < int((sharp[..., 3] == 255).sum())
    assert int((soft[..., 3] > 0).sum()) >= int((sharp[..., 3] > 0).sum())


def test_handwriting_shaped_scripts_whole_line() -> None:
    if not raqm_available():
        pytest.skip("libraqm not available")
    pool = _pool()
    font = pool.for_script("arabic")
    layer = render_handwriting_layer(
        "مرحبا بالعالم",
        str(font.path),
        320,
        70,
        (20, 20, 20),
        lang="ar",
        rng=np.random.default_rng(0),
    )
    assert int((layer[..., 3] > 0).sum()) > 100
