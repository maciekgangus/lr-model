"""Label-hygiene rules applied when building the manifest (pure python)."""

from lr_model.data.build_manifest import clean_rows, dominant_script


def _row(source, lang, text):
    return {"id": f"{source}-{text}", "source": source, "language": lang, "text": text}


def test_dominant_script():
    assert dominant_script("Hello, world") == "LATIN"
    assert dominant_script("कथक, भरतनाट्यम") == "DEVANAGARI"
    assert dominant_script("Кого мы называем") == "CYRILLIC"
    assert dominant_script("1884 - 12.") is None


def test_clean_rows_relabels_drops_and_keeps():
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
