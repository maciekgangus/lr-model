# Katalog datasetów — LR model

Status: **WYPEŁNIONE** (2026-11-27) — research przeprowadzony przez rój 8 agentów; pełne tabele w `docs/research/*.md`, tu skonsolidowany indeks.

## Statystyki

- **Unikalnych źródeł: 376** — handwriting: 145, scene-text in-the-wild: 73, syntetyczne: 36, inne (korpora/licencje/narzędzia): 122
- Research pliki: 8 plików w `docs/research/` (~1080 linii, ~600 wierszy tabel)

## Priorytety pobrania

### P0 — fundament, otwarte i permisywne (pobrać jako pierwsze)

| Zbiór | Co daje | Licencja | Jak pobrać |
|---|---|---|---|
| `ahmedheakl/docatlas_instruct` (HF) | 181k stron dokumentów, 80+ języków, tag języka per strona — bezpośrednio trenuje language-ID-z-obraz | CC BY-4.0 | `load_dataset("ahmedheakl/docatlas_instruct")` |
| `interfaze-ai/ocr-mlt-50m` (HF) | 50,2M par obraz-tekst, 50 języków, config per język | Apache-2.0 | `load_dataset("interfaze-ai/ocr-mlt-50m", "<lang>", streaming=True)` |
| `WueNLP/Synthdog-Multilingual-100` (HF) | ~1M syntetycznych obrazów scene-text, 100 języków, język znany z konstrukcji — paliwo augmentacji | Apache-2.0 | HF repo (jsonl + archiwa) |
| `nvidia/OCR-Synthetic-Multilingual-v1` (HF) | 10M+ próbek en/ja/ko/ru/zh z boxami detekcji | CC BY-4.0 | HF repo (h5) |
| ICDAR 2015 (ch=4) | 1,5k obrazów in-the-wild, otwarty zip | research | rrc.cvc.uab.es/downloads |
| ICDAR 2017 MLT (ch=8) | 10k obrazów, 9 języków, **tag języka per słowo** | research, rejestracja | rrc.cvc.uab.es/?ch=8&com=downloads |
| ICDAR 2019 MLT (ch=15) | 20k obrazów, 10 języków (ar bn zh en fr de hi it ja ko) + 400k syntetycznych | research, rejestracja | rrc.cvc.uab.es/?ch=15&com=downloads |
| COCO-Text v2 / TextOCR / Total-Text | duża skala in-the-wild en | CC BY-4.0 / BSD-3 | oficjalne strony / HF |
| HierText (ch=18), ReCTS (szyldy), LSVT/ArT (zh, skala) | słowa/linie/paragrafy, szyldy sklepowe, street-view | research | rrc.cvc.uab.es |
| Teklia/IAM-line, Teklia/RIMES-2011-line, RIMES Zenodo 2024 | en/fr linie odręczne, gotowe splity | permissive | HF / Zenodo 10812725 |
| CATMuS/medieval (HF) | 195k linii historycznych, wiele języków, CC BY-4.0 | CC BY-4.0 | HF |
| HWR200 + RUKOPYS (HF) | ru/uk: strony odręczne sfotografowane (prawie in-the-wild) | permissive | HF |
| KHATT HF mirrors (`johnlockejrr/KHATT_v1.0_dataset` MIT, `Teklia/KHATT_v1.0`, `a-alnaggar/khatt-paragraphs` apache-2.0) | ar linie/paragrafy | MIT/Apache | HF |
| KMNIST / Kuzushiji (CC BY-SA), Teklia/CASIA-HWDB2-line (MIT) | ja / zh znaki i linie | CC BY-SA / MIT | HF / rois-codh |
| Nexdata-kr 5711, HumynLabs Korean notes (HF) | ko notatki ze smartfonów | open | HF |
| IIIT-INDIC-HW-WORDS + IIIT-Indic-HW-UC | hi/bn/ta/te/... słowa, wariant camera-captured | research | iiit.ac.in / formularz |
| `iapp/thai_handwriting_dataset` (HF) | 13,6k linii th | open | HF |
| HHD + ivrit.ai + sivan22 HF (he) | he znaki i linie | CC BY / open | HF / Zenodo |
| Khayyam (fa), NUST-UHWR (ur), AHAWP/IFN-ENIT (ar) | mniejsze języki MENA | open/research | Dataverse/Zenodo/ifnenit |
| HANS, aarhus/DiEm (da), Rahvusarhiiv et_handwriting, PERO/HaCzech (cs) | nordyckie/bałtyckie/czeskie linie | open / NC-SA | HF / LINDAT |

### P1 — formularze/rejestracje (train OK, redestrybucja NO)

SCUT-HCCDoc (zh, camera-captured, train zaszyfrowany), CASIA-HWDB (formularz), ICDAR 2025 MLT-STDR (10 języków Indic, val otwarty), BEST2019 (th), 5CD-AI VietHTR (gated, CC BY-NC-ND), AI Hub (ko), Nexdata ja (płatny), DocILE, SROIE/CORD/FUNSD (formularze/rachunki).

### P2 — syntetyka i narzędzia augmentacji (z `docs/research/08`)

SynthTIGER, SynthDog, TRDG, UnrealText (MIT/Apache) do renderu; HiGAN/ScrabbleGAN/HWT/GANwriting do stylu odręcznego; LaMa/IOPaint do inpaintingu; AnyText2/TextDiffuser-2/GlyphControl/UDiffText jako suplement generatywny. Korpusy tekstowe per język + fonty: `docs/research/07-text-corpora-fonts.md` (Tatoeba per-lang, OPUS/OpenSubtitles, Leipzig, UDHR, FLORES-200, OSCAR; Google Fonts OFL + libraqm dla shape'owania arab/he/indic/thai).

## Pokrycie 30 języków (z macierzy)


| język | wszystkie | handwriting | scene-text | przykłady handwriting |
|---|---|---|---|---|
| **en** | 102 | 17 | 42 | IAM Handwriting Database, IAM-line (Teklia mirror on HF), IAM mirrors (Kaggle) |
| **pl** | 9 | 3 | 0 | PHCD — Polish Handwritten Characters Database, Polish forensic script samples, PiotrSty/eh |
| **de** | 25 | 4 | 5 | CVL-Database, ScaDS.AI German line/word dataset, fhswf/german_handwriting (HF) |
| **fr** | 28 | 4 | 6 | RIMES, Teklia/RIMES-2011-line, agomberto/FrenchCensus-handwritten-texts + thomas-C/popp |
| **es** | 19 | 0 | 4 | — BRAK — |
| **it** | 18 | 0 | 5 | — BRAK — |
| **pt** | 14 | 2 | 2 | BRESSAY, LHTR.br |
| **nl** | 13 | 0 | 1 | — BRAK — |
| **cs** | 7 | 1 | 0 | PERO handwritten dataset (Brno / BUT FIT) |
| **sk** | 4 | 0 | 0 | — BRAK — |
| **hu** | 6 | 2 | 0 | bartosgaye/thedataset, T-H-E Dataset (Turkish-Hungarian-English handwritten chars) |
| **ro** | 4 | 0 | 0 | — BRAK — |
| **tr** | 12 | 3 | 2 | bartosgaye/thedataset, T-H-E Dataset (Turkish-Hungarian-English handwritten chars), Turkis |
| **sv** | 7 | 1 | 0 | caveman273/Finnish-OCR-evaluation + caveman273/aida-handwritten |
| **da** | 9 | 3 | 0 | HANS — Handwriting Archive: Nordic Samples, RA-Data-Science/DiEm_HTR, aarhus-city-archives |
| **fi** | 5 | 1 | 0 | caveman273/Finnish-OCR-evaluation + caveman273/aida-handwritten |
| **et** | 6 | 1 | 0 | Rahvusarhiiv/et_handwriting_recognition (+ _complete, _segmentation) |
| **lt** | 4 | 0 | 0 | — BRAK — |
| **ru** | 32 | 11 | 4 | HWR200, School Notebooks RU, Cyrillic Handwriting Dataset (SHIFT Lab CFT / Werner) |
| **uk** | 9 | 3 | 0 | RUKOPYS, Ukrainian Handwritten Text (UkrTextRec), UkrainianCatholicUniversity/rukopys |
| **bg** | 6 | 0 | 0 | — BRAK — |
| **el** | 15 | 1 | 0 | fffoivos/greek-ocr-eleni-lines + fffoivos/greek-ocr-lines |
| **zh** | 51 | 9 | 21 | CASIA-HWDB1.0–1.2 (offline isolated chars) ✅, CASIA-HWDB2 / OLHWDB (pages + lines), Teklia |
| **ja** | 30 | 9 | 9 | KMNIST: Kuzushiji-MNIST / Kuzushiji-49 / Kuzushiji-Kanji ✅, Kuzushiji Dataset (pełny, NIJL |
| **ko** | 26 | 5 | 13 | Nexdata-kr/5711-Images-Korean-Handwriting-OCR-Dataset (HF) ✅, RanPil (2025), HumynLabs/Kor |
| **hi** | 33 | 9 | 14 | ICDAR 2024-HWD / HW-MLVQA, IIIT-INDIC-HW-WORDS — Hindi ✅, IIIT-Indic-HW-UC — Unconstrained |
| **th** | 16 | 6 | 4 | iapp/thai_handwriting_dataset (HF) ✅, Burapha-TH ✅, BEST2019 (NECTEC Thai handwritten docu |
| **vi** | 17 | 6 | 5 | UIT-HWDB (offline z VNOnDB), 5CD-AI/VietHTR-Line (HF) ✅, 5CD-AI/Viet-Handwriting-OCR + v2, |
| **ar** | 48 | 20 | 13 | KHATT (KFUPM Handwritten Arabic TexT), KHATT mirror — HF `johnlockejrr/KHATT_v1.0_dataset` |
| **he** | 12 | 7 | 1 | HHD_v0 / HHD_v1 (Handwritten Hebrew Dataset, TC-11 UAB), HHD mirrors — HF `sivan22/hebrew- |

## Luki (z raportów agentów)

- **Pismo odręczne (line-level) praktycznie nie istnieje publicznie dla:** pl, sk, lt, lv, ro, hr, sl, sr, sq, bg, ga, eu — plan B: syntetyka (SynthTIGER + fonty per język), kopanie CATMuS/HTR-United, repozytoria narodowe (CLARIN), char-level sets (PHCD pl, Cyrillic-MNIST).
- **el** — tylko zbiory historyczne + małe char-level; **he** — mało (HHD + ivrit.ai); **ko** — głównie ink-strokes, nie obrazki linii; **vi** — gated (5CD-AI, CC BY-NC-ND).
- **Scene text in-the-wild dla większości języków europejskich** (poza en/fr/de/it + MLT) praktycznie nie istnieje — tu ratuje nas MLT-2017/2019 (Latin anchor) + COCO-Text + **augmentacja inpaintingowa** (nasz główny plan na te języki).
- **ar/zh** — duże zbiory są NC + formularz; mamy jednak otwarte mirrory HF (KHATT, CASIA-HWDB2-line) i syntetykę.

## Flagi licencyjne (51) — reguła

> Trening + publikacja wyników = OK dla każdej licencji research. **Redestrybucja surowych danych lub pochodnych (augmentowanych) tylko dla CC BY / BY-SA / BSD / MIT / Apache / OpenRAIL.** NC/ND/formularz = użytek wewnętrzny.

| dataset | licencja | dostęp | źródło |
|---|---|---|---|

| IAM Handwriting Database | non-commercial research, registration | form | 01-eu-latin-handwriting.md |
| IAM On-Line DB (IAM-OnDB) | registration | form | 01-eu-latin-handwriting.md |
| Bentham Collection R0/R1 (tranScriptorium, ICDAR 2014/2015 H | research | form (TC-11) / open mirror | 01-eu-latin-handwriting.md |
| ICDAR 2024-HWD / HW-MLVQA | research | form | 01-eu-latin-handwriting.md |
| RIMES | original: A2iA NDA (rimesnda@a2ia.com) | form (original) / open (Zeno | 01-eu-latin-handwriting.md |
| ICFHR 2018 ScriptNet / READ dataset | research | form | 01-eu-latin-handwriting.md |
| HaCzech — Dataset of Handwritten Czech | CC BY-NC-SA 4.0 (verified) | open | 01-eu-latin-handwriting.md |
| cLaMM (ICFHR 2016 / ICDAR 2017) | non-commercial research | noncommercial-form | 01-eu-latin-handwriting.md |
| HKR (Handwritten Kazakh & Russian) | CC BY-NC-ND 4.0 | formularz (e-mail + Applicat | 02-eu-other-scripts.md |
| KOHTD (Kazakh Offline Handwritten Text) | CC BY-NC-ND 4.0 | formularz | 02-eu-other-scripts.md |
| CASIA-HWDB1.0–1.2 (offline isolated chars) ✅ | research, umowa CASIA/NLPR | form | 03-asia-handwriting.md |
| CASIA-HWDB2 / OLHWDB (pages + lines) | research, umowa | form | 03-asia-handwriting.md |
| SCUT-HCCDoc ✅ | non-commercial research only, podpisana umowa | form (Baidu/OneDrive, train  | 03-asia-handwriting.md |
| SCUT-EPT ✅ | non-commercial, umowa | form | 03-asia-handwriting.md |
| ICDAR2019 HDRC — Large Structured Chinese Family Records | research | form | 03-asia-handwriting.md |
| ETL Character Database (AIST: ETL-1…ETL-9) ✅ | research license AIST (umowa) | form | 03-asia-handwriting.md |
| Nexdata Japanese Handwriting OCR (4 538 / 5 147 images) | komercyjna (Nexdata) | paywalled | 03-asia-handwriting.md |
| IngCrowd/japanese-handwriting-office-memo (HF) ✅ | CC BY-NC 4.0 | open | 03-asia-handwriting.md |
| AI Hub Korean handwritten data (Korea) | research, rejestracja | form | 03-asia-handwriting.md |
| IIIT-Indic-HW-UC — Unconstrained Camera-Captured Indic Offli | research | form | 03-asia-handwriting.md |
| ICFHR2022 / ICDAR2023 / ICDAR2024 Indic HTR competition data | research | form | 03-asia-handwriting.md |
| ashrafulsohan/bengali-handwritten-text (HF) | CC BY-NC 4.0 | open | 03-asia-handwriting.md |
| BEST2019 (NECTEC Thai handwritten documents) | research NECTEC | form (rejestracja) | 03-asia-handwriting.md |
| fwgpiyawudk/thai_handwriting_trio (HF) | gated (manual) | form | 03-asia-handwriting.md |
| HANDS-VNOnDB (TC-11) ✅ | research only | form | 03-asia-handwriting.md |
| 5CD-AI/VietHTR-Line (HF) ✅ | CC BY-NC-ND 4.0 | form (gated manual) | 03-asia-handwriting.md |
| KHATT (KFUPM Handwritten Arabic TexT) | research-only, free for academic use | form/registration on officia | 04-mideast-handwriting.md |
| IFN/ENIT (Database of handwritten Arabic words) | free for non-commercial research | form (download area of ifnen | 04-mideast-handwriting.md |
| MTWI 2018 (Multi-Type Web Images) | competition (Tianchi) | form/reg | 05-scene-text-wild.md |
| FUNSD | FUNSD license: non-commercial research/education | open | 05-scene-text-wild.md |
| DocILE (ICDAR 2023) | research (paper); access by token | form (registration) | 05-scene-text-wild.md |
| SKU-110K (Trax, CVPRW 2019) | CC BY-NC 4.0? (unverified — check Ultralytics page) | open | 05-scene-text-wild.md |
| Global License Plate Dataset (GLPD, 2024) | CC BY-NC-ND 4.0 | unclear (contact/authors) | 05-scene-text-wild.md |
| Cognitive-Lab/NayanaOCR_Corpus_2025 | cc-by-nc-4.0 | open | 06-huggingface.md |
| aamijar/muharaf-public | cc-by-nc-sa-4.0 | open | 06-huggingface.md |
| freococo/ocr_arabic_books | cc-by-nc-nd-4.0 | open | 06-huggingface.md |
| 5CD-AI/Viet-Handwriting-OCR-v2 + 5CD-AI/VietHTR-Line | cc-by-nc-nd-4.0 | **gated-manual** | 06-huggingface.md |
| HumynLabs/English-Handwritten-Math-Notes-Dataset + WindyVers | cc-by-4.0 / apache-2.0 / cc-by-nc-4.0(gated) / cc-by-nc-4.0  | open / gated for XinyueZhou | 06-huggingface.md |
| ZihCiLin/traditional-chinese-ocr-synthetic | cc-by-nc-4.0 | open | 06-huggingface.md |
| Voxel51/high-quality-invoice-images-for-ocr + UniqueData/ocr | odbl / cc-by-nc-nd-4.0 | open | 06-huggingface.md |
| allenai/nllb | not stated (CC-BY-NC-ish; card) | open | 06-huggingface.md |
| IAM Handwriting DB (+IAM-OnDB) | custom: "publicly accessible and freely available for **non- | open (direct download, citat | 08-licenses-access-synthetic.md |
| George Washington DB | same fki statement: non-commercial research (⚠️NC) | open | 08-licenses-access-synthetic.md |
| Bentham (Transcribe Bentham / Transkribus) | transcripts released under **CC BY-NC-ND 4.0** (⚠️NC ⚠️ND —  | open via Transkribus public  | 08-licenses-access-synthetic.md |
| CVL Database | **CC BY-NC 3.0** (⚠️NC) — stated on TU Wien page; Zenodo mir | open | 08-licenses-access-synthetic.md |
| NIST SD19 | US Gov work: not copyrighted in the US (NIST SRD copyright s | fee (order via NIST SRD) | 08-licenses-access-synthetic.md |
| CASIA-HWDB / OLHWDB (+WPTT) | custom **academic-research-only** application form (⚠️NC) | form (signed application to  | 08-licenses-access-synthetic.md |
| SCUT-HCCDoc | "**non-commercial research purpose only**" (⚠️NC); training  | form (signed+stamped applica | 08-licenses-access-synthetic.md |
| KHATT | free for **academic and research purposes** (custom agreemen | form (registration on databa | 08-licenses-access-synthetic.md |
| AHDB (KFUPM Arabic Handwriting DB) | research-use (custom, KFUPM) (⚠️NC, partially unverified) | form (contact KFUPM) | 08-licenses-access-synthetic.md |
| IFN/ENIT | "free for **non-commercial** use"; ORDER/REGISTRATION form " | form (registration at ifneni | 08-licenses-access-synthetic.md |

## Appendix — wszystkie wpisy (kompaktowo)

Pełne tabele (z URL-ami, rozmiarami, formatami, notatkami): `docs/research/01..08-*.md`.

| nazwa | języki | typ | licencja | dostęp | plik |
|---|---|---|---|---|---|

| IAM Handwriting Database | en | handwriting-offline | non-commercial research, registration | form | 01-eu-latin-handwriting.md |
| IAM-line (Teklia mirror on HF) | en | handwriting-offline | (IAM terms; HF repo) | open | 01-eu-latin-handwriting.md |
| IAM mirrors (Kaggle) | en | handwriting-offline | IAM terms | open | 01-eu-latin-handwriting.md |
| IAM On-Line DB (IAM-OnDB) | en | online | registration | form | 01-eu-latin-handwriting.md |
| George Washington (GW) | en | historical, word-level | research | open | 01-eu-latin-handwriting.md |
| Bentham Collection R0/R1 (tranScriptorium, ICDAR 2014/2015 HTR comp.) | en | historical, line-level | research | form (TC-11) / open mi | 01-eu-latin-handwriting.md |
| NIST Special Database 19 (SD19) | en | handwriting-offline, char+form | US Gov public domain | open | 01-eu-latin-handwriting.md |
| UNIPEN / OnHW online datasets | - | online | © 2003 International Unipen Foundation | open | 01-eu-latin-handwriting.md |
| CVL-Database | de,en | handwriting-offline, page+word | public | open | 01-eu-latin-handwriting.md |
| IIIT-HW-English-Word | en | handwriting-camera (word-level) | research | open | 01-eu-latin-handwriting.md |
| ICDAR 2024-HWD / HW-MLVQA | en,hi | handwriting-offline (multilingual pa | research | form | 01-eu-latin-handwriting.md |
| RIMES | fr | handwriting-offline, page+line | original: A2iA NDA (rimesnda@a2ia.com) | form (original) / open | 01-eu-latin-handwriting.md |
| FrenchCensus handwritten | fr | historical, line/word in tables | (DAS 2022 paper, HF) | open | 01-eu-latin-handwriting.md |
| handwriting-archives-fr-XVIII | fr | historical | HF | open | 01-eu-latin-handwriting.md |
| ScaDS.AI German line/word dataset | de | handwriting-offline, page+line+word | open (Zenodo) | open | 01-eu-latin-handwriting.md |
| fhswf/german_handwriting (HF) | de | handwriting-offline | HF license tag | open | 01-eu-latin-handwriting.md |
| dh-unibe image-text German 20th c. lines | de | historical, page/line | HF | open | 01-eu-latin-handwriting.md |
| German Kurrent 19th c. train/test | de | historical, line-level | open (Zenodo) | open | 01-eu-latin-handwriting.md |
| Kurrent Hanse XVI test lines | de | historical, line | HF | open | 01-eu-latin-handwriting.md |
| ICFHR 2018 ScriptNet / READ dataset | de | historical, line | research | form | 01-eu-latin-handwriting.md |
| PP-OCRv6 multilingual model Zenodo (lists many GT corpora) | de,fr,nl | historical | open | open | 01-eu-latin-handwriting.md |
| PHCD — Polish Handwritten Characters Database | pl | handwriting-offline, character | research | open | 01-eu-latin-handwriting.md |
| Polish forensic script samples | pl | handwriting-offline, page | open (Zenodo) | open | 01-eu-latin-handwriting.md |
| IPI PAN LRT — 19th c. Polish transcribed corpus | pl | historical | research | open | 01-eu-latin-handwriting.md |
| HaCzech — Dataset of Handwritten Czech | cs | historical, line-level | CC BY-NC-SA 4.0 (verified) | open | 01-eu-latin-handwriting.md |
| PERO handwritten dataset (Brno / BUT FIT) | cs | handwriting-offline, page/line | unrestricted ("used for any purpose", verified text) | open (donation-driven) | 01-eu-latin-handwriting.md |
| Slovak Supermodel training data (SKRIPTOR, Matej Bel Univ.) | sk | historical | via Transkribus | unclear | 01-eu-latin-handwriting.md |
| ESPOSALLES | es | historical, word+line | research | open | 01-eu-latin-handwriting.md |
| HTRomance — Medieval Spain (middle-ages-in-spain) | es | historical, line | open (CC, HTR-United) | open | 01-eu-latin-handwriting.md |
| HTRomance — modern Romance languages | es,fr,it,pt | historical/modern, line | open | open | 01-eu-latin-handwriting.md |
| Almazán / Rodrigo corpora | es | historical, word-level | research | open | 01-eu-latin-handwriting.md |
| LAM — Leopardi/Muratori dataset | it | historical, line-level | HF/arxiv 2208.07682 | open | 01-eu-latin-handwriting.md |
| HTRogène Italian | it | historical | open | open | 01-eu-latin-handwriting.md |
| BRESSAY | pt | handwriting-offline (essays, scanned | research | open | 01-eu-latin-handwriting.md |
| LHTR.br | pt | handwriting-offline, line | research | open | 01-eu-latin-handwriting.md |
| iForal / Portuguese Handwriting 16th–19th c. / TraPrInq | pt | historical, page/line | open (Zenodo) | open | 01-eu-latin-handwriting.md |
| HTRomance modern (ro) — Romanian curation | ro | historical | research | unclear | 01-eu-latin-handwriting.md |
| ScribbleLens corpus | nl | historical, line | open (OpenSLR) | open | 01-eu-latin-handwriting.md |
| VOC & notarial deeds GT (Dutch National Archives) | nl | historical, line | open (Zenodo) | open | 01-eu-latin-handwriting.md |
| ARletta (historic Dutch models + data) | nl | historical | open | open | 01-eu-latin-handwriting.md |
| Dutch War Letters 1935–1950 | nl | historical, page | open | open | 01-eu-latin-handwriting.md |
| HTR-United catalog (Dutch & other medieval GT) | nl | historical | open | open | 01-eu-latin-handwriting.md |
| NorHand v3 | - | historical, line/page | open (Zenodo, "Dataset Open") | open | 01-eu-latin-handwriting.md |
| CArDIS | sv | historical, char+word | open | open | 01-eu-latin-handwriting.md |
| Riksarkivet historical Swedish (models+data) | sv | historical | open | open | 01-eu-latin-handwriting.md |
| Historical Danish handwriting (Aarhus City Archives) | da | historical, page-level | CC BY 4.0 (verified README tags) | open | 01-eu-latin-handwriting.md |
| DiEm HTR | da | historical, line | HF | open | 01-eu-latin-handwriting.md |
| HANS — Handwriting Archive: Nordic Samples | da | handwriting-offline | HF | open | 01-eu-latin-handwriting.md |
| danish-htr-synthetic | da | synthetic | HF | open | 01-eu-latin-handwriting.md |
| AIDA OCR training data (Kansallisarkisto) | en,fi,fr,sv | historical, line | HF | open | 01-eu-latin-handwriting.md |
| et_handwriting_recognition (Rahvusarhiiv) | et | historical, line | HF | open | 01-eu-latin-handwriting.md |
| ArchXAI (et/lv/ru HTR models) | et,ru | historical | open | open | 01-eu-latin-handwriting.md |
| Lithuanian folklore manuscript archive | lt | historical | open? | unclear | 01-eu-latin-handwriting.md |
| CATMuS/medieval (HF) | de,es,fr,it | historical, line | CC BY 4.0 (verified) | open | 01-eu-latin-handwriting.md |
| cLaMM (ICFHR 2016 / ICDAR 2017) | - | historical, page | non-commercial research | noncommercial-form | 01-eu-latin-handwriting.md |
| HTR-United catalog + repos | es,fr,it | historical | mostly CC | open | 01-eu-latin-handwriting.md |
| Sigurdur/icelandic-handwritten-text (HF) | - | handwriting-offline | HF | open | 01-eu-latin-handwriting.md |
| OICEN-HTR (Old Icelandic/Norse) | - | historical | open (Zenodo) | open | 01-eu-latin-handwriting.md |
| Irish Script on Screen (ISOS) | - | historical | open access images | open | 01-eu-latin-handwriting.md |
| IMP historical Slovene corpus (CLARIN SI) | - | historical | CC | open | 01-eu-latin-handwriting.md |
| Albanian HTR (WSEAS 2024) + alarxx/HTR-2024 | - | synthetic | paper | unclear | 01-eu-latin-handwriting.md |
| HPGtR / Greek manuscript HTR | el | historical | open | open | 01-eu-latin-handwriting.md |
| Basque historic texts corpus | - | historical | open (Zenodo) | open | 01-eu-latin-handwriting.md |
| bartosgaye/thedataset | en,hu,tr | handwriting-offline, character | MIT (github) | open | 01-eu-latin-handwriting.md |
| Turkish & English handwritten characters (Kaggle) | en,tr | character | kaggle terms | open | 01-eu-latin-handwriting.md |
| Synthetic Hungarian HTR | hu | synthetic, line | open (Zenodo) | open | 01-eu-latin-handwriting.md |
| GCDA-UDL synthetic HTR generator | - | synthetic | MIT (github) | open | 01-eu-latin-handwriting.md |
| Samarth0710/synthdoc-handwriting-multilingual (HF) | - | synthetic | HF | open | 01-eu-latin-handwriting.md |
| to-be/OpenHand-Synth (HF) | - | synthetic | HF | open | 01-eu-latin-handwriting.md |
| GitHub loaders/mirrors for HTR data | - | — | — | open | 01-eu-latin-handwriting.md |
| HTR survey dataset tables | - | — | — | open | 01-eu-latin-handwriting.md |
| RUKOPYS | uk | handwriting-offline (page-level) | CC BY-4.0 | open | 02-eu-other-scripts.md |
| Ukrainian Handwritten Text (UkrTextRec) | uk | handwriting-offline (line-level) | CC BY-SA 4.0 | open | 02-eu-other-scripts.md |
| Rukopys (symbols) | uk | char-level | niejasne (Kaggle) | open | 02-eu-other-scripts.md |
| HWR200 | ru | handwriting-offline (page-level, pho | nie podana na karcie HF (paper: "open access") | open | 02-eu-other-scripts.md |
| School Notebooks RU | ru | handwriting-offline (page-level) | open (repo: "open datasets"; licencja wg pliku LICENSE w | open | 02-eu-other-scripts.md |
| Cyrillic Handwriting Dataset (SHIFT Lab CFT / Werner) | ru | handwriting-offline (word/phrase cro | CC0 Public Domain | open | 02-eu-other-scripts.md |
| Limerencii/russian-handwriting-ocr | ru | handwriting-offline (page-level essa | nie podana na karcie | open | 02-eu-other-scripts.md |
| sherstpasha/handwritten_essay | ru | handwriting-offline | niejasne | open | 02-eu-other-scripts.md |
| Handwritten school essays (Mendeley) | ru | handwriting-offline (page-level) | CC (typowo Mendeley; unverified) | open | 02-eu-other-scripts.md |
| HKR (Handwritten Kazakh & Russian) | ru | handwriting-offline (forms → words/l | CC BY-NC-ND 4.0 | formularz (e-mail + Ap | 02-eu-other-scripts.md |
| KOHTD (Kazakh Offline Handwritten Text) | - | handwriting-offline | CC BY-NC-ND 4.0 | formularz | 02-eu-other-scripts.md |
| CoMNIST | ru | char-level | CC BY-SA 4.0 | open | 02-eu-other-scripts.md |
| Cyrillic-MNIST | bg,ru,uk | char-level | niejasne (LREC 2022) | open (link w repo/pape | 02-eu-other-scripts.md |
| Russian handwritten letters | ru | char-level | niejasne (Kaggle) | open | 02-eu-other-scripts.md |
| HMCC — Handwritten Mongolian Cyrillic Characters | - | char-level | niejasne (Kaggle) | open | 02-eu-other-scripts.md |
| RusTitW | ru | scene-text-wild | nie podana (unverified) | open | 02-eu-other-scripts.md |
| synthetic_cyrillic / synthetic_cyrillic_large | ru | synthetic | nie podana na karcie | open | 02-eu-other-scripts.md |
| CyrillicHandwritingPOC (Bézier synthetic) | ru | synthetic (generator + korpus teksto | niejasne | open | 02-eu-other-scripts.md |
| cyrillic-trocr/trocr-handwritten-cyrillic | ru | handwriting-offline (line crops) | niejasne | open | 02-eu-other-scripts.md |
| Diffusion-based Ukrainian HTG | uk | synthetic (diffusion HTG) | niejasne | open | 02-eu-other-scripts.md |
| HPGTR (+ HPGTR-Char) | el | historical, page + char-level | niejasne (LREC 2022) | open | 02-eu-other-scripts.md |
| EPARCHOS | el | historical, page-level | CC BY (Zenodo "Dataset Open", CC Attribution) | open | 02-eu-other-scripts.md |
| GRPOLY-DB-Handwritten | el | historical, page+word | research use (ICDAR 2015) | open | 02-eu-other-scripts.md |
| ICDAR 2023 Greek Letters on Papyri | el | historical, char/line detection | CC BY 4.0 (Zenodo) | open | 02-eu-other-scripts.md |
| GreekHTR (Patristic Text Archive) | - | historical, line-level | niejasne | open | 02-eu-other-scripts.md |
| nomikos-project/greek-manuscript-htr | el | historical | niejasne | open | 02-eu-other-scripts.md |
| GCDB — Greek handwritten characters | el | char-level | niejasne (Kaggle) | open | 02-eu-other-scripts.md |
| Classification of Handwritten Greek Letters | el | char-level | niejasne (Kaggle) | open | 02-eu-other-scripts.md |
| CIL Database (Demokritos) | el | char-level | research (paper) | niejasne (brak publicz | 02-eu-other-scripts.md |
| Georgian Handwritten Letters (HRS Training Data) | - | char-level | Apache-2.0 | open | 02-eu-other-scripts.md |
| awesome-georgian-datasets (meta-lista) | - | katalog | MIT (repo) | open | 02-eu-other-scripts.md |
| Mashtots Dataset v2 | - | char-level | niejasne (Kaggle competition) | open | 02-eu-other-scripts.md |
| Armenian Handwritten Text Recognition (Open Data Armenia) | - | handwriting-offline (word-level) | Open Data Commons Attribution License | open | 02-eu-other-scripts.md |
| tetrak/armenian-ocr-crops | en,ru | handwriting-offline (word crops) | CC BY-SA 4.0 | open | 02-eu-other-scripts.md |
| OCArm | - | char/word-level (w budowie) | niejasne | open (unverified) | 02-eu-other-scripts.md |
| nomikos-project/armenian-manuscript-htr | - | historical | niejasne | open | 02-eu-other-scripts.md |
| CASIA-HWDB1.0–1.2 (offline isolated chars) ✅ | zh | handwriting-offline (char-level) | research, umowa CASIA/NLPR | form | 03-asia-handwriting.md |
| CASIA-HWDB2 / OLHWDB (pages + lines) | zh | handwriting-offline (page/line) | research, umowa | form | 03-asia-handwriting.md |
| Teklia/CASIA-HWDB2-line (HF) ✅ | zh | handwriting-offline (line) | **MIT** | open | 03-asia-handwriting.md |
| SCUT-HCCDoc ✅ | zh | handwriting-offline, **camera-captur | non-commercial research only, podpisana umowa | form (Baidu/OneDrive,  | 03-asia-handwriting.md |
| SCUT-EPT ✅ | zh | handwriting-offline (educational exa | non-commercial, umowa | form | 03-asia-handwriting.md |
| RCTW-17 (ICDAR2017 Reading Chinese Text in the Wild) ✅ | en,zh | scene-text-wild | research (ICDAR) | open (bezpośrednie lin | 03-asia-handwriting.md |
| ICDAR2019 HDRC — Large Structured Chinese Family Records | zh | handwriting-offline (page, historycz | research | form | 03-asia-handwriting.md |
| Kaggle: Handwritten Chinese Character (Hanzi) Datasets | zh | handwriting-offline (char) | różne | open | 03-asia-handwriting.md |
| FudanVI benchmarking-chinese-text-recognition (lista zbiorów) | zh | — | — | open | 03-asia-handwriting.md |
| KMNIST: Kuzushiji-MNIST / Kuzushiji-49 / Kuzushiji-Kanji ✅ | ja | handwriting-offline (char-level, his | **CC BY-SA 4.0** | open | 03-asia-handwriting.md |
| Kuzushiji Dataset (pełny, NIJL/CODH) | ja | handwriting-offline (books, page/cha | CC BY-SA 4.0 | open | 03-asia-handwriting.md |
| ETL Character Database (AIST: ETL-1…ETL-9) ✅ | ja | handwriting-offline (char-level, wsp | research license AIST (umowa) | form | 03-asia-handwriting.md |
| Nexdata Japanese Handwriting OCR (4 538 / 5 147 images) | ja | handwriting-offline (line, współczes | komercyjna (Nexdata) | paywalled | 03-asia-handwriting.md |
| IngCrowd/japanese-handwriting-office-memo (HF) ✅ | ja | handwriting-offline (memo/notatki bi | CC BY-NC 4.0 | open | 03-asia-handwriting.md |
| llm-jp/jawildtext (HF) | ja | scene-text-wild | open | open | 03-asia-handwriting.md |
| Kaggle: Handwritten Japanese Hiragana Characters | ja | handwriting-offline (char) | open | open | 03-asia-handwriting.md |
| Nexdata-kr/5711-Images-Korean-Handwriting-OCR-Dataset (HF) ✅ | ko | handwriting-offline, **zdjęcia smart | komercyjne źródło, na HF bez tagu licencji (niejasne) | open | 03-asia-handwriting.md |
| RanPil (2025) | ko | handwriting-offline (line/paragraph) | research | niejasne (prawdopodobn | 03-asia-handwriting.md |
| HumynLabs/Korean_Handwritten_Notes_Dataset (HF) ✅ | ko | handwriting-offline (notatki) | niejasne | open | 03-asia-handwriting.md |
| KAIST Scene Text Database ✅ | en,ko | scene-text-wild | research | open | 03-asia-handwriting.md |
| jbaudanza/korean-handwriting-strokes (HF) ✅ | ko | online (trajektorie pióra, Neo Smart | CC BY-SA 4.0 | open | 03-asia-handwriting.md |
| AI Hub Korean handwritten data (Korea) | ko | handwriting-offline | research, rejestracja | form | 03-asia-handwriting.md |
| Nexdata-kr/104320-Images-Korean-and-Hindi-OCR-Data-in-Natural-Scenes ( | hi,ko | scene-text-wild | komercyjne | open (HF) | 03-asia-handwriting.md |
| IIIT-INDIC-HW-WORDS — Hindi ✅ | hi | handwriting-offline (word) | research | **open** (bezpośrednie | 03-asia-handwriting.md |
| IIIT-INDIC-HW-WORDS (inne języki Indic + mirror Kaggle) | - | handwriting-offline (word) | research | open | 03-asia-handwriting.md |
| IIIT-Indic-HW-UC — Unconstrained Camera-Captured Indic Offline Handwri | hi | handwriting-offline, **zdjęcia kamer | research | form | 03-asia-handwriting.md |
| ICFHR2022 / ICDAR2023 / ICDAR2024 Indic HTR competition datasets | hi | handwriting-offline (word/line) | research | form | 03-asia-handwriting.md |
| DohaScript ✅ (abstrakt) | hi | handwriting-offline (ciągły tekst, 5 | niejasne (paper 2026) | niejasne | 03-asia-handwriting.md |
| CMATERdb (Devanagari chars/digits) | hi | handwriting-offline (char) | open | open | 03-asia-handwriting.md |
| Calam-Devanagari | hi | handwriting-offline (char + modyfika | open | open | 03-asia-handwriting.md |
| Kaggle: Tamil Handwritten Dataset | - | handwriting-offline | open | open | 03-asia-handwriting.md |
| BanglaWriting ✅ | - | handwriting-offline (znaki/słowa/lin | research (Mendeley, DOI 10.17632/r43wkvdk4w.1) | open | 03-asia-handwriting.md |
| Ekush (Kaggle) | - | handwriting-offline (znaki+cyfry) | open | open | 03-asia-handwriting.md |
| ashrafulsohan/bengali-handwritten-text (HF) | - | handwriting-offline | CC BY-NC 4.0 | open | 03-asia-handwriting.md |
| BPS2025 | - | handwriting-offline (pismo dzieci, p | research | open (PMC) | 03-asia-handwriting.md |
| iapp/thai_handwriting_dataset (HF) ✅ | th | handwriting-offline (linie z dokumen | niejasne (pochodzenie BEST2019/NECTEC) | open | 03-asia-handwriting.md |
| Burapha-TH ✅ | th | handwriting-offline (znaki, cyfry, s | open (paper open access) | open; HF lustra: `SEAC | 03-asia-handwriting.md |
| BEST2019 (NECTEC Thai handwritten documents) | th | handwriting-offline (strony dokument | research NECTEC | form (rejestracja) | 03-asia-handwriting.md |
| SEACrowd/kvis_th_ocr (KVISThai OCR) ✅ | th | scene-text | CC BY 4.0 | open | 03-asia-handwriting.md |
| Thai handwritten character corpus (Sae-Tang & Methasate 2004) | th | handwriting-offline (char) | niejasne | niejasne (unverified) | 03-asia-handwriting.md |
| fwgpiyawudk/thai_handwriting_trio (HF) | th | handwriting-offline | gated (manual) | form | 03-asia-handwriting.md |
| HANDS-VNOnDB (TC-11) ✅ | vi | **online** (trajektorie pióra, table | research only | form | 03-asia-handwriting.md |
| UIT-HWDB (offline z VNOnDB) | vi | handwriting-offline (word+line) | research | niejasne (kontakt z au | 03-asia-handwriting.md |
| 5CD-AI/VietHTR-Line (HF) ✅ | vi | handwriting-offline (linie, real-wor | CC BY-NC-ND 4.0 | form (gated manual) | 03-asia-handwriting.md |
| 5CD-AI/Viet-Handwriting-OCR + v2, Viet-Wiki-Handwriting | vi | handwriting-offline | niejasne | open/gated | 03-asia-handwriting.md |
| HenryBui/vietnamese_handwriting_line_ocr (HF) ✅ | vi | handwriting-offline (linie) | niejasne | open | 03-asia-handwriting.md |
| manhha2502/Vietnamese_Handwriting_OCR; tazuneru/UIT-HWDB-Vietnamese-OC | vi | handwriting-offline | niejasne | open | 03-asia-handwriting.md |
| SoyVitou/khmer-handwritten-dataset-4.2k (HF) ✅ | - | handwriting-offline (linie/słowa) | niejasne | open | 03-asia-handwriting.md |
| EKYCSolutions/khmer-ocr-benchmark-dataset | - | handwriting-offline benchmark | niejasne | open | 03-asia-handwriting.md |
| mengheang/khmer-handwritten-ocr (HF) | - | handwriting-offline | niejasne | open | 03-asia-handwriting.md |
| KhmerST / WildKhmerST | - | scene-text-wild | open | open | 03-asia-handwriting.md |
| DatarrX/Burmese-Handwritten-Sentence-Dataset (HF) | - | handwriting-offline (zdania) | CC BY 4.0 | open | 03-asia-handwriting.md |
| AndrewMaung/Burmese-Handwritten-Sentence-Dataset | - | handwriting-offline (zdania) | open | open | 03-asia-handwriting.md |
| BHDD — Burmese Handwritten Digits | - | handwriting-offline (cyfry) | open | open | 03-asia-handwriting.md |
| aungthuhein-dev/burmese-character-dataset (HF) ✅ | - | handwriting-offline (char, 54 klasy: | CC BY-SA 4.0 | open | 03-asia-handwriting.md |
| myOCR corpus (ye-kyaw-thu) | - | OCR korpus (druk+odręczne) | open | open | 03-asia-handwriting.md |
| Mongolian online handwritten dataset (Sci Rep 2022) + MOLHW ✅ | - | online (słowa) + offline render | open | open | 03-asia-handwriting.md |
| Handwritten Mongolian Cyrillic Characters Database (Kaggle) | - | handwriting-offline (char) | open | open | 03-asia-handwriting.md |
| Mongolian Cyrillic handwritten text recognition dataset & benchmark (2 | - | handwriting-offline (word/line) | niejasne | niejasne | 03-asia-handwriting.md |
| SynthTIGER | ar,ja,ko,zh | synthetic | open (Apache) | open | 03-asia-handwriting.md |
| luuhai/handwriting-generator (CycleGAN zh+ja) | ja,zh | synthetic (stylizacja) | open | open | 03-asia-handwriting.md |
| zju-zi2zi / ZC119 Handwritten-CycleGAN | zh | synthetic | open | open | 03-asia-handwriting.md |
| koninik/awesome-handwritten-text-generation | - | lista | — | open | 03-asia-handwriting.md |
| KHATT (KFUPM Handwritten Arabic TexT) | ar | handwriting-offline (page+line) | research-only, free for academic use | form/registration on o | 04-mideast-handwriting.md |
| KHATT mirror — HF `johnlockejrr/KHATT_v1.0_dataset` | ar | handwriting-offline | MIT (per HF tags) | open | 04-mideast-handwriting.md |
| KHATT mirrors — HF `benhachem/KHATT`, `Teklia/KHATT_v1.0`, `Nada2125/K | ar | handwriting-offline | mixed (MIT/apache-2.0/unspecified) | open | 04-mideast-handwriting.md |
| KHATT mirror — Kaggle `nizarcharrada/khattarabic` | ar | handwriting-offline | Kaggle terms | open (Kaggle account) | 04-mideast-handwriting.md |
| IFN/ENIT (Database of handwritten Arabic words) | ar | handwriting-offline (word) | free for non-commercial research | form (download area of | 04-mideast-handwriting.md |
| ADAB (Arabic handwriting Data Base) | ar | online handwriting (word) | open (IEEE DataPort) | open | 04-mideast-handwriting.md |
| AHDB / AHDBase (Ain Shams Univ., "shazeem") | ar | handwriting-offline (digits + words) | free download | open | 04-mideast-handwriting.md |
| MADBase mirrors — HF `MagedSaeed/MADBase`, Kaggle `mloey1/ahdd1`, `hos | ar | handwriting-offline (digits) | open | open | 04-mideast-handwriting.md |
| AlexU-Word (Alexandria University) | ar | handwriting-offline (isolated word,  | research | open (paper + GitHub r | 04-mideast-handwriting.md |
| AHAWP (Arabic Handwritten Alphabets, Words and Paragraphs Per User) | ar | handwriting-offline (char/word/parag | open (Mendeley Data) | open | 04-mideast-handwriting.md |
| Muharaf (Manuscripts of Handwritten Arabic) | ar | handwriting-offline (page) | research | open | 04-mideast-handwriting.md |
| TheSeniorTeam/Arabic_Manuscript_Collection_Dataset (HF) | ar | handwriting-offline | unspecified | open | 04-mideast-handwriting.md |
| OmarMDiab/Egyptian-Handwriting-Dataset (HF) | ar | handwriting-offline (word) | unspecified | open | 04-mideast-handwriting.md |
| AHCD1 — Arabic Handwritten Characters Dataset (Banha Univ., mloey) | ar | handwriting-offline (isolated char) | "Database: Open Database, Contents: Database Contents" | open | 04-mideast-handwriting.md |
| Dataset of Handwritten Arabic Characters with Harakat (warcoder) | ar | handwriting-offline (isolated char + | Kaggle terms | open | 04-mideast-handwriting.md |
| NIST OpenHaRT (Open Handwriting Recognition and Translation, 2010/2013 | ar | handwriting-offline (page/doc) | evaluation data | registration (NIST eva | 04-mideast-handwriting.md |
| HHD_v0 / HHD_v1 (Handwritten Hebrew Dataset, TC-11 UAB) | he | handwriting-offline (isolated char) | CC-BY-3.0 (per HF mirror tags) | open | 04-mideast-handwriting.md |
| HHD mirrors — HF `sivan22/hebrew-handwritten-characters`, `sivan22/heb | he | handwriting-offline (char) | CC-BY-3.0 (HF) | open | 04-mideast-handwriting.md |
| ivrit.ai Hebrew handwriting (lines, real) | he | handwriting-offline (line/page) | ivrit.ai open-data license v2 ("other" on HF) | open | 04-mideast-handwriting.md |
| HeOCR/hash (rights-clean scanned handwritten Hebrew docs) | he | handwriting-offline (page) | rights-clean (public domain) | open | 04-mideast-handwriting.md |
| HebHTR (repo with Hebrew HTR data/preprocessing) | he | handwriting-offline | unspecified | open | 04-mideast-handwriting.md |
| UHaT — Urdu Handwritten Text (TC-11, COMSATS) | - | handwriting-offline (char+digits) | open (Zenodo "Dataset Open") | open | 04-mideast-handwriting.md |
| NUST-UHWR (NUST Unconstrained Handwritten Urdu Recognition) | - | handwriting-offline (line) | open (Zenodo) | open | 04-mideast-handwriting.md |
| UOHTD (Urdu Offline Handwritten Text Dataset) | - | handwriting-offline (line/word) | research | open (paper, Springer/ | 04-mideast-handwriting.md |
| Urdu Katib Handwritten Dataset | - | handwriting-offline (page) | research | open (arxiv 2606.19139 | 04-mideast-handwriting.md |
| KSTRV1 (Kurdish Scene Text Recognition v1) | ar,en | scene-text-wild (word crops) | open (Zenodo) | open | 04-mideast-handwriting.md |
| K-ZHMARA (Kurdish digits) & K-PIT (Kurdish isolated characters) | - | handwriting-offline (char/digits) | open (Mendeley Data) | open | 04-mideast-handwriting.md |
| KurdSet + Kurdish standard EMNIST-like char dataset | - | handwriting-offline (char) | open | open | 04-mideast-handwriting.md |
| HF `RebinMA/Isolated-Central-Kurdish-Handwritten-Characters` | - | handwriting-offline (char) | CC-BY-4.0 | open | 04-mideast-handwriting.md |
| Hoda (Farsi digits) + FHT (Farsi handwritten text) + Persian Handwritt | - | handwriting-offline (digits / line / | free research | open | 04-mideast-handwriting.md |
| Khayyam Offline Persian Handwriting Dataset | - | handwriting-offline (word) | open (Harvard Dataverse) | open | 04-mideast-handwriting.md |
| DastKhat (Persian handwritten sentences) | - | handwriting-offline (line/sentence) | open | open | 04-mideast-handwriting.md |
| POH-Db (Persian Online Handwritings) | - | online handwriting | open | open | 04-mideast-handwriting.md |
| HF Persian text-line OCR sets: `mohajesmaeili/Persian_Arabic_TextLine_ | ar | handwriting-offline (line) / synthet | MIT / unspecified | open | 04-mideast-handwriting.md |
| T-H-E Dataset (Turkish-Hungarian-English handwritten chars) | en,hu,tr | handwriting-offline (char) | open | open | 04-mideast-handwriting.md |
| Turkish handwriting word/char Kaggle sets: `muhammeterem/turkish-and-e | tr | handwriting-offline (char/word) | Kaggle terms | open | 04-mideast-handwriting.md |
| HF Turkish OCR: `orkungedik/ocr_turkish_char_dataset` (100K-1M), `orku | tr | mixed (scene/printed/handwritten, un | mixed | open | 04-mideast-handwriting.md |
| ARASTI (Arabic scene text in the wild) | ar | scene-text-wild (word) | open (IEEE DataPort) | open | 04-mideast-handwriting.md |
| EvArEST (Everyday Arabic-English Scene Text) | ar,en | scene-text-wild | BSD-3-Clause (HF tags) | open | 04-mideast-handwriting.md |
| ICDAR 2017 MLT / ICDAR 2019 RRC-MLT (Arabic subset) | ar | scene-text-wild | research | registration (RRC port | 04-mideast-handwriting.md |
| ICDAR 2013 Focused Scene Text (ch=2) | en | scene-text-wild | research | open (direct zip) | 05-scene-text-wild.md |
| ICDAR 2015 Incidental Scene Text (ch=4) | en | scene-text-wild | research | open (direct zip) | 05-scene-text-wild.md |
| ICDAR 2017 MLT / RRC-MLT (ch=8) | ar,de,en,fr,it,ja,ko,zh | scene-text-wild | research | reg | 05-scene-text-wild.md |
| ICDAR 2019 MLT / RRC-MLT-2019 (ch=15) | ar,de,en,fr,hi,it,ja,ko,zh | scene-text-wild | research | reg | 05-scene-text-wild.md |
| ICDAR 2019 ArT / RRC-ArT (ch=14) | en,zh | scene-text-wild | research | reg (+Baidu mirror) | 05-scene-text-wild.md |
| ICDAR 2019 LSVT (ch=16) | en,zh | street-view (real streets: storefron | research | reg (+Baidu mirror) | 05-scene-text-wild.md |
| ICDAR 2019 ReCTS (ch=12) | zh | scene-text-wild (phone camera) | research | reg | 05-scene-text-wild.md |
| ICDAR 2019 DeText | zh | scene-text-wild | research | reg | 05-scene-text-wild.md |
| HierText (ch=18, ICDAR 2023) | en | scene-text-wild + documents | images CC BY 2.0 (Open Images v6); annotations via repo | open | 05-scene-text-wild.md |
| ICDAR 2021 Scene Video Text Spotting | en,zh | video | research | reg | 05-scene-text-wild.md |
| ICDAR 2021/2024 Occluded RoadText (ch=29) | en | video (road, occluded street text) | research | reg | 05-scene-text-wild.md |
| ICDAR 2024 RDTAG — Reading Documents Through Aria Glasses | en | scene-text-wild (egocentric wearable | research | open/reg | 05-scene-text-wild.md |
| ICDAR 2025 MLT-RSTR / MLT-STDR-2025 | hi | scene-text-wild (roadside scene text | "freely available for academic and research purposes" | open (val) / competiti | 05-scene-text-wild.md |
| ICDAR 2024/2025 Historical Map Text (ch=28 / ch=32) | - | scanned maps | research | reg | 05-scene-text-wild.md |
| SVT (Street View Text) | en | street-view | research | open | 05-scene-text-wild.md |
| SVT-PC (SVT-Perspective) | en | street-view, perspective-distorted | research | open (Baidu) | 05-scene-text-wild.md |
| USTB-SV1K | en | street-view | research | open | 05-scene-text-wild.md |
| IIIT5K-Word | en | scene-text-wild (Google image search | research | open | 05-scene-text-wild.md |
| COCO-Text v2 | en | scene-text-wild (MS COCO photos — ev | annotations **CC BY 4.0** (Cornell SE3); images = MS COC | open | 05-scene-text-wild.md |
| COCO-TS (COCO Text Segmentation) | en | scene-text-wild | CC BY 4.0 | open | 05-scene-text-wild.md |
| Total-Text | en | scene-text-wild (curved/multi-orient | research | open | 05-scene-text-wild.md |
| SCUT-CTW1500 | zh | scene-text-wild (curved Chinese) | research only ("free to academic community") | open | 05-scene-text-wild.md |
| RCTW-17 (Reading Chinese Text in the Wild) | en,zh | scene-text-wild (camera/phone + some | research | open (Baidu) | 05-scene-text-wild.md |
| MSRA-TD500 | en,zh | scene-text-wild (multi-oriented, arb | research | open | 05-scene-text-wild.md |
| KAIST Scene Text Database | en,ko | scene-text-wild (indoor+outdoor, day | research | open | 05-scene-text-wild.md |
| CUTE80 | en | scene-text-wild (curved) | research | open | 05-scene-text-wild.md |
| TextOCR | en | scene-text-wild | **CC BY 4.0** (verified on textvqa.org) | open | 05-scene-text-wild.md |
| Open Images V6/V7 (text via HierText subset; OID itself has no text bo | - | scene-text-wild (web-sourced photos) | images CC BY 2.0; annotations CC BY-SA 4.0 | open | 05-scene-text-wild.md |
| FSNS (French Street Name Signs) | fr | street-view (crops of street name si | research (Google) | open via TFDS/Kaggle ( | 05-scene-text-wild.md |
| MTWI 2018 (Multi-Type Web Images) | en,zh | web screenshots (Taobao) — not camer | competition (Tianchi) | form/reg | 05-scene-text-wild.md |
| ShopSign | zh | scene-text-wild (Chinese shop signs  | research | open | 05-scene-text-wild.md |
| SignboardText (IEEE Access 2024) | zh | scene-text-wild signboards | research | open | 05-scene-text-wild.md |
| ReCTS / LSVT / RCTW / CTW1500 / DeText | zh | (see section A/B) | — | — | 05-scene-text-wild.md |
| IndicSTR12 (ICDAR 2023 ws) | hi | scene-text-wild (word crops from rea | research | open | 05-scene-text-wild.md |
| IIIT-ILST | hi | scene-text-wild | research | open | 05-scene-text-wild.md |
| Bharat Scene Text Dataset (BSTD) | en | scene-text-wild (roadside/storefront | research/public (Bhashini) | open | 05-scene-text-wild.md |
| MLT-STDR-2025 (ICDAR 2025 MLT-RSTR) | hi | scene-text-wild roadside | academic free | open/comp | 05-scene-text-wild.md |
| MLT-2017/2019 (bn, hi) | hi | scene-text-wild | research | reg | 05-scene-text-wild.md |
| VinText (CVPR 2021, VinAI) | vi | scene-text-wild | research | open | 05-scene-text-wild.md |
| KAIST | en,ko | scene-text-wild | research | open | 05-scene-text-wild.md |
| MLT-17/19 | ja,ko,zh | scene-text-wild | research | reg | 05-scene-text-wild.md |
| SROIE (ICDAR 2019, ch=13) | en | doc-wild | **CC BY 4.0** (stated on RRC ch=13) | reg (free RRC account) | 05-scene-text-wild.md |
| CORD v2 (NAVER CLOVA) | en | doc-wild | CC BY 4.0 per HF card (v1 was research-only) | open | 05-scene-text-wild.md |
| FUNSD | en | doc-wild (scanned) | FUNSD license: non-commercial research/education | open | 05-scene-text-wild.md |
| DocILE (ICDAR 2023) | cs,en | doc-wild | research (paper); access by token | form (registration) | 05-scene-text-wild.md |
| SKU-110K (Trax, CVPRW 2019) | - | product-shelf (real store shelves, w | CC BY-NC 4.0? (unverified — check Ultralytics page) | open | 05-scene-text-wild.md |
| RPC (Retail Product Checkout) | - | product-shelf (checkout tray photos) | research | open (Kaggle/Baidu) | 05-scene-text-wild.md |
| Library Dataset (book inventory) | - | product-shelf (bookshelves, high-res | research | open | 05-scene-text-wild.md |
| Open Shelves (book spines, Roboflow/Zenodo) | en | product-shelf | open (Roboflow) | open | 05-scene-text-wild.md |
| Global License Plate Dataset (GLPD, 2024) | ar,zh | scene-text-wild (vehicles, traffic c | CC BY-NC-ND 4.0 | unclear (contact/autho | 05-scene-text-wild.md |
| Billboard detection (Roboflow Universe) | - | scene-text-wild (billboards) | CC (varies) | open | 05-scene-text-wild.md |
| Roboflow Universe — scene text (community) | - | scene-text-wild | per-dataset (often CC BY 4.0) | open | 05-scene-text-wild.md |
| MLT-19-Syn | - | synthetic | research | reg | 05-scene-text-wild.md |
| interfaze-ai/ocr-mlt-50m | - | synthetic/mixed OCR | check card | open | 05-scene-text-wild.md |
| nvidia/OCR-Synthetic-Multilingual-v2 | - | synthetic | check card | open | 05-scene-text-wild.md |
| wulipc/CC-OCR | en,zh | mixed (synthetic + real) | MIT | open | 05-scene-text-wild.md |
| ahmedheakl/docatlas_instruct | en,pl,de,fr,es,it,pt,nl,cs,sk,hu,ro,tr,s | mixed (document pages, scanned) | cc-by-4.0 | open | 06-huggingface.md |
| WueNLP/Synthdog-Multilingual-100 | en,pl,de,fr,es,it,pt,nl,cs,sk,hu,ro,tr,s | synthetic (SynthDoG) | apache-2.0 | open | 06-huggingface.md |
| nvidia/OCR-Synthetic-Multilingual-v1 | en,ja,ko,ru,zh | synthetic (SynthDoG, Nemotron) | cc-by-4.0 | open | 06-huggingface.md |
| lightonai/LightOnOCR-mix-0126 | ar,bg,de,el,en,es,fr,hi,it,ja,nl,pl,pt,r | mixed (distilled from PDFs) | other (LightOn research license — check card) | open | 06-huggingface.md |
| Cognitive-Lab/NayanaOCR_Corpus_2025 | ar,de,en,es,fr,hi,it,ja,ko,ru,th,zh | synthetic rendered pages, fully para | cc-by-nc-4.0 | open | 06-huggingface.md |
| Nexdata-kr/500000-Images-Multilingual-OCR-Dataset-in-21-Languages | de,en,es,fr,it,ja,ko,pt,ru,vi | scene-text-wild + photographed docs | not stated | open | 06-huggingface.md |
| Delores-Lin/MDPBench | ar,de,en,es,fr,hi,it,ja,ko,nl,pt,ru,th,v | scene-text-wild / documents (benchma | apache-2.0 | open | 06-huggingface.md |
| Bhashini-IITJ/Bharat-Scene-Text-Dataset | en,hi | scene-text-wild (Indic street scenes | other (Bhashini terms) | **gated-auto** | 06-huggingface.md |
| Saumya-Mundra/MIST-Dataset | en,hi | scene-text-wild (incidental) | other | open | 06-huggingface.md |
| WUJUNCHAO/DetectRL-X | ar,de,en,es,fr,pt,ru,zh | text-only (LLM-vs-human) | mit | open | 06-huggingface.md |
| issai/Wild1024 | ar,en,es,fr,ru,tr,zh | scene-text-wild | not stated | open | 06-huggingface.md |
| Dataclusterlabspvtltd/Multilingual_OCR_Annotation_Dataset | ar,he,ja,th | mixed (docs + scenes) | cc-by-4.0 | open | 06-huggingface.md |
| FrancophonIA/ICDAR_2019_Competition_Post-OCR_Text_Correction | - | text-only (post-OCR correction corpu | not stated | open | 06-huggingface.md |
| yunusserhat/TextOCR-Dataset | en,zh | scene-text-wild | not stated | open | 06-huggingface.md |
| yunusserhat/Total-Text-Dataset | en,zh | scene-text-wild (curved) | not stated | open | 06-huggingface.md |
| yunusserhat/MSRA-TD500-Dataset | en,zh | scene-text-wild (oriented) | not stated | open | 06-huggingface.md |
| MiXaiLL76/CTW1500_OCR | en | scene-text-wild (curved, long) | mit | open | 06-huggingface.md |
| MiXaiLL76/ICDAR2015_OCR | en | scene-text-wild | mit | open | 06-huggingface.md |
| howard-hou/COCO-Text | en | scene-text-wild | not stated | open | 06-huggingface.md |
| jsdnrs/ICDAR2019-SROIE | en | scene-text-wild (receipts) | cc-by-4.0 | open | 06-huggingface.md |
| howard-hou/OCR-VQA | en | scene-text-wild (VQA) | not stated | open | 06-huggingface.md |
| kenza-ily/icdar_disco | ar,hi,ja,ko,zh | scene-text-wild (mini multilingual) | not stated | open | 06-huggingface.md |
| SEACrowd/vintext | vi | scene-text-wild (Vietnamese) | agpl-3.0 | open (trust_remote_cod | 06-huggingface.md |
| lumimusta/Low-light_Scene_Text_Dataset | en,es | scene-text-wild (low-light) | mit | open | 06-huggingface.md |
| macsz/street-view-text-weather | en | scene-text-wild (street view, weathe | not stated | open | 06-huggingface.md |
| useKled/street-and-shop-signs + handwritten-public-signage + transit-d | en,th,vi | scene-text-wild | other | **gated-manual** | 06-huggingface.md |
| Titlehhhh/captchaocr-dataset | en,ru | synthetic-ish (captcha) | other | open | 06-huggingface.md |
| Teklia/IAM-line | en | handwriting-offline | mit | open | 06-huggingface.md |
| Teklia/RIMES-2011-line | fr | handwriting-offline | mit | open | 06-huggingface.md |
| agomberto/FrenchCensus-handwritten-texts + thomas-C/popp | fr | handwriting-offline (historical) | mit / cc-by-4.0 | open | 06-huggingface.md |
| m-biriuchinskii/ICDAR2017-filtered-1800-1900 | fr | handwriting-offline (historical) | not stated | open | 06-huggingface.md |
| fhswf/german_handwriting | de | handwriting-offline | afl-3.0 | open | 06-huggingface.md |
| RA-Data-Science/DiEm_HTR | da | handwriting-offline (17th c.) | cc-by-4.0 | open | 06-huggingface.md |
| aarhus-city-archives/historical-danish-handwriting | da | handwriting-offline (historical) | cc-by-4.0 | open | 06-huggingface.md |
| caveman273/Finnish-OCR-evaluation + caveman273/aida-handwritten | en,fi,sv | handwriting-offline + printed | mit | open | 06-huggingface.md |
| Rahvusarhiiv/et_handwriting_recognition (+ _complete, _segmentation) | et | handwriting-offline (historical) | cc0-1.0 | open | 06-huggingface.md |
| PiotrSty/ehri-pl-lines | pl | handwriting-offline (typewritten his | cc-by-4.0 | open | 06-huggingface.md |
| Empatixx/synth-text-recognition-cs (+ -multilines-cs) | cs | synthetic | not stated | open | 06-huggingface.md |
| mazafard/portuguese-ocr-dataset | pt | mixed | mit | open | 06-huggingface.md |
| moganai/TurkishOCR-Bench + emredeveloper/turkish-ocr | tr | mixed | other / mit | open | 06-huggingface.md |
| UkrainianCatholicUniversity/rukopys | uk | handwriting-offline | cc-by-4.0 | open | 06-huggingface.md |
| AntiplagiatCompany/HWR200 | ru | handwriting-offline | apache-2.0 | open | 06-huggingface.md |
| johnlockejrr/KHATT_v1.0_dataset | ar | handwriting-offline | mit | open | 06-huggingface.md |
| Melaraby/EvArEST-dataset-for-Arabic-scene-text-recognition | ar | scene-text-wild | bsd-3-clause | open | 06-huggingface.md |
| aamijar/muharaf-public | ar | handwriting-offline (manuscripts) | cc-by-nc-sa-4.0 | open | 06-huggingface.md |
| freococo/ocr_arabic_books | ar | scanned books | cc-by-nc-nd-4.0 | open | 06-huggingface.md |
| sivan22/hebrew-handwritten-dataset | he | handwriting-offline (chars) | cc-by-3.0 | open | 06-huggingface.md |
| ivrit-ai/hebrew-handwriting-ocr-benchmark | he | handwriting-offline (benchmark) | other (ivrit.ai license) | **gated-auto** | 06-huggingface.md |
| Kotomiya07/kuzushiji-dataset-coco / -characters / -yolo | ja | handwriting-offline (historical book | cc-by-sa-4.0 | open | 06-huggingface.md |
| Kotomiya07/premodern-japanese-books-line-ocr (+ -page-ocr) | en,ja | handwriting-offline (premodern) | other | open | 06-huggingface.md |
| eridgd/honmono-ocr-test | ja | handwriting-offline (modern, real) | cc-by-4.0 | open | 06-huggingface.md |
| Teklia/CASIA-HWDB2-line | zh | handwriting-offline | mit | open | 06-huggingface.md |
| SWHL/ChineseOCRBench + priyank-m/chinese_text_recognition + Eioss/CC-O | en,zh | mixed scene/doc | apache-2.0 / none / mit | open | 06-huggingface.md |
| Nexdata-kr/104320-Images-Korean-and-Hindi-OCR-Data-in-Natural-Scenes | hi,ko | scene-text-wild | not stated | open | 06-huggingface.md |
| jbaudanza/korean-handwriting-strokes | ko | handwriting-offline (pen strokes) | cc-by-sa-4.0 | open | 06-huggingface.md |
| iapp/thai_handwriting_dataset | th | handwriting-offline | apache-2.0 | open | 06-huggingface.md |
| 5CD-AI/Viet-Handwriting-OCR-v2 + 5CD-AI/VietHTR-Line | vi | handwriting-offline | cc-by-nc-nd-4.0 | **gated-manual** | 06-huggingface.md |
| evanilalitha/IIIT-INDIC-HW-WILD | hi | handwriting-offline **in the wild** | other (mixed, see LICENSE.md) | open | 06-huggingface.md |
| sarvamai/indic-ocr-bench | en,hi | mixed docs (benchmark) | apache-2.0 | open | 06-huggingface.md |
| hari31416/hindi-english-line-ocr + jai9999/hindi-english-line-ocr | en,hi | handwriting-offline + printed lines | other | open | 06-huggingface.md |
| rifathridoy/bengali-ocr-synthetic + Gritworks/synthetic-bengali-hindi- | hi | synthetic + bench | cc-by-4.0 / mit(gated) | open | 06-huggingface.md |
| mvbalaji/tamil-ocr-benchmark + meharuhanzz/OCR-Bench1000-Tamil | en,hi | bench | cc-by-4.0 / mit(gated) | open | 06-huggingface.md |
| prthm29/Gujarati-Handwritten-Dataset (+ zarvin114, TestUpdate mirrors) | - | handwriting-offline (words) | apache-2.0 | open | 06-huggingface.md |
| fffoivos/greek-ocr-eleni-lines + fffoivos/greek-ocr-lines | el | handwriting-offline / historical | cc-by-4.0 / none | open | 06-huggingface.md |
| Reza2kn/persian-handwriting-pages-369k (+ -3.69m) | - | synthetic handwritten pages | cc-by-sa-3.0 (+gfdl) | open | 06-huggingface.md |
| saeidseyfi/khattat | ar,en | synthetic handwritten lines | cc-by-4.0 | open | 06-huggingface.md |
| loay/arabic-ocr-synthetic-scans-faker-300k | ar | synthetic scans | cc-by-4.0 | open | 06-huggingface.md |
| nubuwwat/khatme-nubuwwat-ocr-dataset + calfa-ai/AMIDDA | ar | handwriting/scanned | other | open | 06-huggingface.md |
| irskhirtladze/georgian-synthetic-ocr | en | synthetic | apache-2.0 | open | 06-huggingface.md |
| tetrak/armenian-ocr-crops + armvectores/handwritten_text(+_detection)  | en,ru | handwriting-offline | cc-by-sa-4.0 / none / mit | open | 06-huggingface.md |
| HumynLabs/English-Handwritten-Math-Notes-Dataset + WindyVerse/Handwrit | en,zh | handwriting-offline (notes/math) | cc-by-4.0 / apache-2.0 / cc-by-nc-4.0(gated) / cc-by-nc- | open / gated for Xinyu | 06-huggingface.md |
| wendlerc/RenderedText | en | synthetic (3D-rendered handwriting,  | not stated (LAION-derived) | open | 06-huggingface.md |
| debugdll/TextSynth-100k | de,en,es,fr,it,ja,ko,pt,ru,zh | synthetic | apache-2.0 | open | 06-huggingface.md |
| priyank-m/MJSynth_text_recognition | en | synthetic (90 k words) | not stated | open | 06-huggingface.md |
| cyttic/diffusionpen-hebrew-handwriting | he | synthetic (DiffusionPen) | mit | open | 06-huggingface.md |
| AliShafiee2003/persian-ocr-garshasp-70c | ar | synthetic | cc-by-4.0 | open | 06-huggingface.md |
| ZihCiLin/traditional-chinese-ocr-synthetic | zh | synthetic (historical) | cc-by-nc-4.0 | open | 06-huggingface.md |
| deepcopy/japanese-synthetic-ocr-150k | ja | synthetic | not stated | open | 06-huggingface.md |
| iamkushagratomar/devanagari-ocr-synthetic-80k | hi | synthetic | mit | open | 06-huggingface.md |
| Aus-23/indic-synthetic-scene-text-1000 | hi | synthetic scene | not stated | open | 06-huggingface.md |
| tehnik-tehnolog/bilingual-ocr-ru-en-synthetic | en,ru | synthetic | mit | open | 06-huggingface.md |
| hyperbots-inc/synthetic-{handwritten-forms,bad-scans,rotated-text,doc- | en | synthetic docs | cc-by-4.0 | open | 06-huggingface.md |
| Voxel51/high-quality-invoice-images-for-ocr + UniqueData/ocr-receipts- | en | synthetic/wild receipts | odbl / cc-by-nc-nd-4.0 | open | 06-huggingface.md |
| MartinThoma/wili_2018 | en,pl,de,fr,es,it,pt,nl,cs,sk,hu,ro,tr,s | text-only LID | odbl | open | 06-huggingface.md |
| cis-lmu/udhr-lid | - | text-only LID | cc0-1.0 | open | 06-huggingface.md |
| commoncrawl/CommonLID | - | text-only LID | other (CC-derived) | **gated-auto** | 06-huggingface.md |
| papluca/language-identification | ar,bg,de,el,en,es,fr,hi,it,ja,nl,pl,pt,r | text-only LID | not stated | open | 06-huggingface.md |
| openlanguagedata/flores_plus | - | text-only (parallel) | cc-by-sa-4.0 | **gated-auto** | 06-huggingface.md |
| allenai/nllb | - | text-only | not stated (CC-BY-NC-ish; card) | open | 06-huggingface.md |
| cis-lmu/GlotCC-V1 | - | text-only (Common Crawl monolingual) | cc0-1.0 | open | 06-huggingface.md |
| BramVanroy/CommonCrawl-CreativeCommons (C5) | de,en,es,fr,it,nl | text-only | cc | open | 06-huggingface.md |
| Tatoeba on HF | - | text-only parallel sentences | cc-by-2.0 | open | 06-huggingface.md |
| IAM Handwriting DB (+IAM-OnDB) | en | hw-offline | custom: "publicly accessible and freely available for ** | open (direct download, | 08-licenses-access-synthetic.md |
| George Washington DB | en | hw-offline | same fki statement: non-commercial research (⚠️NC) | open | 08-licenses-access-synthetic.md |
| RIMES (complete) | fr | hw-offline (letters/faxes, scanned) | **released publicly in 2024 by Mitek "under a permissive | open (Zenodo, no NDA a | 08-licenses-access-synthetic.md |
| Bentham (Transcribe Bentham / Transkribus) | en | hw-offline | transcripts released under **CC BY-NC-ND 4.0** (⚠️NC ⚠️N | open via Transkribus p | 08-licenses-access-synthetic.md |
| CVL Database | de,en | hw-offline | **CC BY-NC 3.0** (⚠️NC) — stated on TU Wien page; Zenodo | open | 08-licenses-access-synthetic.md |
| NIST SD19 | en | hw-offline (scanned forms) | US Gov work: not copyrighted in the US (NIST SRD copyrig | fee (order via NIST SR | 08-licenses-access-synthetic.md |
| Kuzushiji / KMNIST (Kuzushiji-MNIST, -49, -Kanji; full Kuzushiji) | ja | hw-offline (digitized books) | **CC BY-SA 4.0** (⚠️SA) — codh.rois.ac.jp & github rois- | open | 08-licenses-access-synthetic.md |
| CASIA-HWDB / OLHWDB (+WPTT) | zh | hw-offline (HWDB) + online (OLHWDB) | custom **academic-research-only** application form (⚠️NC | form (signed applicati | 08-licenses-access-synthetic.md |
| SCUT-HCCDoc | zh | **hw-cam** (camera-captured document | "**non-commercial research purpose only**" (⚠️NC); train | form (signed+stamped a | 08-licenses-access-synthetic.md |
| KHATT | ar | hw-offline (forms, paragraphs) | free for **academic and research purposes** (custom agre | form (registration on  | 08-licenses-access-synthetic.md |
| AHDB (KFUPM Arabic Handwriting DB) | ar | hw-offline (words/lines) | research-use (custom, KFUPM) (⚠️NC, partially unverified | form (contact KFUPM) | 08-licenses-access-synthetic.md |
| IFN/ENIT | ar | hw-offline (words) | "free for **non-commercial** use"; ORDER/REGISTRATION fo | form (registration at  | 08-licenses-access-synthetic.md |
| ICDAR RRC family (rrc.cvc.uab.es) — ICDAR2013/2015 (ch=1–4), MLT-2017  | ar,de,en,fr,hi,it,ja,ko,zh | scene / doc | no single license text; per-challenge **one-step registr | register (per challeng | 08-licenses-access-synthetic.md |
| COCO-Text v2.0 | en | scene (on COCO images) | **annotations CC BY 4.0** (SE(3) Cornell Tech); images a | open | 08-licenses-access-synthetic.md |
| OpenImages V7 (+ Extensions, incl. text annotations used by TextOCR) | - | scene | images **CC BY 2.0**, annotations **CC BY 4.0** (openima | open | 08-licenses-access-synthetic.md |
| KAIST Scene Text DB | en,ko | scene | **CC BY-SA** (TC11 wiki: "licensed under a Creative Comm | open | 08-licenses-access-synthetic.md |
| SROIE (ICDAR 2019 receipts) | en | doc (scanned receipts) | RRC ch=13 competition terms (register); third-party HF r | register (rrc) | 08-licenses-access-synthetic.md |
| Hugging Face datasets (general) | - | all | per-dataset `license:` tag on the card; see https://hugg | open (`datasets.load_d | 08-licenses-access-synthetic.md |

## Zamrożona lista 30 języków (2026-11-27)

en pl de fr es it pt nl cs sk hu ro tr sv da fi et lt | ru uk bg el | zh ja ko hi th vi ar he — decyzja: trzymamy 30 klas; hierarchia skrypt→język w modelu. Rozszerzenia (bn ta ka hy fa ur sr lv sl hr) zostają w backlogu — pokrycie nimi zapewnia syntetyka + MLT-2025 Indic.
