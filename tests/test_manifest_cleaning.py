"""Label-hygiene rules applied when building the manifest (pure python)."""

from lr_model.data.build_manifest import clean_rows, dominant_script


def _row(source, lang, text):
    return {"id": f"{source}-{text}", "source": source, "language": lang, "text": text}


def test_dominant_script():
    assert dominant_script("Hello, world") == "LATIN"
    assert dominant_script("कथक, भरतनाट्यम") == "DEVANAGARI"
    assert dominant_script("Кого мы называем") == "CYRILLIC"
    assert dominant_script("1884 - 12.") is None


def test_clean_rows_relabels_drops_and_keeps(monkeypatch):
    import lr_model.data.build_manifest as bm

    monkeypatch.setattr(bm, "DROP_SOURCES", {"pl_pages"})
    monkeypatch.setattr(bm, "RELABEL_BY_SCRIPT", {("hi_lines", "LATIN"): "en"})
    rows = [
        _row("hi_lines", "hi", "कथक, भरतनाट्यम"),  # keep
        _row("hi_lines", "hi", "Sepals are often waxy"),  # English line -> en
        _row("rukopys_uk", "uk", "Hello there"),  # Latin text labelled uk -> drop
        _row("et_lines", "et", "1884"),  # no letters -> drop
        _row("pl_pages", "pl", None),  # unreliable source -> drop
        _row("aarhus_da", "da", None),  # no text -> keep
        _row("kmnist_ja", "ja", "ひらがな"),  # hiragana is valid for ja
    ]
    kept, stats = clean_rows(rows)
    langs = {r["id"]: r["language"] for r in kept}
    assert langs == {
        "hi_lines-कथक, भरतनाट्यम": "hi",
        "hi_lines-Sepals are often waxy": "en",
        "aarhus_da-None": "da",
        "kmnist_ja-ひらがな": "ja",
    }
    assert stats["relabel:hi_lines->en"] == 1
    assert stats["drop_script_mismatch"] == 1
    assert stats["drop_no_letters"] == 1
    assert stats["drop_source:pl_pages"] == 1
    assert rows[1]["language"] == "hi"  # input rows are not mutated


def test_cross_source_overlap_flags_reuploads():
    """A source re-uploaded under a new name is flagged; unrelated sources are not."""
    from lr_model.data.build_manifest import cross_source_overlap

    texts = [f"handschrift zeile nummer {i}" for i in range(20)]
    rows = [{"language": "de", "source": "a", "text": t} for t in texts]
    rows += [{"language": "de", "source": "b", "text": t.upper()} for t in texts[:10]]
    rows += [{"language": "de", "source": "c", "text": f"anderer text {i} hier"} for i in range(20)]
    rows += [{"language": "de", "source": "augmented_format", "text": t} for t in texts]
    assert cross_source_overlap(rows) == [("de", "a", "b", 1.0)]


def test_duplicate_sources_are_dropped():
    from lr_model.data.build_manifest import DROP_SOURCES

    assert {"ar_khatt_lines", "de_fhswf_lines", "th_hw_textdisjoint", "ru_hw_pages"} <= DROP_SOURCES


def test_printed_hi_lines_is_dropped():
    kept, stats = clean_rows([_row("hi_lines", "hi", "कथक")])
    assert kept == [] and stats["drop_source:hi_lines"] == 1


def test_drop_orphans():
    from lr_model.data.build_manifest import drop_orphans

    rows = [
        {"id": "a"},
        {"id": "b", "parent_id": "a"},
        {"id": "c", "parent_id": "gone"},
        {"id": "d", "parent_id": ["a", "gone"]},
    ]
    kept, n = drop_orphans(rows)
    assert [r["id"] for r in kept] == ["a", "b"] and n == 2


def test_split_drops_augmentations_of_holdout_rows():
    from lr_model.data.splits import build_splits

    rows = [{"id": f"h{i}", "source": "hold_src", "language": "fr", "image": f"h{i}"} for i in range(5)]
    rows += [{"id": f"t{i}", "source": "train_src", "language": "fr", "image": f"t{i}"} for i in range(50)]
    rows += [
        {"id": "a1", "source": "augmented_format", "language": "fr", "image": "a1", "parent_id": "h0"},
        {"id": "a2", "source": "augmented_format", "language": "fr", "image": "a2", "parent_id": ["h1", "t0"]},
    ]
    sp = build_splits(rows, holdout_sources=["hold_src"])
    train_ids = {r["id"] for r in sp["train"]}
    assert "a1" not in train_ids and "a2" not in train_ids


def test_holdout_skips_rows_without_language_content():
    from lr_model.data.splits import build_splits

    rows = [
        {"id": "s", "source": "h", "language": "de", "image": "s", "text": "FRA ANGELICO"},
        {"id": "l", "source": "h", "language": "de", "image": "l", "text": "Überreste der alten Stadtbefestigung"},
        {"id": "n", "source": "h", "language": "da", "image": "n", "text": None},
        {"id": "t", "source": "tr", "language": "de", "image": "t", "text": "x"},
    ]
    ids = {r["id"] for r in build_splits(rows, holdout_sources=["h"])["holdout"]}
    assert ids == {"l", "n"}
