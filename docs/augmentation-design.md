# Projekt pipeline'u augmentacji: inpainting + podmiana tekstu (PLAN.md §4–5)

Status: **prototyp działający na CPU** (2026-11-28). Kod: `src/lr_model/augment/`,
testy: `tests/test_augment_*.py`, fonty: `assets/fonts/`, korpusy: `data/corpora/`.
Research źródłowy: `docs/research/07-text-corpora-fonts.md` (korpusy + fonty per skrypt),
`docs/research/08-licenses-access-synthetic.md` (LaMa/IOPaint, AnyText2, HiGAN/ScrabbleGAN/HWT, licencje).

Celem augmentacji jest **zamiana istniejącego tekstu na obrazie na tekst w wybranym języku**
(z etykietą języka = label treningowy), tak aby powstał wiarygodny obraz „in the wild"
do klasyfikacji języka. Pipeline: wykryj tekst → wymaż tło (inpainting) → wyrenderuj nowy
tekst w zwolnionym miejscu → opcjonalnie zasymuluj pismo odręczne → zwaliduj wynik.

---

## 1. Etapy pipeline'u i przepływ danych (ASCII)

```
                            ┌──────────────────────────────────────────────────────────────┐
   obraz wejściowy          │                        PIPELINE                               │
   (jpg/png/dir) ─────────▶│  1. DETECT   backend detekcji → lista Quad (4-punktowe wielokąty│
                            │              + opcjonalnie rozpoznany tekst (rec_texts)         │
                            │  2. MASK     suma wielokątów → dilate → feather (GaussianBlur)   │
                            │              tryb erase-all: maskujemy WSZYSTKIE quady            │
                            │  3. INPAINT  backend inpaintingu wypełnia zamaskowane piksele     │
                            │  4. RENDER   per wybrany quad: losowe zdanie (lang) → font per    │
                            │              skrypt → warstwa RGBA → homografia do quada →        │
                            │              kolor atramentu z obwódki → alpha-blend (+cień)      │
                            │  5. HANDWRITING (p≈handwriting_prob) warstwa zamiast kroju:      │
                            │              jitter per glif, krzywa bazowej, wght, ink bleed     │
                            │  6. SAVE     out/<stem>_aug.png + <stem>_mask.png + metadata.jsonl│
                            └──────────────────────────────────────────────────────────────┘
                                                              │
                                                              ▼
                            ┌──────────────────────────────────────────────────────────────┐
                            │  7. VALIDATE  strukturalne: rozmiar zachowany, pokrycie quada │
                            │  maską renderu, liczba pikseli; opcjonalnie OCR round-trip    │
                            │  (CER / word-acc) gdy zainstalowany paddleocr               │
                            └──────────────────────────────────────────────────────────────┘

   dane wejściowe:                artefakty wyjściowe (per obraz źródłowy):
   data/processed/manifest.jsonl  experiments/augmentation-examples/
   + obrazy (ICDAR/MLT/ReCTS…)    ├── <stem>_aug.png        obraz po augmentacji
   lub katalog z obrazami         ├── <stem>_mask.png       maska wyrenderowanego tekstu
                                  ├── metadata.jsonl        1 rekord per podmieniony quad
                                  ├── validation.jsonl      wyniki walidacji (validate.py)
                                  └── run_config.json       zamrożona konfiguracja runu

   źródła tekstowe:               źródła fontów:
   data/corpora/sentences.jsonl   assets/fonts/*.ttf  (+ fonts.json, OFL.txt)
   {lang, text, src}              data/fonts/ (gitignored — pełne CJK/Noto na GPU box)
   ← Tatoeba per-language TSV.bz2 (CC-BY 2.0 FR), 30 języków, ~565k zdań
```

Kolejność per obraz (`pipeline.process_image`): detekcja → wybór ≤ `max_quads_per_image`
quadów → maska (erase-all lub tylko wybrane) → inpainting **raz** na obraz → per quad:
losowy język z `target_langs` → losowe zdanie z korpusu → `guess_script` → font z puli →
warstwa (print lub handwriting) → homografia + kompozycja → zapis.

---

## 2. Moduły i interfejsy (`src/lr_model/augment/`)

| Moduł | Kluczowe API | Uwagi |
|---|---|---|
| `detect.py` | `Quad(points, text, score)` (`.area/.width/.height/.to_list()`), `DetectionBackend` (Protocol: `name`, `detect(image_bgr) -> list[Quad]`), `PaddleOCRBackend`, `MockBackend`, `get_detector("auto")` | `Quad.__post_init__` porządkuje rogi TL,TR,BR,BL (`order_corners`) |
| `inpaint.py` | `build_mask(shape, quads, dilate, feather) -> float32 0..1`, `build_erase_all_mask(...)`, `InpaintBackend` (Protocol: `inpaint(image_bgr, mask)`), `TeleaBackend`, `LaMaBackend`, `SDInpaintBackend`, `get_inpainter(name)` | maska = wypełnione wielokąty → dilate (elipsa) → Gaussian feather |
| `render.py` | `guess_script(text)`, `raqm_available()`, `shape_text(text, script, lang)`, `FontPool(dirs).for_script(script, rng)`, `render_text_layer(...) -> RGBA`, `render_into_quad(img, quad, layer, shadow) -> (img, mask)`, `sample_ink_color(img, quad, rng)`, `quad_size(quad)` | homografia `cv2.getPerspectiveTransform` + `warpPerspective`; alpha-blend; ink = mediana obwódki quada skalowana kontrastem |
| `handwriting.py` | `HandwritingStyle` (dataclass z wszystkimi parametrami), `render_handwriting_layer(text, font_path, w, h, ink, lang, style, rng) -> RGBA` | per-glifowy jitter tylko dla skryptów nieskładających się (`SHAPED_SCRIPTS` idą całą linią przez raqm) |
| `sentences.py` | `SentenceCorpus(root).sample(lang, rng, min_chars, max_chars)`, `build_sentences_jsonl(tatoeba_dir, out, per_lang_cap)`, `ISO3_TO_ISO1`, `TARGET_LANGS`, `clean_sentence()` | CLI: `python -m lr_model.augment.sentences --tatoeba-dir … --out …` |
| `pipeline.py` | `PipelineConfig` (dataclass, YAML-serializable), `process_image(path, cfg, detector, inpainter, corpus, font_pool, rng) -> list[dict]`, `run(cfg) -> summary`, CLI `python -m lr_model.augment.pipeline …` | zapisuje obraz + maskę + `metadata.jsonl` + `run_config.json` |
| `validate.py` | `validate_record(rec, ocr) -> dict`, `validate_dir(out, use_ocr) -> summary`, `quad_coverage(mask, quad)`, `cer()`, `word_accuracy()`, `_OCREngine` (lazy PaddleOCR) | CLI: `python -m lr_model.augment.validate --out …` |

Każdy etap ma **interfejs protokołu** (`DetectionBackend`, `InpaintBackend`) — backendy
dokleja się bez ruszania orkiestracji (zob. §3).

### Rekord metadata.jsonl (per podmieniony quad)

```json
{"source_image": "…", "out_image": "…", "mask_image": "…", "quad_index": 0,
 "quad": [[x,y]×4], "old_text": "…", "new_text": "…", "lang": "pl", "script": "latin",
 "font": "Caveat-wght", "mode": "handwriting", "shadow": true, "ink_bgr": [..],
 "detector": "mock", "inpainter": "telea", "image_shape": [h,w,3], "n_quads": 2,
 "params": {"erase_all": true, "dilate": 6, "feather": 9, "handwriting": {…}},
 "status": "ok"}
```

---

## 3. Wymienne backendy (pluggable)

### 3.1 Detekcja — `detect.py`

- **`PaddleOCRBackend`** (preferowany, GPU box): `paddleocr.PaddleOCR` z modułem
  `text_detection` (PP-OCRv5). Import **leniwy** — `paddleocr_available()` sprawdza
  `importlib.import_module("paddleocr")`; konstruktor rzuca czytelny `RuntimeError`
  gdy paczki nie ma. Obsługuje API 3.x (`predict()` → dict z `dt_polys`/`rec_texts`/
  `rec_scores`) i legacy 2.x (`ocr()` → `[[box, (text, score)]]`).
- **`MockBackend`** (CPU, deterministyczny, fallback/testy): Otsu threshold
  (opcja `invert` dla jasnego tekstu na ciemnym) → Gaussian blur → MORPH_CLOSE
  (jądro 15×5 scala glify linii) → `findContours` → `minAreaRect` → `Quad`.
  Parametry: `min_area`, `max_area_frac`, `blur`, `close_kernel`.
- `get_detector("auto")` = paddleocr gdy zainstalowany, inaczej mock.

### 3.2 Inpainting — `inpaint.py`

| backend | kiedy | uwagi/licencja |
|---|---|---|
| `TeleaBackend` (**domyślny na CPU**) | zawsze dostępny | `cv2.inpaint(..., INPAINT_TELEA)`; maska >0.5 jako uint8; szybki, deterministyczny, dobre na gładkie tła |
| `LaMaBackend` | gdy `torch` (CPU lub GPU); wagi przez `torch.hub` (`advimman/lama`, `big_lama`) lub lokalny `model_path` | IOPaint serwuje LaMę — można podać ścieżkę do wag z IOPaint; **wagi big-lama są research-only** (Places365, patrz research/08 §C) — nie rozpowszechniać wag ani outputów komercyjnych |
| `SDInpaintBackend` | placeholder na GPU (diffusers, `runwayml/stable-diffusion-inpainting`) | OpenRAIL-M — licencja z ograniczeniami użycia; `inpaint()` na razie rzuca `NotImplementedError` z instrukcją podłączenia |

Maska: `build_mask` — wypełnione quady → `dilate` (domyślnie 6 px, żeby zmazać też
halo wokół liter) → feather (Gaussian σ=9) dla płynnego blendu na brzegu.
`build_erase_all_mask` = maska nad **wszystkimi** quadami (styl Type-R: inpainter
nie dorysowuje artefaktów literowych w regionach, których nie podmieniamy).

### 3.3 Renderowanie — `render.py` (PIL/FreeType + libraqm)

- **Fonty**: TTF/OTF (PIL nie czyta WOFF2). Pula w `assets/fonts/` (9 fontów OFL,
  ~4,9 MB — szczegóły §6.2) + `data/fonts/` na pełne CJK/Noto. Pokrycie skryptu
  per plik w `assets/fonts/fonts.json` (fallback: heurystyka po nazwie pliku).
- **Shaping skryptów złożonych** (arabic/hebrew/devanagari/thai):
  - sprawdzamy `PIL.features.check("raqm")` — w tym środowisku **True**
    (libraqm = HarfBuzz + FriBiDi); wtedy `draw.text(..., direction="rtl",
    language=lang)` dla RTL i raqm robi shaping (arabskie formy połączone, ligatury
    dewanagari, znaki nad/pod linią w thai).
  - **fallback bez raqm**: dla arabic/hebrew — `arabic_reshaper` + `python-bidi`
    (`get_display(reshape(text))`), jeśli zainstalowane (opcjonalne deps);
    pozostałe skrypty renderują się „gołe” (brak łączenia — udokumentowana
    degradacja). Alternatywa: `uharfbuzz` (ręczny shaping → glyfy → FreeType).
  - CJK nie wymaga shapingu (każdy znak osobno), ale per-glifowy jitter w trybie
    handwriting jest dla CJK OK (znaki są niezależne).
- **Geometria**: warstwa RGBA w rozmiarze quada (shrink-to-fit: zmniejszamy font
  aż zawinięty tekst zmieści się w ≤ `max_lines` liniach; pojedyncze za długie
  „słowo” (CJK bez spacji) tniemy per klaster grafemowy) → homografia
  `getPerspectiveTransform(src_rect → quad)` → `warpPerspective` → alpha-blend.
- **Kolor atramentu**: mediana pikseli z obwódki quada (pierścień = quad skalowany
  ×1.6 wokół centroidu minus quad); jasne tło → ciemny atrament (`bg * contrast`),
  ciemne tło → jasny; + jitter.
- **Cień**: opcjonalny (`shadow_prob`), przesunięta+rozmyta maska alfa × 0.35.

### 3.4 Symulacja pisma odręcznego — `handwriting.py`

`HandwritingStyle` (wszystkie parametry w configu):

- **font handwritingowy** z puli OFL (Caveat, Marck Script, Aref Ruqaa, Kalam,
  Charmonman, Ma Shan Zheng, Klee One, Nanum Brush Script…),
- **zmienny font wght**: `font.set_variation_by_axes([w])` — baza `weight_base`
  ± `weight_jitter` per glif (symulacja nacisku długopisu; działa gdy font ma oś
  `wght` — sprawdzane przez `get_variation_axes()`),
- **jitter per glif**: rotacja ±`rot_deg`, skala ±`scale_jitter`, offset
  ±`offset_jitter`, odstęp ±`spacing_jitter` (klastrach grafemowych, nie bajtach —
  `cluster_graphemes` trzyma znaki łączone z bazą),
- **krzywa linii bazowej**: `baseline_curve * H * sin(2πt)` + szum `baseline_noise`,
- **globalny slant** (shear przez `cv2.warpAffine`),
- **ink bleed**: Gaussian blur σ=`bleed_sigma` + szum multiplikatywny
  ±`bleed_noise` na kanale alfa przed kompozycją,
- supersampling ×2 dla gładkich krawędzi.

Skrypty kształtowane (`SHAPED_SCRIPTS` = arabic, hebrew, devanagari, thai) renderowane
**całą linią** przez raqm (per-glifowy jitter zepsułby łączenie) — dostają tylko
parametry globalne (slant, wght, bleed). Modele HTG (ScrabbleGAN/HWT/HiGAN — wszystkie
MIT, research/08 §B) można podłączyć jako kolejny backend stylu później; patrz §7.

---

## 4. Schema konfiguracji

`PipelineConfig` (dataclass w `pipeline.py`) — serializowalna do YAML
(`PipelineConfig.from_yaml(path, **cli_overrides)`), CLI nadpisuje YAML:

```yaml
# configs/augmentation.example.yaml
input: data/processed/images          # plik lub katalog
out: experiments/augmentation-examples
target_langs: [pl, de, fr, en, ar]    # ISO 639-1, losowane per quad
limit: 20
detector: auto                        # auto | paddleocr | mock
inpainter: telea                      # telea | lama | iopaint | sd-inpaint
erase_all: true                       # maskuj wszystkie quady (styl Type-R)
max_quads_per_image: 4
handwriting_prob: 0.5                 # p trybu "odręcznego" per quad
shadow_prob: 0.3
min_chars: 10                         # długość losowanego zdania (znaki)
max_chars: 60
seed: 0
corpora: data/corpora                 # katalog z sentences.jsonl
font_dirs: [assets/fonts, data/fonts]
dilate: 6                             # maska: dilate px
feather: 9                            # maska: sigma feather
inpaint_radius: 4                     # Telea radius
handwriting:                          # HandwritingStyle — wszystkie pola opcjonalne
  rot_deg: 5.0
  scale_jitter: 0.15
  offset_jitter: 0.10
  spacing_jitter: 0.10
  baseline_curve: 0.18
  baseline_noise: 0.04
  slant: 0.0
  weight_base: 400.0
  weight_jitter: 120.0
  bleed_sigma: 0.7
  bleed_noise: 0.18
```

CLI (przykład z zadania):

```bash
uv run python -m lr_model.augment.pipeline \
    --input <img|dir> --target-langs pl,de \
    --out experiments/augmentation-examples --limit 20
# opcje: --detector auto|paddleocr|mock  --inpainter telea|lama|iopaint|sd-inpaint
#        --mode mixed|print|handwriting  --handwriting-prob 0.5  --erase-all 0|1
#        --max-quads-per-image 4  --seed 0  --corpora data/corpora
#        --fonts assets/fonts,data/fonts  --config configs/augmentation.example.yaml
uv run python -m lr_model.augment.validate --out experiments/augmentation-examples [--no-ocr]
uv run python -m lr_model.augment.sentences --tatoeba-dir data/corpora/tatoeba \
    --out data/corpora/sentences.jsonl --per-lang-cap 20000
```

Deterministyczność: jeden `np.random.default_rng(seed)` per run + `random.Random`
per losowanie zdania (seedowane z rng) — run z tym samym seedem jest odtwarzalny.

---

## 5. Walidacja (`validate.py`, PLAN §5)

- **Strukturalna (zawsze, CPU)** per rekord `status==ok`:
  - `size_preserved` — obraz wyjściowy ma ten sam shape co wejściowy;
  - `mask_coverage` — frakcja pikseli quada pokryta maską renderu; `coverage_ok`
    gdy 0.02 ≤ cov ≤ 1.0;
  - `render_pixels ≥ 30` — czy w ogóle coś wyrenderowano (`render_ok`);
  - `passed` = wszystkie powyższe.
- **OCR round-trip (gdy paddleocr zainstalowany)**: crop quada (+pad 6 px) z obrazu
  wyjściowego → `PaddleOCR` recognize → `cer(new_text, hyp)` i `word_accuracy`.
  Bez paddle: `{"ocr": {"available": false, "skipped": …}}` — walidacja strukturalna
  dalej działa. Podsumowanie: `pass_rate`, `size_preserved_rate`, `coverage_ok_rate`,
  `render_ok_rate`, `ocr_cer_mean` → `validation.jsonl` + stdout.
- **Półautomatyczna/ręczna** (kolejna iteracja): mały klasyfikator good/bad na
  ręcznie oznaczonej próbce + losowy przegląd ~500 obrazów (golden set).

---

## 6. Dane: korpusy i fonty

### 6.1 Korpusy zdań — `data/corpora/`

- `data/corpora/tatoeba/<iso3>_sentences.tsv.bz2` — eksporty Tatoeba per język
  (30 języków, ISO 639-3 → 639-1 w `sentences.ISO3_TO_ISO1`),
  URL: `https://downloads.tatoeba.org/exports/per_language/<iso3>/<iso3>_sentences.tsv.bz2`,
  format `id\ttekst`, **licencja CC-BY 2.0 FR** (atrybucja Tatoeba; zdania część CC0).
- `data/corpora/sentences.jsonl` — zbudowany przez
  `python -m lr_model.augment.sentences` (per-lang cap 20 000, filtracja: długość
  8–200 znaków, bez URL/@, bez linii-komentarzy, deduplikacja): **565 689 zdań,
  30 języków, ~54 MB** (cap 100 MB). Rekord: `{"lang": "pl", "text": "…", "src": "tatoeba:pol"}`.
- `SentenceCorpus.sample(lang, min_chars=10, max_chars=70)` — losowanie frazy O(1)
  z pamięci; fallback gdy brak jsonl: streaming surowych Tatoeba bz2.
- Następne źródła (research/07 §1.2): UDHR + FLORES-200 (oficjalne), OpenSubtitles/TED2020
  (mówione), Leipzig 1M sentences (newsowe), WikiMatrix (średnie) — dopisać jako
  `extra_files` do `build_sentences_jsonl`.

### 6.2 Fonty — `assets/fonts/` (OFL 1.1, razem ~4,9 MB)

| plik | skrypt | uwagi |
|---|---|---|
| Caveat-wght.ttf | latin/cyrillic/greek/vietnamese | **zmienny wght 400–700** |
| MarckScript-Regular.ttf | latin/cyrillic | odręczny |
| Amiri-Regular.ttf | arabic (naskh) | |
| ArefRuqaa-Regular.ttf | arabic (ruqaa = odręczny) | |
| Kalam-Regular.ttf | latin + dewanagari | odręczny |
| Charmonman-Regular.ttf | thai | odręczny |
| NotoSansHebrew-wdth-wght.ttf | hebrew | zmienny wdth+wght |
| MaShanZheng-Regular.ttf | han | **subsetowany** (fonttools) do latin + 1900 najczęstszych hanzi z korpusu zh (pełny plik 5,9 MB) |
| KleeOne-Regular.ttf | japanese | **subsetowany** do latin + kana + 550 kanji z korpusu ja (pełny 8,7 MB) |
| NanumBrushScript-Regular.ttf | hangul | **subsetowany** do latin + wszystkie sylabiki z korpusu ko (pełny 3,6 MB) |

Źródło: `raw.githubusercontent.com/google/fonts/main/ofl/<dir>/<file>` (OFL 1.1,
patrz `assets/fonts/OFL.txt`). Pokrycie skryptów per plik: `assets/fonts/fonts.json`.
Pełne fonty CJK/Noto (5–20 MB każdy) lądują w `data/fonts/` (gitignored) na maszynie
treningowej — `FontPool` bierze oba katalogi. Subsetting: `fonttools subset … --unicodes=<z korpusu> --no-hinting`.

---

## 7. Plan ablacji (co mierzyć w następnej iteracji)

Każda ablacja = osobny run CLI (inny `out` + seed) + `validate_dir` + A/B na walidacji
in-the-wild modelu (PLAN §5):

1. **inpainter**: `telea` vs `lama` (GPU) vs `sd-inpaint` — metryki: pass_rate strukturalny,
   OCR CER round-trip, subiektywny przegląd 500 próbek (artefakty, resztki liter);
2. **erase-all on/off** — czy dorysowane artefakty w niepodmienianych quadach psują label;
3. **mode**: `print` vs `handwriting` vs `mixed` — czy symulacja pisma pomaga klasyfikatorowi
   języka (vs tanie fonty printowe);
4. **handwriting params**: `weight_jitter` 0 vs 120; `bleed_sigma` 0 vs 0.7; `baseline_curve` 0 vs 0.18;
5. **detector**: `mock` vs `paddleocr` — różnica w liczbie/kształcie quadów;
6. **dilate/feather**: 0/0 vs 6/9 vs 12/15 — pokrycie maski vs utrata tła;
7. **font**: handwritingowy vs printowy (Noto) per skrypt;
8. **długość zdania**: min/max chars 10–60 vs 30–120;
9. **backbone HTG** (opcja premium): ScrabbleGAN/HWT/HiGAN (MIT) jako zamiennik
   `handwriting.py` dla łaciny — tylko EN na start (modele trenowane na IAM/CVL).

Decyzja per ablacja: macro-F1 na zbiorze in-the-wild (ReCTS/MLT-19) modelu trenowanego
z/bez danej augmentacji.

---

## 8. Ryzyka i ograniczenia prototypu

- **Jakość inpaintingu na gęstym tekście** — Telea rozmazuje; bramka jakości = OCR
  round-trip + pass_rate; na GPU LaMa/SD da lepsze tło. Ryzyko z PLAN §10.
- **libraqm** — bez niego arabic/hebrew renderują się bez łączenia (fallback
  arabic_reshaper+python-bidi tylko dla RTL). Wymaganie środowiskowe: Pillow
  zbudowany z libraqm (`PIL.features.check("raqm")`); w CI/venv ok, w slim image
  trzeba `apt install libraqm0`.
- **Fonty CJK subsetowane** — rzadkie znaki spoza top-N z korpusu wypadną jako tofu;
  rozszerzenie = większy subset lub pełny font w `data/fonts/`.
- **MockBackend** zakłada ciemny tekst na jasnym tle i linie poziome — dla prawdziwych
  scen (krzywe linie, perspektywa, jasny tekst) potrzebny PaddleOCR (GPU).
- **Per-glifowy jitter psuje skrypty kształtowane** — dlatego `SHAPED_SCRIPTS` idą
  liniowo; nie jitterujemy arabskiego/hebrajskiego/dewanagari/thai per glif.
- **Homografia z 4 rogów** — dla mocno zakrzywionego tekstu (Total-Text) linia prosta
  w quadzie; kolejna iteracja: warp per znak wzdłuż krzywej (quad → łuk).
- **Brak modeli generatywnych w prototypie CPU** — AnyText2/TextDiffuser/GlyphControl
  (GPU, 8–16 GB VRAM) jako suplement in-the-wild, nie główne źródło (mniejsza kontrola
  języka); HiGAN/ScrabbleGAN/HWT tylko EN.
- **Leakage licencyjny** — patrz §9.

## 9. Licencje (skrót; pełne szczegóły w research/08)

- **Nasz kod**: MIT (repo).
- **Fonty** `assets/fonts/`: SIL OFL 1.1 — renderowanie nimi tekstu do obrazów jest
  dozwolone; nie wolno sprzedawać samych plików fontów. Subsetowane kopie CJK nadal
  OFL (subsetting dozwolony).
- **Tatoeba**: zdania CC-BY 2.0 FR (wymagana atrybucja przy redystrybucji; do treningu OK
  z cytatem); część CC0.
- **LaMa**: kod Apache-2.0, ale wagi `big-lama` research-only (Places365) — nie
  rozpowszechniać wag ani produktów komercyjnych z nich; do researchu OK.
- **SD-inpaint (runwayml)**: CreativeML OpenRAIL-M — nie-NC, ale z restrykcjami użycia.
- **MAT**: CC BY-NC 4.0 — **unikać** w czymkolwiek, co może wyjść poza research.
- **AnyText/AnyText2, TextDiffuser, GlyphControl, UDiffText, ScrabbleGAN, HWT, HiGAN**:
  Apache-2.0/MIT (kod); bazowe wagi SD = OpenRAIL-M/++. Korpusy treningowe
  MARIO-10M/AnyWord-3M mają niejasną licencję — używać modeli, nie korpusów.
- **sjvasquez/handwriting-synthesis (Graves RNN)**: brak licencji (all rights reserved)
  — tylko wewnętrzne eksperymenty, żadnej redystrybucji.
- **Obrazy źródłowe** (ICDAR RRC, SVT, COCO-Text images…): © właścicieli — train+publish
  wyników OK, redystrybucja obrazów surowych/zmodyfikowanych ❌. Publiczne zbiory
  syntetyczne (SynthTIGER/SynthDog/TRDG — MIT) generują własne obrazy bez tego problemu.

---

## 10. Wyniki prototypu (2026-11-28, CPU, bez GPU)

Run: `python -m lr_model.augment.pipeline --input experiments/augmentation-examples/input \
--target-langs pl,de,fr,ar,en --out experiments/augmentation-examples --limit 20 \
--detector mock --inpainter telea --seed 0` na 13 syntetycznych obrazach scen
(`cv2.putText`/PIL + fonty z `assets/fonts`, gradienty/szum/perspektywa/JPEG;
`data/processed/` było jeszcze puste od agenta równoległego).

- 45 rekordów metadata, 44 `ok`, 1 `no_quads` (ciemna tablica — mock bez PaddleOCR);
- **validate: pass_rate = 1.0** (44/44 ok): `size_preserved` 1.0, `coverage_ok` 1.0,
  `render_ok` 1.0; OCR round-trip pominięty (`paddleocr` niezainstalowany na CPU);
- rozkład: langs pl/de/fr/ar/en, tryb handwriting 27 vs print 17, skrypty latin 37 / arabic 7;
- fonty per skrypt: latin → Caveat/MarckScript/Kalam, arabic → Amiri/ArefRuqaa (shaping przez raqm).

Znane artefakty: Telea zostawia lekkie „duchy" liter w niepodmienianych quadach
(erase-all maskuje, ale Telea rozmazuje) — na GPU LaMa/SD-inpaint mają to rozwiązać;
małe quady dostają krótkie zdania (adaptive `max_chars`), więc tekst bywa drobny.

## 11. Następna iteracja (kolejność)

1. GPU box: `detector=paddleocr` + `inpainter=lama` (wagi big-lama lokalnie) na prawdziwych
   obrazach (MLT-19/ReCTS) — porównać z mock+telea (ablacja 1, 5).
2. OCR round-trip w `validate.py` na GPU — bramka jakości per język (CER).
3. Warp wzdłuż krzywej dla zakrzywionego tekstu (Total-Text) zamiast homografii z 4 rogów.
4. Pełne fonty CJK/Noto w `data/fonts/` + rozszerzenie `fonts.json` (wszystkie skrypty 30 języków).
5. Suplement danymi: SynthTIGER (MIT) dla scen + AnyText2 (GPU) jako in-the-wild bonus.
6. Ablacje z §7 + A/B na walidacji in-the-wild; zamrożenie zbioru treningowego (PLAN §6).
