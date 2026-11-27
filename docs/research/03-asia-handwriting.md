# Research 03 — Handwritten (offline HTR) datasets for ASIA

Zakres: zh, ja, ko, hi, bn, ta, te (+inne Indic), th, vi, km, my, mn — pismo odręczne offline (linie/słowa/strony/skanowane lub sfotografowane dokumenty), plus syntetyczne supplementy.

Legenda:
- **type**: `handwriting-offline` (skan/zdjęcie pisma odręcznego) | `scene-text-wild` (in the wild) | `online` (trajektorie pióra) | `synthetic`
- **access**: `open` | `form` (rejestracja/umowa) | `paywalled` | `niejasne`
- Weryfikacja: wpisy oznaczone ✅ otworzyłem i potwierdziłem zawartość; `(unverified)` = link z wyszukiwarki, nieotwierany.

## 1. Chiński (zh)

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| CASIA-HWDB1.0–1.2 (offline isolated chars) ✅ | zh | handwriting-offline (char-level) | 3 895 135 obrazów znaków, 1 020 pisarzy, 7 185 klas (3 866+3 319 hanzi + symbole) | research, umowa CASIA/NLPR | form | https://nlpr.ia.ac.cn/databases/handwriting/Offline_database.html | po wypełnieniu "Conditions of Use" (Download.html) | pliki `.gnt` (binarne, 300 dpi skany stron) | klasyczny benchmark HCCR; tylko izolowane znaki — słabe dla line-level lang-ID |
| CASIA-HWDB2 / OLHWDB (pages + lines) | zh | handwriting-offline (page/line) | HWDB2.0–2.2: strony A4 pisane długopisem, 1 020 pisarzy | research, umowa | form | https://nlpr.ia.ac.cn/databases/handwriting/Home.html | jw. | `.gnt` + txt | line-level i page-level; online wariant OLHWDB (trajektorie Anoto) |
| Teklia/CASIA-HWDB2-line (HF) ✅ | zh | handwriting-offline (line) | 52 160 linii (train 33 401 / val 8 318 / test 10 441), wys. 128 px | **MIT** | open | https://huggingface.co/datasets/Teklia/CASIA-HWDB2-line | `data/{train,validation,test}.parquet` (5.4 GB) | parquet: image+text | zweryfikowane przez HF API; gotowy drop-in, line-level zh |
| SCUT-HCCDoc ✅ | zh | handwriting-offline, **camera-captured in-the-wild dokumenty** | 12 253 zdjęć, 116 629 linii, 1 155 801 znaków | non-commercial research only, podpisana umowa | form (Baidu/OneDrive, train zaszyfrowany) | https://github.com/HCIILAB/SCUT-HCCDoc_Dataset_Release | Baidu Cloud (hasło `dlvc`, 2 GB) / OneDrive | obrazy + adnotacje linii (json/txt) | **kluczowy zbiór**: nieograniczone zdjęcia dokumentów (egzaminy, eseje), 5 podzbiorów; ScienceDirect 2020 |
| SCUT-EPT ✅ | zh | handwriting-offline (educational exam papers) | 4 250 klas znaków (4 033 popularne + 104 symbole + 113 "outlier") | non-commercial, umowa | form | https://github.com/HCIILAB/SCUT-EPT_Dataset_Release | Baidu Cloud (hasło `bk3x`, 1.08 GB) / OneDrive | obrazy + gt | przekreślenia, dopiski, szumne tło — bardzo "in the wild" |
| RCTW-17 (ICDAR2017 Reading Chinese Text in the Wild) ✅ | zh (+en) | scene-text-wild | >12 000 zdjęć z telefonów (train 7.6 GB / test 3.8 GB) | research (ICDAR) | open (bezpośrednie linki) | https://rctw.vlrlab.net/dataset | BaiduYun (kod 5mzs), hust.edu.cn, Google Drive | obrazy + txt (czworokąty + transkrypcje) | mix druku i pisma odręcznego na scenach; dobry jako test in-the-wild |
| ICDAR2019 HDRC — Large Structured Chinese Family Records | zh (klasyczny/historyczny) | handwriting-offline (page, historyczne rejestry rodowe) | duży korpus stron (ksiegi rodowe) (unverified: ~100k stron) | research | form | https://tc11.cvc.uab.es/datasets/ICDAR2019HDRC_1 | przez rejestrację TC-11 | obrazy stron + gt linii/znaków | historyczne pismo chińskie, page-level; przydatne jako "trudny" zh |
| Kaggle: Handwritten Chinese Character (Hanzi) Datasets | zh | handwriting-offline (char) | wiele podzbiorów (CASIA mirror itp.) | różne | open | https://www.kaggle.com/datasets/pascalbliem/handwritten-chinese-character-hanzi-datasets | Kaggle CLI | obrazy znaków | wygodny mirror CASIA na Kaggle |
| FudanVI benchmarking-chinese-text-recognition (lista zbiorów) | zh | — | README z linkami do RCTW-17, ICDAR2019-HDRC, SCUT… | — | open | https://github.com/FudanVI/benchmarking-chinese-text-recognition | — | — | dobra mapa źródeł zh (weryfikowane przez wyszukiwarkę) |

## 2. Japoński (ja)

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| KMNIST: Kuzushiji-MNIST / Kuzushiji-49 / Kuzushiji-Kanji ✅ | ja (kuzushiji) | handwriting-offline (char-level, historyczne) | 70 000 / 270 912 / 140 424 obrazów 28×28 (resp. 64×64 kanji) | **CC BY-SA 4.0** | open | https://codh.rois.ac.jp/kmnist/index.html.en ; https://github.com/rois-codh/kmnist ; HF `galilai-group/kmnist` | `download_data.py`, npz; HF parquet | npz/npy, 28×28 gray | ✅ zweryfikowane (CODH + GitHub + HF); klasy: 10/49 hiragana, 3 832 kanji; historyczne pismo (kuzushiji), nie współczesne |
| Kuzushiji Dataset (pełny, NIJL/CODH) | ja | handwriting-offline (books, page/char/word) | 4 258 książek, ~miliony znaków z adnotacją (unverified) | CC BY-SA 4.0 | open | https://codh.rois.ac.jp/kuzushiji/ | CODH download | npz + obrazy stron | pełny korpus zabytkowych ksiąg; page-level — dobry "trudny" ja |
| ETL Character Database (AIST: ETL-1…ETL-9) ✅ | ja | handwriting-offline (char-level, współczesne) | >1,27 mln obrazów znaków, ETL-9: 2 965 klas kanji+kana, 800 pisarzy | research license AIST (umowa) | form | https://etlcdb.db.aist.go.jp/?lang=en | po rejestracji AIST | obrazy 64×64/128×128 binary | klasyczna baza znaków japońskich (wer. strona AIST w wynikach) |
| Nexdata Japanese Handwriting OCR (4 538 / 5 147 images) | ja | handwriting-offline (line, współczesne) | 4 538 (ocr/1087) i 5 147 (ocr/1296) zdjęć linii | komercyjna (Nexdata) | paywalled | https://www.nexdata.ai/datasets/ocr/1087 ; /1296 ; HF `Nexdata/Handwriting_OCR_Data_of_Japanese_and_Korean` ; GitHub `Nexdata-AI/5147-Images-Japanese-Handwriting-OCR-data` | płatne | jpg+txt | współczesne japońskie pismo odręczne, linie |
| IngCrowd/japanese-handwriting-office-memo (HF) ✅ | ja | handwriting-offline (memo/notatki biurowe) | ~1–2k obrazów (726 pobrań) | CC BY-NC 4.0 | open | https://huggingface.co/datasets/IngCrowd/japanese-handwriting-office-memo | HF parquet | image+text | ✅ przez HF API; notatki odręczne — dobry materiał współczesnego ja |
| llm-jp/jawildtext (HF) | ja | scene-text-wild | korpus "dzikiego" tekstu (część odręczna) | open | open | https://huggingface.co/datasets/llm-jp/jawildtext | HF | obrazy+txt | mieszanka scen; patrz też plik 05 |
| Kaggle: Handwritten Japanese Hiragana Characters | ja | handwriting-offline (char) | 71 hiragana × ~7 000 | open | open | https://www.kaggle.com/datasets/farukece/handwritten-japanese-hiragana-characters | Kaggle | obrazy znaków (unverified) | tylko hiragana |

**GAP ja:** brak dużego, otwartego zbioru linii/słów współczesnego pisma japońskiego (poza Kuzushiji historycznym i płatnym Nexdata). ETL to tylko znaki. → syntetyka (patrz §8) będzie kluczowa dla ja line-level.

## 3. Koreański (ko)

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| Nexdata-kr/5711-Images-Korean-Handwriting-OCR-Dataset (HF) ✅ | ko | handwriting-offline, **zdjęcia smartfonem kartek (A4, zeszyt liniowy, kratka), 593 autorów** | 5 711 zdjęć, adnotacje: prostokąty linii + transkrypcje linii | komercyjne źródło, na HF bez tagu licencji (niejasne) | open | https://huggingface.co/datasets/Nexdata-kr/5711-Images-Korean-Handwriting-OCR-Dataset | HF (jpg+json, ~26 MB wg API) | jpg + json (bbox linii + tekst) | ✅ zweryfikowane przez HF API; najbliżej "in-the-wild" ko offline; eseje/wiersze/newsy |
| RanPil (2025) | ko | handwriting-offline (line/paragraph) | benchmark offline HTR ko (rozmiar: patrz paper, unverified) | research | niejasne (prawdopodobnie na wniosek) | https://www.sciencepublishinggroup.com/article/10.11648/j.ijdst.20251102.12 ; ResearchGate 393187052 | — | — | nowy benchmark ko (2025); sprawdzić dostępność danych |
| HumynLabs/Korean_Handwritten_Notes_Dataset (HF) ✅ | ko | handwriting-offline (notatki) | **tylko 9 obrazów** — za małe do treningu | niejasne | open | https://huggingface.co/datasets/HumynLabs/Korean_Handwritten_Notes_Dataset | HF | image (bez tekstów) | ✅ zweryfikowane; tylko jako próbka jakościowa. `HumynLabs/Korean-Documents-Dataset` — skany dokumentów <1k |
| KAIST Scene Text Database ✅ | ko+en | scene-text-wild | ~2,5 tys. zdjęć scen (wer. TC-11) | research | open | http://www.iapr-tc11.org/mediawiki/index.php/KAIST_Scene_Text_Database ; OpenDataLab mirror | TC-11 / opendatalab.com/OpenDataLab/KAIST_Scene_Text | obrazy + xml gt | klasyk scene-text ko; nie offline HTR, ale dobry test in-the-wild |
| jbaudanza/korean-handwriting-strokes (HF) ✅ | ko | online (trajektorie pióra, Neo Smartpen) | 6 448 linii hangul jako strumienie x/y+nacisk+czas | CC BY-SA 4.0 | open | https://huggingface.co/datasets/jbaudanza/korean-handwriting-strokes | HF | json/csv trajektorii | ✅ przez HF API; online — można renderować do obrazów offline |
| AI Hub Korean handwritten data (Korea) | ko | handwriting-offline | duże zbiory ko (aihub.or.kr) | research, rejestracja | form | https://www.aihub.or.kr (unverified) | aihub | różne | warto sprawdzić konkretne "손글씨" zbiory na AI Hub |
| Nexdata-kr/104320-Images-Korean-and-Hindi-OCR-Data-in-Natural-Scenes (HF) | ko+hi | scene-text-wild | 104 320 zdjęć naturalnych scen | komercyjne | open (HF) | https://huggingface.co/datasets/Nexdata-kr/104320-Images-Korean-and-Hindi-OCR-Data-in-Natural-Scenes | HF | jpg+json | scene ko+hi — patrz też plik 05 |

## 4. Hindi (hi) i inne Indic

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| IIIT-INDIC-HW-WORDS — Hindi ✅ | hi | handwriting-offline (word) | 95 431 obrazów słów (train 69 853 / val 12 708 / test 12 870), 12 pisarzy, 11 030 unikalnych słów; skan 600 dpi | research | **open** (bezpośrednie zipy) | https://ilocr.iiit.ac.in/dataset/18/ | train.zip / val.zip / test.zip na stronie | jpg + `train_gt.txt` (tab-separated) | ✅ zweryfikowane; strona projektu obejmuje wszystkie skrypty Indic: https://cvit.iiit.ac.in/research/projects/cvit-projects/indic-hw-data (hi, bn, ta, te, gu, mr, ml, kn, pa, or…) |
| IIIT-INDIC-HW-WORDS (inne języki Indic + mirror Kaggle) | bn, ta, te, gu, mr, ml, kn, pa, or, as | handwriting-offline (word) | per-język sety słowne | research | open | https://cvit.iiit.ac.in/research/projects/cvit-projects/iiit-indic-hw-words ; Kaggle mirror: https://www.kaggle.com/datasets/himanshukumarrajak/indic-data | jw. | zip | ✅ projekt istnieje (strona cvit blokowała automat, ale ilocr.iiit.ac.in działa); Kaggle `indic-data` |
| IIIT-Indic-HW-UC — Unconstrained Camera-Captured Indic Offline Handwritten ✅ | hi, bn, ta, te + inne Indic | handwriting-offline, **zdjęcia kamerą dokumentów in-the-wild** | korpus wielojęzyczny (rozmiar: PDF, unverified) | research | form | https://cvit.iiit.ac.in/usodi/ucciohd.php ; paper: https://cvit.iiit.ac.in/images/ConferencePapers/2024/Unconstrained-Camera-Captured-Indic-Offline-Handwritten-Dataset.pdf | przez rejestrację USODI | obrazy + gt | **kluczowy dla Indic in-the-wild** (ICDAR2024 paper) |
| ICFHR2022 / ICDAR2023 / ICDAR2024 Indic HTR competition datasets | hi, bn, ta, te, … (wiele Indic) | handwriting-offline (word/line) | zbiory konkursowe IHTR | research | form | https://cvit.iiit.ac.in/ihtr2022/dataset.html ; https://ilocr.iiit.ac.in/ihtr/dataset.html ; https://ilocr.iiit.ac.in/icdar_2024_hwd/ | rejestracja konkursu | obrazy + gt | ✅ strony istnieją; ICDAR2024 HWD = rozpoznawanie + VQA na dokumentach odręcznych (głównie Indic) |
| DohaScript ✅ (abstrakt) | hi | handwriting-offline (ciągły tekst, 531 autorów, 6 doh) | duży, multi-writer | niejasne (paper 2026) | niejasne | https://arxiv.org/abs/2602.18089 | — | — | ✅ abstrakt zweryfikowany; ciągłe pismo dewanagari — idealne line-level hi, ale dostępność danych do sprawdzenia |
| CMATERdb (Devanagari chars/digits) | hi | handwriting-offline (char) | ~char-level set (TFDS) | open | open | https://www.tensorflow.org/datasets/catalog/cmaterdb ; https://github.com/prabhuomkar/CMATERdb | TFDS / GitHub npz | npz | ✅ znany katalog TFDS |
| Calam-Devanagari | hi | handwriting-offline (char + modyfikatory) | korpus znaków z wariantami | open | open | https://github.com/CalamDataset/Calam-Devanagari-database | GitHub | obrazy | (unverified) |
| Kaggle: Tamil Handwritten Dataset | ta | handwriting-offline | set znaków/słów tamilskich | open | open | https://www.kaggle.com/datasets/karmukilandk/tamil-handwritten-dataset | Kaggle | obrazy (unverified) | ta |

## 5. Bengalski (bn)

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| BanglaWriting ✅ | bn | handwriting-offline (znaki/słowa/linie/strony) | 260 pisarzy, strony z bounding-boxami | research (Mendeley, DOI 10.17632/r43wkvdk4w.1) | open | https://data.mendeley.com/datasets/r43wkvdk4w/1 ; https://github.com/QuwsarOhi/BanglaWriting ; arXiv:2011.07499 | Mendeley zip | obrazy + adnotacje | ✅ zweryfikowane (GitHub README + DOI); multi-purpose offline bn |
| Ekush (Kaggle) | bn | handwriting-offline (znaki+cyfry) | duży set bangla (unverified) | open | open | https://www.kaggle.com/datasets/shahariar/ekush | Kaggle | obrazy klas (unverified) | klasyczny zbiór znaków bn |
| ashrafulsohan/bengali-handwritten-text (HF) | bn | handwriting-offline | korpus linii (307 pobrań) | CC BY-NC 4.0 | open | https://huggingface.co/datasets/ashrafulsohan/bengali-handwritten-text | HF parquet | image+text | ✅ z wyszukiwarki HF API |
| BPS2025 | bn | handwriting-offline (pismo dzieci, primary script) | demograficzny zbiór bn | research | open (PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC13062511/ | — | obrazy | (unverified) — nisza: pismo dziecięce bn |

## 6. Tajski (th)

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| iapp/thai_handwriting_dataset (HF) ✅ | th | handwriting-offline (linie z dokumentów BEST2019) | 13 600 par obraz–tekst | niejasne (pochodzenie BEST2019/NECTEC) | open | https://huggingface.co/datasets/iapp/thai_handwriting_dataset | HF parquet | image+text (`round33_best2019.label`) | ✅ zweryfikowane przez HF; prawdziwe linie odręczne th |
| Burapha-TH ✅ | th | handwriting-offline (znaki, cyfry, sylaby) | multi-purpose set (MDPI 2022, DOI 10.3390/app12084083) | open (paper open access) | open; HF lustra: `SEACrowd/burapha_th`, `fwgpiyawudk/Burapha-TH-Syllable` (gated), `TLDRKKU/burapha` | https://www.mdpi.com/2076-3417/12/8/4083 | zbiór via Burapha Univ.; HF | obrazy klas | ✅ paper + HF mirror w wynikach |
| BEST2019 (NECTEC Thai handwritten documents) | th | handwriting-offline (strony dokumentów) | korpus skanowanych dokumentów th | research NECTEC | form (rejestracja) | via https://nlpforthai.com/tasks/ocr/ i HF `iapp/thai_handwriting_dataset` (linie z BEST2019) | — | label files | źródło dla powyższego; pełne obrazy dokumentów przez NECTEC (unverified) |
| SEACrowd/kvis_th_ocr (KVISThai OCR) ✅ | th | scene-text | korpus KVIS (Mendeley 8nr3pbdk5c) | CC BY 4.0 | open | https://huggingface.co/datasets/SEACrowd/kvis_th_ocr ; https://data.mendeley.com/datasets/8nr3pbdk5c/1 | HF | image+text | ✅ przez HF API (language:tha, cc-by-4.0) |
| Thai handwritten character corpus (Sae-Tang & Methasate 2004) | th | handwriting-offline (char) | korpus znaków th (IEEE 2004) | niejasne | niejasne (unverified) | https://ieeexplore.ieee.org/abstract/document/1412893/ | — | — | stary zbiór znaków; dostępność niejasna |
| fwgpiyawudk/thai_handwriting_trio (HF) | th | handwriting-offline | 1K–10K, ~14 GB | gated (manual) | form | https://huggingface.co/datasets/fwgpiyawudk/thai_handwriting_trio | HF po akceptacji | obrazy | ✅ przez HF API (14 GB!) — duży zbiór th, warto wnioskować o dostęp |

## 7. Wietnamski (vi)

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| HANDS-VNOnDB (TC-11) ✅ | vi | **online** (trajektorie pióra, tablet Fujitsu 120 Hz) | 1 146 akapitów, 7 296 linii, >480 000 uderzeń, >380 000 znaków, 200 pisarzy | research only | form | https://tc11.cvc.uab.es/datasets/HANDS-VNOnDB_1/ | TC-11 po rejestracji | xml trajektorie + gt | ✅ zweryfikowane (snippet TC-11); tekst z VieTreeBank; HANDS-VNOnDB2018: https://tc11.cvc.uab.es/datasets/HANDS-VNOnDB2018_1 |
| UIT-HWDB (offline z VNOnDB) | vi | handwriting-offline (word+line) | 110 745 obrazów słów + 7 273 linii | research | niejasne (kontakt z autorami) | https://arxiv.org/abs/2211.05407 ; renderer online→offline: https://github.com/VinhLoiIT/vnondb_convert | przez autorów / własny render z VNOnDB | obrazy + gt | ✅ paper; pierwszy prawdziwy offline benchmark vi |
| 5CD-AI/VietHTR-Line (HF) ✅ | vi | handwriting-offline (linie, real-world pages) | **60 247 zweryfikowanych par obraz–tekst** | CC BY-NC-ND 4.0 | form (gated manual) | https://huggingface.co/datasets/5CD-AI/VietHTR-Line | HF po akceptacji | parquet image+text | ✅ przez HF API; najlepszy współczesny zbiór linii vi |
| 5CD-AI/Viet-Handwriting-OCR + v2, Viet-Wiki-Handwriting | vi | handwriting-offline | korpusy vi (v2 większy) | niejasne | open/gated | https://huggingface.co/datasets/5CD-AI/Viet-Handwriting-OCR(-v2) ; .../Viet-Wiki-Handwriting | HF | parquet | z wyszukiwarki (5CD-AI strona główna blokowała automat) |
| HenryBui/vietnamese_handwriting_line_ocr (HF) ✅ | vi | handwriting-offline (linie) | 1K–10K, ~0.9 GB | niejasne | open | https://huggingface.co/datasets/HenryBui/vietnamese_handwriting_line_ocr | HF | parquet | ✅ przez HF API |
| manhha2502/Vietnamese_Handwriting_OCR; tazuneru/UIT-HWDB-Vietnamese-OCR ✅ | vi | handwriting-offline | 1K–10K (0.5 GB) / 100K–1M | niejasne | open | https://huggingface.co/datasets/manhha2502/Vietnamese_Handwriting_OCR ; https://huggingface.co/datasets/tazuneru/UIT-HWDB-Vietnamese-OCR | HF | parquet | ✅ przez HF API (tazuneru = mirror UIT-HWDB) |

## 8. Khmer (km), Birmański/Myanmar (my), Mongolski (mn)

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| SoyVitou/khmer-handwritten-dataset-4.2k (HF) ✅ | km | handwriting-offline (linie/słowa) | 4 200 par obraz–tekst | niejasne | open | https://huggingface.co/datasets/SoyVitou/khmer-handwritten-dataset-4.2k | HF parquet | image+text | ✅ zweryfikowane (HF viewer); mały ale prawdziwy km |
| EKYCSolutions/khmer-ocr-benchmark-dataset | km | handwriting-offline benchmark | benchmark (rozmiar unverified) | niejasne | open | https://github.com/EKYCSolutions/khmer-ocr-benchmark-dataset | GitHub | obrazy+txt | ✅ repo istnieje (z wyszukiwarki) |
| mengheang/khmer-handwritten-ocr (HF) | km | handwriting-offline | korpus km | niejasne | open | https://huggingface.co/mengheang/khmer-handwritten-ocr | HF | image+text | z wyszukiwarki |
| KhmerST / WildKhmerST | km | scene-text-wild | benchmark ACCV2024 (arxiv 2410.18277) | open | open | https://arxiv.org/abs/2410.18277 | repo z paperu | COCO-like | scene km; patrz też plik 05 |
| DatarrX/Burmese-Handwritten-Sentence-Dataset (HF) | my | handwriting-offline (zdania) | korpus zdań (3,1k pobrań) | CC BY 4.0 | open | https://huggingface.co/datasets/DatarrX/Burmese-Handwritten-Sentence-Dataset | HF | image+text | ✅ z HF API (cc-by-4.0); sentence-level my |
| AndrewMaung/Burmese-Handwritten-Sentence-Dataset | my | handwriting-offline (zdania) | korpus zdań birmańskich | open | open | https://github.com/AndrewMaung/Burmese-Handwritten-Sentence-Dataset | GitHub | obrazy+txt | bliźniaczy zbiór (unverified) |
| BHDD — Burmese Handwritten Digits | my | handwriting-offline (cyfry) | MNIST-like | open | open | https://github.com/baseresearch/BHDD ; arXiv:2603.21966 | GitHub | obrazy 28×28? | tylko cyfry my |
| aungthuhein-dev/burmese-character-dataset (HF) ✅ | my | handwriting-offline (char, 54 klasy: cyfry+znaki) | 10K–100K | CC BY-SA 4.0 | open | https://huggingface.co/datasets/aungthuhein-dev/burmese-character-dataset | HF imagefolder | ✅ przez HF API; merger 2 Kaggle (incl. `datasciencemlclub/burmesecharactersanddigit`) |
| myOCR corpus (ye-kyaw-thu) | my | OCR korpus (druk+odręczne) | korpus my | open | open | https://github.com/ye-kyaw-thu/myOCR | GitHub | obrazy+txt (unverified) | też HF `alexbeatson/burmese_ocr_data`, `chuuhtetnaing/myanmar-ocr-dataset` |
| Mongolian online handwritten dataset (Sci Rep 2022) + MOLHW ✅ | mn (cyrylica) | online (słowa) + offline render | MOLHW: zbiór słów mongolskich (Kaggle) | open | open | https://www.nature.com/articles/s41598-022-27267-8 ; PMC9807600 ; Kaggle: https://www.kaggle.com/datasets/fandaoerji/molhw-ooo | Kaggle / PMC supplementary | trajektorie / obrazy | ✅ paper istnieje (Nature Sci Rep 2022); MOLHW = Mongolian Online Handwritten Words |
| Handwritten Mongolian Cyrillic Characters Database (Kaggle) | mn | handwriting-offline (char) | baza znaków cyrylicy mongolskiej | open | open | https://www.kaggle.com/datasets/vimpigro/handwritten-mongolian-cyrillic-characters-database | Kaggle | obrazy (unverified) | char-level mn |
| Mongolian Cyrillic handwritten text recognition dataset & benchmark (2025) | mn | handwriting-offline (word/line) | nowy benchmark | niejasne | niejasne | https://www.researchgate.net/publication/384977954 (unverified) | — | — | najnowszy zbiór mn; śledzić |

## 9. Syntetyczne / generatywne supplementy (wszystkie języki Azji)

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| SynthTIGER | zh/ja/ko/ar/Indic… (multi-script) | synthetic | generowany on-the-fly | open (Apache) | open | https://arxiv.org/abs/2107.09313 ; GitHub SynthTIGER | pip + fonty | renderowane obrazy | kluczowe źródło syntetyki CJK/Indic do augmentacji |
| luuhai/handwriting-generator (CycleGAN zh+ja) | zh, ja | synthetic (stylizacja) | model + skrypty | open | open | https://github.com/luuhai/handwriting-generator | GitHub | obrazy | konwersja druku→pismo odręczne zh/ja |
| zju-zi2zi / ZC119 Handwritten-CycleGAN | zh | synthetic | — | open | open | https://github.com/Zju-George/zju-zi2zi ; https://github.com/ZC119/Handwritten-CycleGAN | GitHub | — | generacja znaków zh w stylu odręcznym (unverified) |
| koninik/awesome-handwritten-text-generation | wszystkie | lista | — | — | open | https://github.com/koninik/awesome-handwritten-text-generation | — | — | lista narzędzi syntezy pisma (RNN Graves, GAN…) |

## 10. Weryfikacja i gap-analysis

Zweryfikowane przez otwarcie strony/API (✅): SCUT-HCCDoc, SCUT-EPT (GitHub README), CASIA offline DB (nlpr.ia.ac.cn), KMNIST CODH + rois-codh/kmnist, RCTW-17, IIIT-INDIC-HW-WORDS-Hindi (ilocr dataset/18), iapp/thai_handwriting_dataset, SoyVitou khmer 4.2k, HumynLabs Korean notes, Nexdata-kr 5711, Teklia/CASIA-HWDB2-line, 5CD-AI/VietHTR-Line, SEACrowd/kvis_th_ocr, jbaudanza/korean-handwriting-strokes, HenryBui vi lines, tazuneru/UIT-HWDB, manhha2502 vi, aungthuhein-dev burmese chars, DohaScript (abstrakt arXiv), ICDAR2024 HWD (ilocr), BanglaWriting (GitHub+DOI), VNOnDB (snippet TC-11).

**Top 5 dla projektu (Asia handwriting):**
1. **SCUT-HCCDoc** — zh, 12 253 zdjęć dokumentów z kamer, 116 k linii — najbliżej naszego scenariusza wejściowego (in-the-wild camera docs).
2. **Teklia/CASIA-HWDB2-line (HF, MIT)** — 52 k linii zh, otwarty, parquet — główny trening zh line-level.
3. **IIIT-INDIC-HW-WORDS (wszystkie skrypty Indic, open zipy) + IIIT-Indic-HW-UC** — hi/bn/ta/te/… słowa + wariant camera-captured; pokrywa 4+ naszych języków naraz.
4. **KMNIST/Kuzushiji (CC BY-SA 4.0)** + **Nexdata-kr 5711** — ja (znaki) i ko (zdjęcia linii, 593 autorów) bez formularzy.
5. **iapp/thai_handwriting_dataset (13.6k linii) + 5CD-AI/VietHTR-Line (60k linii, gated)** — th i vi line-level.

**Gapy względem listy języków:**
- **ja line-level współczesne** — brak otwartego dużego zbioru (tylko znaki: KMNIST/ETL; linie: płatny Nexdata) → syntetyka + render z KMNIST.
- **ko offline duży** — Nexdata 5711 (~6k) i RanPil (dostępność niejasna); AI Hub wymaga rejestracji → syntetyka hangul (jbaudanza strokes do renderu).
- **km / my / mn** — tylko małe zbiory (4.2k km, zdania my, MOLHW online mn) → syntetyka kluczowa; KhmerST/WildKhmerST to scene.
- **zh in-the-wild** — SCUT-HCCDoc/SCUT-EPT wymagają umowy; RCTW-17 to głównie druk na scenach.
- **hi line-level** — IIIT daje słowa; DohaScript (531 autorów) obiecujący, ale dostępność danych niepotwierdzona.
- ICDAR2019 MLT / ICDAR2024 HWD / KAIST to scene-text lub rejestracja — patrz plik `05-scene-text-wild.md`.
