"""End-to-end tests for lr_model.augment.pipeline + validate (CPU, no optional deps)."""

import json
from pathlib import Path

import cv2
import numpy as np
import pytest
from PIL import Image, ImageDraw, ImageFont

from lr_model.augment.detect import Quad
from lr_model.augment.pipeline import PipelineConfig, main, run
from lr_model.augment.validate import (
    cer,
    quad_coverage,
    validate_dir,
    validate_record,
    word_accuracy,
)

FONTS = Path(__file__).resolve().parents[1] / "assets" / "fonts"

pytestmark = pytest.mark.skipif(
    not (FONTS / "Caveat-wght.ttf").is_file(), reason="fonts not vendored"
)


def _make_scene(path: Path, lines: list[str], size: tuple[int, int] = (800, 300)) -> None:
    w, h = size
    img = np.full((h, w, 3), 235, np.uint8)
    pil = Image.fromarray(img)
    draw = ImageDraw.Draw(pil)
    font = ImageFont.truetype(str(FONTS / "Caveat-wght.ttf"), 40)
    for i, line in enumerate(lines):
        draw.text((40, 40 + i * 80), line, font=font, fill=(30, 30, 30))
    cv2.imwrite(str(path), cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR))


@pytest.fixture()
def workspace(tmp_path: Path) -> dict:
    in_dir = tmp_path / "in"
    in_dir.mkdir()
    _make_scene(in_dir / "img1.png", ["Hello world this is a test", "Another line of text"])
    _make_scene(in_dir / "img2.png", ["Some scene text here 123", "Second line present"])
    corpora = tmp_path / "corpora"
    corpora.mkdir()
    records = [
        {"lang": lang, "text": text, "src": "test"}
        for lang, text in [
            ("pl", "To jest przykładowe polskie zdanie."),
            ("pl", "Kot siedzi na płocie i patrzy."),
            ("de", "Dies ist ein Beispielsatz auf Deutsch."),
            ("de", "Der Hund läuft schnell durch den Park."),
            ("en", "This is an example English sentence."),
        ]
    ]
    with (corpora / "sentences.jsonl").open("w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    out = tmp_path / "out"
    cfg = PipelineConfig(
        input=str(in_dir),
        out=str(out),
        target_langs=["pl", "de"],
        limit=10,
        detector="mock",
        inpainter="telea",
        seed=0,
        corpora=str(corpora),
        font_dirs=[str(FONTS)],
        max_quads_per_image=2,
        handwriting_prob=0.5,
    )
    return {"cfg": cfg, "in_dir": in_dir, "out": out, "corpora": corpora}


def test_pipeline_produces_images_and_metadata(workspace: dict) -> None:
    summary = run(workspace["cfg"])
    assert summary["images"] == 2
    assert summary["records"] >= 2
    out = workspace["out"]
    meta = out / "metadata.jsonl"
    assert meta.is_file()
    records = [json.loads(line) for line in meta.read_text(encoding="utf-8").splitlines()]
    ok = [r for r in records if r["status"] == "ok"]
    assert len(ok) >= 2
    for r in ok:
        for key in (
            "source_image",
            "out_image",
            "mask_image",
            "quad",
            "new_text",
            "lang",
            "script",
            "font",
            "detector",
            "inpainter",
            "mode",
            "params",
        ):
            assert key in r, key
        assert r["lang"] in {"pl", "de"}
        assert len(r["quad"]) == 4
        # output image exists and has the same size as the source
        src = cv2.imread(r["source_image"])
        aug = cv2.imread(r["out_image"])
        assert src is not None and aug is not None
        assert aug.shape == src.shape


def test_pipeline_validate_passes(workspace: dict) -> None:
    run(workspace["cfg"])
    summary = validate_dir(workspace["out"], use_ocr=False)
    assert summary["ok_records"] >= 2
    assert summary["pass_rate"] == 1.0
    assert summary["size_preserved_rate"] == 1.0
    assert summary["coverage_ok_rate"] == 1.0
    assert summary["ocr_available"] is False  # paddle absent in this env
    val_file = workspace["out"] / "validation.jsonl"
    assert val_file.is_file()


def test_validate_record_coverage(workspace: dict) -> None:
    run(workspace["cfg"])
    lines = (workspace["out"] / "metadata.jsonl").read_text().splitlines()
    records = [json.loads(line) for line in lines]
    rec = next(r for r in records if r["status"] == "ok")
    res = validate_record(rec, ocr=None)
    assert res["passed"] is True
    cov, n_px = res["checks"]["mask_coverage"], res["checks"]["render_pixels"]
    assert 0.02 <= cov <= 1.0 and n_px >= 30


def test_quad_coverage_helper() -> None:
    mask = np.zeros((100, 100), np.uint8)
    mask[20:40, 20:40] = 255  # 20x20 = 400 px rendered
    q = Quad(np.array([[20, 20], [60, 20], [60, 60], [20, 60]], dtype=np.float32))
    cov, n = quad_coverage(mask, q)
    assert n == 400
    inside = np.zeros((100, 100), np.uint8)
    cv2.fillPoly(inside, [np.round(q.points).astype(np.int32)], 255)
    assert cov == pytest.approx(400 / int((inside > 0).sum()), rel=1e-6)


def test_cer_and_word_accuracy() -> None:
    assert cer("abc", "abc") == 0.0
    assert cer("abc", "abd") == pytest.approx(1 / 3)
    assert cer("", "") == 0.0
    assert word_accuracy("a b c", "a b c") == 1.0
    assert word_accuracy("a b c", "a x c") == pytest.approx(2 / 3)


def test_cli_main(workspace: dict) -> None:
    out2 = workspace["out"].parent / "out2"
    summary = main(
        [
            "--input",
            str(workspace["in_dir"]),
            "--target-langs",
            "pl,de",
            "--out",
            str(out2),
            "--limit",
            "5",
            "--detector",
            "mock",
            "--inpainter",
            "telea",
            "--corpora",
            str(workspace["corpora"]),
            "--fonts",
            str(FONTS),
            "--seed",
            "1",
        ]
    )
    assert summary["images"] == 2
    assert (out2 / "metadata.jsonl").is_file()
    assert (out2 / "run_config.json").is_file()
    cfg = json.loads((out2 / "run_config.json").read_text())
    assert cfg["target_langs"] == ["pl", "de"]
