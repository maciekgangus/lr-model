"""Preprocessing shared by train/eval/serve (pure numpy/cv2, no torch)."""

import numpy as np

from lr_model.data.preprocess import crop_quads, fold_letterbox


def test_letterbox_keeps_square_output():
    img = np.zeros((300, 500, 3), np.uint8)
    out = fold_letterbox(img, 384)
    assert out.shape == (384, 384, 3)


def test_long_line_is_folded_not_squashed():
    # 20:1 handwriting line: text height must survive (≈ size/sqrt(20)·…), not ~19px
    h, w = 100, 2000
    img = np.full((h, w, 3), 255, np.uint8)
    img[40:60, :] = 0  # a horizontal "text" stroke across the whole line
    out = fold_letterbox(img, 384)
    dark_rows = (out.mean(axis=(1, 2)) < 128).sum()
    # square resize would leave 20 * 384/100 / 20 ≈ 4 rows; folding keeps several strokes
    assert dark_rows >= 12


def test_tall_image_is_folded_too():
    out = fold_letterbox(np.zeros((2000, 100, 3), np.uint8), 256)
    assert out.shape == (256, 256, 3)


def test_crop_quads_uses_box_with_margin():
    img = np.zeros((1000, 1000, 3), np.uint8)
    crop = crop_quads(img, [[[100, 100], [300, 100], [300, 150], [100, 150]]], margin=0.1)
    h, w = crop.shape[:2]
    assert 200 < w < 260 and 50 < h < 70


def test_grayscale_input_supported():
    assert fold_letterbox(np.zeros((50, 60), np.uint8), 64).shape == (64, 64, 3)
