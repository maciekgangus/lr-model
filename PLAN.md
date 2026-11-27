# PLAN — LR model: rozpoznawanie języka z tekstu pisanego (OCR-owego)

## 0. Cel i definicja sukcesu

- **Wejście:** obraz — skan/zdjęcie dokumentu, notatki odręcznej, tablicy, szyldu, bilboardu (in the wild).
- **Wyjście:** etykieta języka (docelowo 25+ klas), opcjonalnie też skrypt pisma + confidence + regiony tekstu, na których bazuje decyzja.
- **Metryki:** top-1 / top-3 accuracy, macro-F1, F1 per język, macierz konfuzji pogrupowana per skrypt, osobny test na zbiorze w pełni "in the wild".

---

## 1. Setup repo

- Układ katalogów:
  ```
  configs/            # YAML-e eksperymentów (hydra/omegaconf)
  src/lr_model/
    data/             # loadery datasetów, manifesty, splitowanie
    augment/          # pipeline inpainting + render tekstu
    models/           # backbone'y, głowy, hierarchiczny klasyfikator
    train/            # pętla treningowa, lossy, metryki
    eval/             # ewaluacja, raporty, confusion matrix
    api/              # FastAPI demo
  data/               # gitignored — raw + przetworzone dane (DVC / HF datasets)
  experiments/        # wyniki (MLflow/W&B), logi
  notebooks/          # eksploracja, prototypy
  tests/              # pytest
  docs/               # dokumentacja, ADR
  ```
- Tooling: `uv` + `pyproject.toml`, `pre-commit` (ruff, mypy), `pytest`, `Makefile`/`task` z komendami, GitHub Actions (lint + test + build), `README` z quickstartem, `LICENSE`, `.gitignore` (dane, checkpointy, cache), seed/determinism, wymagania GPU (torch cu12x).
- Experiment tracking: W&B lub MLflow — każdy run = config + seed + hash commita.

## 2. Datasety (research + pobranie + katalog)

Kategorie źródeł:

- **Handwriting offline (linie/słowa/strony):**
  - angielski: IAM, Bentham, George Washington
  - francuski: RIMES (wymaga rejestracji)
  - europejskie multi-językowe pismo odręczne: **CVL-Database** (7 języków)
  - japoński: Kuzushiji (Kuzushiji-MNIST/49/Kanji, `rois-codh/kmnist`)
  - chiński: CASIA-HWDB, **SCUT-HCCDoc** (camera-captured, in-the-wild dokumenty)
  - koreański: RanPil, Nexdata Korean handwriting (HF), HumynLabs/Korean_Handwritten_Notes_Dataset
  - arabski: KHATT, AHDB, IFN/ENIT
  - hindi/bengalski/tajski: zgodnie z surveyami HTR (PMC "Handwritten Text Recognition: A Survey")
- **Scene text in the wild (tablice, szyldy, bilboardy, ulica):**
  - ICDAR 2015, ICDAR 2017 MLT, **ICDAR 2019 MLT** (10 języków: ar, bn, zh, en, fr, de, hi, it, ja, ko)
  - ICDAR 2019 ReCTS (szyldy sklepowe), SVT, SVT-PC, IIIT5K, COCO-Text, Total-Text, TextOCR, Open Images text
- **Katalogi/listy do dalszego kopania:**
  - `xinke-wang/OCRDatasets`, `janzd/awesome-scene-text`, `HCIILAB/Scene-Text-Recognition-Recommendations` (SOTA + datasety)
  - Hugging Face datasets (wyszukiwanie per język + "handwriting" / "scene text")
- **Korpusy tekstowe per język** (do renderowania tekstu w augmentacji): Tatoeba, UDHR, Wikipedia, OSCAR/Common Crawl, Leipzig Corpora.
- Wyjście tej fazy: `docs/data-catalog.md` — tabela źródeł: język, typ (handwriting/scene), licencja, rozmiar, link, status pobrania.

## 3. Zestaw języków (cel: 25+, zamrozić na starcie)

Propozycja 30 klas:

| Grupa | Języki |
|---|---|
| Europa, łacina (18) | en, pl, de, fr, es, it, pt, nl, cs, sk, hu, ro, tr, sv, da, fi, et, lt |
| Cyrylica / inne europejskie (4) | ru, uk, bg, el |
| Azja / Bliski Wschód (8) | zh, ja, ko, hi, th, vi, ar, he |

Rozszerzenia (kolejna iteracja): bn, ta, ka, hy, fa, ur, sr, lv, sl, hr.

- Uwaga projektowa: klasyfikacja **hierarchiczna** — najpierw skrypt (łacina / cyrylica / greka / arabski / CJK / dewanagari / tajski / hebrajski), potem język w ramach skryptu. Mniej klas na głowę, lepsza accuracy.

## 4. Augmentacja z inpaintingiem (rdzeń projektu)

Pipeline per obraz:

1. **Detekcja + rozpoznanie:** PaddleOCR 3.x (PP-OCRv5, moduł `text_detection`) → bounding boxy (wielokąty) + tekst.
2. **Maska i czyszczenie tła:** suma boxów tekstu, dilate + feather → inpainting tła modelem typu **LaMa / MAT / SD-inpaint**. Wariant "erase-all" (jak w Type-R): wyciąć WSZYSTKIE regiony tekstu, żeby inpainting nie dorysowywał artefaktów literowych.
3. **Render nowego tekstu w zwolnione miejsce:**
   - fraza losowana z korpusu docelowego języka (Tatoeba/UDHR/Wiki),
   - czcionka z puli: systemowe + Google Fonts + **fonty handwritingowe**,
   - geometria: homografia z 4 rogów boxa (perspektywa), rozmiar/orientacja dopasowane do oryginału,
   - wygląd: kolor próbkowany z sąsiedztwa, cień, blend mode, lekki blur/JPEG.
4. **Symulacja pisma odręcznego:** fonty handwriting + wariancja (rotacja, grubość linii, "bleed" atramentu: lekki rozmycie + szum), opcjonalnie modele syntezy pisma (RNN Graves — `sjvasquez/handwriting-synthesis`; GAN stylizacji — `jeina7/GAN-handwriting-styler`) albo konwersja stylu.
5. **Uzupełnienie generatywne (opcjonalnie):** AnyText/AnyText2, TextDiffuser, GlyphControl/SDXL — generacja tekstu wielojęzycznego w scenie; dobre jako źródło in-the-wild, mniej kontroli nad językiem → traktować jako suplement, nie główne źródło.
6. **Klasyczne augmentacje doklejane na końcu:** perspektywa, oświetlenie, blur, szum, kompresja JPEG, elastic distortion, rotacja, cutout.

## 5. Walidacja wyników augmentacji

- **Automatyczna (OCR round-trip):** PaddleOCR na wyniku — czy rozpoznany tekst == zadany (word accuracy / CER per język); czy liczba wykrytych boxów się zgadza; metryki jakości patcha (LPIPS/FID względem tła); detekcja resztek liter.
- **Półautomatyczna:** mały klasyfikator jakości (good/bad) trenowany na ręcznie oznaczonej próbce.
- **Ręczna:** losowa próbka ~500 obrazów do przeglądu + golden set.
- **A/B:** model na zbiorze augmentowanym vs bez — walidacja in-the-wild decyduje, które augmentacje zostają.

## 6. Zbiory treningowe

- Split **per źródło** (train/val/test rozdzielne zbiory ICDAR/HF), stratified per język — bez leakage między splitami.
- Test = wyłącznie in-the-wild (ReCTS, MLT-19, COCO-Text/Total-Text).
- Balans klas: cap per język + oversampling rzadkich języków; osobny zbiór "trudny".
- Label cleaning: heurystyki per skrypt (czy rozpoznany tekst zawiera znaki alfabetu danego języka), odrzut konfliktów.
- Format: `data/processed/manifest.jsonl` + obrazy; wersjonowanie DVC lub HF datasets; skrypt `make data` odtwarzający wszystko od zera.

## 7. Architektura modelu (benchmark 3 wariantów)

- **A) Baseline — "choinka" depthwise:** lekki CNN depthwise-separable, rosnąca liczba kanałów przy zwężaniu rozdzielczości, global average pooling, FC → N klas. Wejście: cały obraz (ew. kafelki). Szybki, tani punkt odniesienia.
- **B) PaddleOCR bez dekodera + nowe głowy:** encoder detekcji PP-OCRv5 jako backbone, usunięty decoder, głowa klasyfikacji języka na feature mapach regionów tekstowych + agregacja na poziomie obrazu (mean/max/głosowanie/attention). Opcjonalna głowa skryptu przed językiem (hierarchia).
- **C) Lekki Transformer:** MobileViT / EfficientFormer / TinyViT na całym obrazie lub na wycinkach tekstowych (challenger).
- **D) Fallback produkcyjny:** detekcja tekstu (DB/PAN z PaddleOCR) → wycinki → klasyfikator języka per wycinek → agregacja.
- Decyzja: start od A, potem B (największy potencjał — korzysta z wiedzy z detekcji), C jako challenger. Loss: cross-entropy + **focal loss** (nierównowaga klas) + label smoothing.
- Eksport: ONNX (+ TensorRT) i API FastAPI zwracające `{language, confidence, script, regions}`.

## 8. Ewaluacja i iteracja

- macro-F1, per-language F1, top-3, confusion matrix per skrypt; osobny raport dla trudnych przypadków (niskia rozdzielczość, krzywe kadrowanie, mieszany język na obrazie).
- Każdy eksperyment w W&B/MLflow z configiem i seedem.

## 9. Harmonogram (8–10 tygodni)

| Tydzień | Zakres |
|---|---|
| 1 | Setup repo, środowisko GPU, pipeline danych v0, pierwsze datasety |
| 2 | Pełny research datasetów, pobranie, `docs/data-catalog.md` |
| 3 | Zamrożenie języków, korpusy tekstowe, label cleaning |
| 4–5 | Pipeline augmentacji (inpainting + render) v1 + walidacja |
| 6 | Zamrożone zbiory train/val/test, baseline model A |
| 7–8 | Architektury B i C, benchmark, wybór |
| 9 | Ewaluacja końcowa, raport, demo/API |
| 10 | Bufor, dokumentacja, hardening |

## 10. Ryzyka

- Licencje/rejestracje (RIMES, KHATT...) — plan B: syntetyka + publiczne HF datasets.
- Jakość inpaintingu na gęstym tekście — bramka jakości OCR round-trip.
- Nierównowaga klas — balansowanie + focal loss.
- Leakage train/test — split per źródło.

## 11. Skille do pobrania z GitHub

| Do czego | Repo |
|---|---|
| Planowanie / PM / orkiestracja projektu | `petestewart/claude-skills` (project planning pipelines), `alirezarezvani/claude-skills` (sekcja `project-management`, 410 skillów) |
| Research naukowy (literatura HTR / scene text / lang-ID) | `K-Dense-AI/claude-scientific-skills` (literature-review, arxiv, pubmed...), `Orchestra-Research/AI-Research-SKILLs` |
| MLOps / eksperymenty / dane | `fmind/mlops-coding-skills` lub `timwukp/MLOps-agent-skills` (25 skillów MLOps/LLMOps) |
| Lista 1000+ skillów do przejrzenia | `VoltAgent/awesome-agent-skills`, `linny006/awesome-agent-skills`, `scienceaix/agentskills` |
| Katalogi datasetów OCR (nie skill, ale arsenał) | `xinke-wang/OCRDatasets`, `janzd/awesome-scene-text`, `HCIILAB/Scene-Text-Recognition-Recommendations` |
| Własny skill projektu | stworzyć przez `vibe:skill-creator` — runbook LR: komendy setupu, `make data`, pipeline augmentacji, trening, eval |

Instalacja skillów zgodnie z Agent Skills standard (np. `npx ai-agent-skills install <autor>/<repo>/<ścieżka>`) lub przez marketplace pluginów / clone do katalogu skillsów.
