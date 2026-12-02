"""Synthetic handwriting lines: every script renders, on near-neutral paper."""

import numpy as np

from lr_model.augment.synth_lines import handwriting_fonts, paper_background, render_synth_line

SAMPLES = {
    "he": "שלום לכולם היום",
    "hi": "भारत एक विशाल देश है",
    "el": "Σήμερα είναι ωραία",
    "vi": "Tôi đang học tiếng Việt",
    "ar": "ذهب الولد إلى المدرسة",
    "ja": "今日はとても良い天気",
}


def test_fonts_exclude_printed_noto():
    pool = handwriting_fonts(["assets/fonts"])
    assert pool.fonts and all("noto" not in f.path.name.lower() for f in pool.fonts)


def test_every_script_renders_dark_ink_on_light_paper():
    pool = handwriting_fonts(["assets/fonts"])
    for i, (lang, text) in enumerate(SAMPLES.items()):
        img = render_synth_line(text, lang, pool, np.random.default_rng(i))
        assert img is not None, lang
        g = img.mean(axis=2)
        assert np.median(g) > 180, lang  # light background
        assert (g < 120).mean() > 0.005, lang  # some dark ink


def test_paper_is_near_neutral():
    bg = paper_background(64, 256, np.random.default_rng(0)).reshape(-1, 3).astype(float)
    med = np.median(bg, axis=0)
    assert med.max() - med.min() < 20
