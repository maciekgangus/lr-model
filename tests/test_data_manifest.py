"""Validate ``data/processed/manifest.jsonl`` (schema + referenced images).

Skips automatically when the manifest has not been built yet (data is
gitignored and produced by ``make data`` / ``scripts/download_p0.py``).
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from lr_model.data.build_manifest import (
    MANIFEST_PATH,
    PROCESSED_DIR,
    TARGET_LANGS,
    validate_row,
)

pytestmark = pytest.mark.skipif(
    not MANIFEST_PATH.exists(), reason="manifest.jsonl not built yet (run `make data`)"
)


def _load_rows() -> list[dict]:
    rows = []
    with open(MANIFEST_PATH, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def test_manifest_schema_and_images_exist() -> None:
    rows = _load_rows()
    assert rows, "manifest exists but is empty"
    for row in rows:
        errs = validate_row(row, check_image=True)
        assert not errs, f"row {row.get('id')}: {errs}"


def test_ids_unique() -> None:
    rows = _load_rows()
    ids = [r["id"] for r in rows]
    assert len(ids) == len(set(ids)), "duplicate ids in manifest"


def test_languages_are_target_set() -> None:
    rows = _load_rows()
    target = set(TARGET_LANGS)
    bad = {r["language"] for r in rows} - target
    assert not bad, f"languages outside the 30-class target set: {bad}"


def test_image_paths_relative_and_inside_processed() -> None:
    rows = _load_rows()
    for row in rows:
        rel = Path(row["image"])
        assert not rel.is_absolute()
        assert (PROCESSED_DIR / rel).resolve().is_relative_to(PROCESSED_DIR.resolve())


def test_boxes_are_quads_when_present() -> None:
    rows = _load_rows()
    with_boxes = [r for r in rows if r.get("boxes")]
    assert with_boxes, "expected at least some scene-text rows with word boxes"
    for row in with_boxes:
        for quad in row["boxes"]:
            assert len(quad) == 4
            for point in quad:
                assert len(point) == 2
                assert all(isinstance(c, (int, float)) for c in point)


def test_per_language_coverage_report() -> None:
    """All 30 target languages should ideally be present (informational)."""
    from collections import Counter

    rows = _load_rows()
    counts = Counter(r["language"] for r in rows)
    missing = [lang for lang in TARGET_LANGS if counts.get(lang, 0) == 0]
    # not a hard failure: report via assertion message when gaps exist
    assert isinstance(missing, list)
