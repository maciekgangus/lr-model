"""Superficial tests for the split builder (pure python, no torch)."""

import json

from lr_model.data.splits import (
    build_splits,
    is_test_source,
    load_manifest,
    split_report,
)


def _rows(n_per_source=100):
    rows = []
    for src, langs in {
        "iam_line": ["en"],
        "rimes_line": ["fr"],
        "cocotext_words": ["en"],  # scene-text: split normally (lands in train too)
        "icdar2015_en": ["en"],  # held-out wild benchmark: test-only
        "docatlas_subset": ["en", "pl", "de", "zh"],
    }.items():
        for i in range(n_per_source):
            for lang in langs:
                rows.append(
                    {
                        "id": f"{src}-{i}-{lang}",
                        "source": src,
                        "language": lang,
                        "image": f"images/{src}/{i}.png",
                        "text": None,
                        "boxes": None,
                        "width": 100,
                        "height": 100,
                    }
                )
    return rows


def test_test_sources_go_entirely_to_test():
    assert is_test_source("icdar2015_en")
    assert is_test_source("evarest_ar")
    assert not is_test_source("cocotext_words")
    assert not is_test_source("iam_line")
    splits = build_splits(_rows(), val_ratio=0.1, test_ratio=0.1)
    assert not any(r["source"] == "icdar2015_en" for r in splits["train"] + splits["val"])
    assert all(
        r["source"] == "icdar2015_en" for r in splits["test"] if r["source"] == "icdar2015_en"
    )


def test_scene_text_lands_in_train_not_only_test():
    # regression: with all wild sources test-only, training was handwriting-only
    splits = build_splits(_rows(), val_ratio=0.1, test_ratio=0.1)
    train_sources = {r["source"] for r in splits["train"]}
    assert "cocotext_words" in train_sources
    # but no page image may cross splits
    owner: dict[str, str] = {}
    for name, srows in splits.items():
        for r in srows:
            assert owner.setdefault(r["image"], name) == name


def test_no_row_leakage_between_splits():
    splits = build_splits(_rows(), val_ratio=0.1, test_ratio=0.1)
    ids = {name: {r["id"] for r in rows} for name, rows in splits.items()}
    # no row id in more than one split
    all_ids = ids["train"] | ids["val"] | ids["test"]
    assert len(all_ids) == sum(len(v) for v in ids.values())
    # in-the-wild test sources appear ONLY in test
    for r in splits["train"] + splits["val"]:
        assert not is_test_source(r["source"])


def test_deterministic_and_stratified():
    rows = _rows()
    s1 = build_splits(rows, seed=7)
    s2 = build_splits(rows, seed=7)
    assert [r["id"] for r in s1["train"]] == [r["id"] for r in s2["train"]]
    rep = split_report(s1)
    assert set(rep) == {"train", "val", "test"}
    assert rep["train"]["per_language"].get("pl", 0) > 0


def test_max_per_lang_cap():
    rows = _rows(n_per_source=200)
    splits = build_splits(rows, val_ratio=0.05, test_ratio=0.05, max_per_lang_train=10)
    from collections import Counter

    c = Counter(r["language"] for r in splits["train"])
    assert all(v <= 10 for v in c.values())


def test_load_manifest_roundtrip(tmp_path):
    p = tmp_path / "m.jsonl"
    rows = _rows(5)
    p.write_text("\n".join(json.dumps(r) for r in rows), encoding="utf-8")
    assert len(load_manifest(p)) == len(rows)


def test_shared_page_images_never_cross_splits():
    # word-level rows: many rows point at the same page image
    rows = [
        {
            "id": f"rukopys-{page}-{w}",
            "source": "rukopys_uk",
            "language": "uk",
            "image": f"images/rukopys/{page}.png",
            "boxes": [[[0, 0], [1, 0], [1, 1], [0, 1]]],
            "width": 10,
            "height": 10,
        }
        for page in range(50)
        for w in range(7)
    ]
    splits = build_splits(rows, val_ratio=0.1, test_ratio=0.2, seed=0)
    owner: dict[str, str] = {}
    for name, srows in splits.items():
        for r in srows:
            assert owner.setdefault(r["image"], name) == name, "page leaked across splits"
    assert splits["test"] and splits["val"] and splits["train"]


def test_augmented_rows_are_train_only():
    rows = [
        {
            "id": f"aug:{i}",
            "source": "augmented",
            "language": "pl",
            "image": f"images/augmented/{i}.png",
            "width": 10,
            "height": 10,
        }
        for i in range(100)
    ]
    splits = build_splits(rows, seed=0)
    assert len(splits["train"]) == 100 and not splits["val"] and not splits["test"]


def test_holdout_sources_go_to_separate_split():
    rows = _rows(50)
    splits = build_splits(rows, holdout_sources=["rimes_line"])
    assert {r["source"] for r in splits["holdout"]} == {"rimes_line"}
    assert len(splits["holdout"]) == 50
    for name in ("train", "val", "test"):
        assert all(r["source"] != "rimes_line" for r in splits[name])
    assert "holdout" not in build_splits(rows)


def test_unknown_holdout_source_raises():
    import pytest

    with pytest.raises(ValueError):
        build_splits(_rows(5), holdout_sources=["nope"])


def test_train_only_prefix_and_cap_exemption():
    from lr_model.data.splits import is_train_only_source

    assert is_train_only_source("augmented")
    assert is_train_only_source("augmented_format")
    assert not is_train_only_source("iam_line")
    base = _rows(50)
    aug = [
        {**r, "id": f"aug-{r['id']}", "source": "augmented_format"}
        for r in base
        if r["source"] == "iam_line"
    ]
    plain = build_splits(base, max_per_lang_train=10)
    mixed = build_splits(base + aug, max_per_lang_train=10)
    # derived rows bypass the cap and never reach val/test
    assert sum(r["source"] == "augmented_format" for r in mixed["train"]) == len(aug)
    for name in ("val", "test"):
        assert all(r["source"] != "augmented_format" for r in mixed[name])
    # adding derived rows changes nothing about which real rows land where
    for name in ("train", "val", "test"):
        real = sorted(r["id"] for r in mixed[name] if r["source"] != "augmented_format")
        assert real == sorted(r["id"] for r in plain[name])
