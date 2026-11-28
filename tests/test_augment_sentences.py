"""Tests for lr_model.augment.sentences (CPU, no optional deps, tmp corpora)."""

import json
import random
from pathlib import Path

from lr_model.augment.sentences import (
    ISO3_TO_ISO1,
    TARGET_LANGS,
    SentenceCorpus,
    build_sentences_jsonl,
    clean_sentence,
)


def _write_jsonl(root: Path, records: list[dict]) -> None:
    root.mkdir(parents=True, exist_ok=True)
    with (root / "sentences.jsonl").open("w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def test_iso3_mapping_covers_30_target_langs() -> None:
    missing = [lang for lang in TARGET_LANGS if lang not in ISO3_TO_ISO1.values()]
    assert missing == []
    assert len(TARGET_LANGS) == 30


def test_clean_sentence_filters_junk() -> None:
    assert clean_sentence("  Hello   world  ") == "Hello world"
    assert clean_sentence("see https://example.com now") is None
    assert clean_sentence("hi") is None  # too short
    assert clean_sentence("x" * 500) is None  # too long
    assert clean_sentence("# comment") is None


def test_corpus_samples_correct_language(tmp_path: Path) -> None:
    _write_jsonl(
        tmp_path,
        [
            {"lang": "pl", "text": "To jest polskie zdanie testowe.", "src": "tatoeba:pol"},
            {"lang": "pl", "text": "Kolejne zdanie po polsku tutaj.", "src": "tatoeba:pol"},
            {"lang": "de", "text": "Dies ist ein deutscher Testsatz.", "src": "tatoeba:deu"},
        ],
    )
    corpus = SentenceCorpus(tmp_path)
    assert set(corpus.langs()) == {"pl", "de"}
    rng = random.Random(0)
    for _ in range(20):
        s = corpus.sample("pl", rng=rng)
        assert "polsk" in s or "zdanie" in s
    assert "deutscher" in corpus.sample("de", rng=rng)


def test_corpus_sample_unknown_lang_raises(tmp_path: Path) -> None:
    _write_jsonl(tmp_path, [{"lang": "pl", "text": "Po polsku jest tak.", "src": "tatoeba:pol"}])
    corpus = SentenceCorpus(tmp_path)
    try:
        corpus.sample("xx")
        raised = False
    except KeyError as e:
        raised = "xx" in str(e)
    assert raised


def test_build_sentences_jsonl_from_tatoeba(tmp_path: Path) -> None:
    import bz2

    tatoeba = tmp_path / "tatoeba"
    tatoeba.mkdir()
    rows = [f"{i}\tTo jest zdanie numer {i} po polsku." for i in range(50)]
    rows.append("50\tpol\tTrzykolumnowy wiersz z językiem w środku.")  # id\tlang\ttext
    rows.append("999\tsee https://spam.example.com")  # filtered out
    with bz2.open(tatoeba / "pol_sentences.tsv.bz2", "wt", encoding="utf-8") as f:
        f.write("\n".join(rows))
    out = tmp_path / "sentences.jsonl"
    counts = build_sentences_jsonl(tatoeba, out, per_lang_cap=1000)
    assert counts == {"pl": 51}  # 50 two-column rows + 1 three-column (id\tlang\ttext)
    recs = [json.loads(line) for line in out.read_text(encoding="utf-8").splitlines()]
    assert all(r["lang"] == "pl" and r["src"] == "tatoeba:pol" for r in recs)
    assert all("https" not in r["text"] for r in recs)
    # the 3-column row must not leak the lang code into the text
    assert any(r["text"] == "Trzykolumnowy wiersz z językiem w środku." for r in recs)
    # and the corpus can read it back
    corpus = SentenceCorpus(tmp_path)
    assert len(corpus.langs()) == 1
    assert "polsku" in corpus.sample("pl", rng=random.Random(1))
