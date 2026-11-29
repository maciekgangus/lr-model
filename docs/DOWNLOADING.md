# Skrypty pobierające dane — LR model

Stan na 2026-11-27: **72,8 GB** pobrane, `data/processed/manifest.jsonl` = **301 460 wierszy**, wszystkie 30 języków pokryte. Pełny rejestr: `data/raw/REGISTRY.md`, raport: `docs/data-download-report.md`, katalog źródeł: `docs/data-catalog.md` + `docs/research/`.

## Spis skryptów

| Skrypt | Rola | Jak uruchomić |
|---|---|---|
| `scripts/download_p0.py` | Główny downloader zbiorów P0 (HF hub + bezpośrednie zipy). Idempotentny i resumowalny — stan w `data/raw/state.json`, pomija skończone źródła, deduplikuje row-id. | `uv run --with huggingface_hub --with datasets python scripts/download_p0.py` |
| `src/lr_model/data/build_manifest.py` | Scala `data/processed/rows/*.jsonl` → `data/processed/manifest.jsonl` (walidacja schematu, dedup, obrazy pod `data/processed/images/`). | `make data` lub `uv run python -m lr_model.data.build_manifest` |
| `src/lr_model/augment/sentences.py` | Buduje `data/corpora/sentences.jsonl` z Tatoeba (30 języków). | przez CLI modułu, patrz `docs/augmentation-design.md` |

## Opcje `download_p0.py`

```
--only a,b,c      tylko wskazane źródła (nazwy jak w REGISTRY.md)
--skip a,b        pomiń źródła
--budget-gb 80    globalny budżet dysku (default 80)
--force           przelicz nawet ukończone źródła
--list            wypisz listę źródeł i statusów
```

Zmienne środowiskowe: `HF_TOKEN` / `HUGGINGFACE_HUB_TOKEN` — odblokowuje gated HF repos (ivrit-ai, 5CD-AI VietHTR). Bez tokena są oznaczane `GATED`.

## Co gdzie ląduje

```
data/raw/<source>/...              archiwum + state.json
data/raw/REGISTRY.md               rejestr źródeł (URL, licencja, rozmiar, status, sha256)
data/processed/images/<source>/<lang>/...   znormalizowane obrazy
data/processed/rows/<source>.jsonl          wiersze manifestu
data/processed/manifest.jsonl      scalony manifest (make data)
data/corpora/                      korpusy tekstowe (Tatoeba → sentences.jsonl)
```

Schemat wiersza manifestu: `{"id", "source", "language" (ISO 639-1), "image", "text"?, "boxes"?, "width", "height"}` — zbiory scene-text ze słowami → jeden wiersz per quad; zbiory line/page → jeden wiersz per obraz/linia.

## Pobrane źródła (status OK, 33)

IAM-line (en), RIMES-line (fr), CASIA-HWDB2-line (zh), KHATT lines+paragraphs (ar), Thai handwriting (th), niemieckie linie (de), estońskie linie (et), czeski synth (cs), hindi linie + Indic-HW-WILD (hi), wietnamskie linie (vi), tureckie słowa (tr), włoskie słowa (it), portugalskie obrazy (pt), koreańskie notatki x2 (ko), hebrajskie znaki (he), KMNIST (ja), polskie strony (pl), duńskie x2 (da), COCO-Text v2 (en), EvArEST (ar), RUKOPYS (uk), HWR200 (ru), docatlas_subset (80+ języków, strony dokumentów), Synthdog subset (100 języków, syntetyk), greckie linie (el), ICDAR2015 (en), HierText (en), Total-Text (en), TextOCR (en, adnotacje).

## Zablokowane / do dogadania (nieblokujące)

- **MLT-2017 (ch=8) i MLT-2019 (ch=15)** — rejestracja na rrc.cvc.uab.es: `https://rrc.cvc.uab.es/?ch=8&com=downloads`, `?ch=15&com=downloads` (10 języków, tagi języka per słowo — kluczowe dla testu in-the-wild)
- **GATED (HF_TOKEN)**: `ivrit-ai/hebrew-handwriting-ocr-benchmark`, `5CD-AI/VietHTR-Line`
- **BLOCKED**: `interfaze-ai/ocr-mlt-50m` (placeholder na HF, prawdziwe 2,3 TB gdzie indziej); rrc.cvc.uab.es blokuje bezpośrednie zipy (użyto mirrorów HF)
- **TODO z URL-ami**: PERO/HaCzech (LINDAT), SCUT-HCCDoc (formularz GitHub), Khayyam (fa), NUST-UHWR (ur, Zenodo), IIIT-INDIC-HW-WORDS (formularz CVIT)
- **Najcieńsze klasy do dobicia**: hu (38), sk (102), nl/sv/fi/ro/lt (~120–140), es (361), pt (267) — przez gated sets, MLT-19 i wyższe capy docatlas/Synthdog

## Zasady licencyjne przy pobieraniu

Trening + publikacja wyników = OK dla każdej licencji research. **Redestrybucja danych/pochodnych tylko CC BY / BY-SA / BSD / MIT / Apache / OpenRAIL** — szczegóły i 51 flag NC/ND: `docs/data-catalog.md` sekcja "Flagi licencyjne". Dane nigdy nie są commitowane (`.gitignore`).
