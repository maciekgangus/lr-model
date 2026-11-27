# 07 — Text corpora & fonts for the AUGMENTATION pipeline (rendering new text onto inpainted backgrounds)

Status: **DONE** (research 2026-11-27). Zebrane i zweryfikowane źródła korpusów tekstowych per język oraz fontów per skrypt.
Zakres języków projektu (ISO 639-1): `en pl de fr es it pt nl cs sk hu ro tr sv da fi et lt ru uk bg el zh ja ko hi th vi ar he` (+ rozszerzenia `bn ta ka hy fa ur sr lv sl hr`).

Oznaczenia: ✅ = URL otwarty/zweryfikowany 2026-11-27; (unverified) = link znaleziony w źródle, nieotwierany.

---

## Część 1 — Korpusy tekstowe (sentence-level, z etykietą języka)

### 1.1 Tabela zbiorcza

| # | Nazwa | Języki | Rozmiar | Licencja | Dostęp | URL | Download / HF id | Format | Uwagi |
|---|-------|--------|---------|----------|--------|-----|-------------------|--------|-------|
| 1 | **Tatoeba** (per-language exports) | 500+ (wszystkie 30 ✅) | ~10–12M zdań total; per język: en ~1M, pl ~200k, … (różnie) | CC-BY 2.0 FR (zdania); część CC0 ✅ | open | https://tatoeba.org/en/downloads ✅ | `https://downloads.tatoeba.org/exports/per_language/<iso639-3>/<iso3>_sentences.tsv.bz2` (+ `_base`, `_detailed`, `_in_lists` warianty; linki `<a>-<b>_links.tsv.bz2`) ✅ zweryfikowany listing | TSV.bz2: `id \t tekst` (wersja detailed: id, lang, text, username, date…) | **Najlepsze źródło krótkich, naturalnych zdań** — dokładnie to, czego potrzebujemy do renderowania. ISO 639-3 diry: eng, pol, deu, fra, spa, ita, por, nld, ces, slk, hun, ron, tur, swe, dan, fin, est, lit, rus, ukr, bul, ell, cmn, jpn, kor, hin, tha, vie, ara, heb |
| 2 | **Helsinki-NLP/tatoeba** (HF) | 75+ par językowych (wszystkie 30 ✅) | ~kilka M par | CC-BY (per OPUS/Tatoeba) | open, ungated ✅ | https://huggingface.co/datasets/Helsinki-NLP/tatoeba ✅ | `load_dataset("Helsinki-NLP/tatoeba", "pl-en")` | parquet, pary zdań | Wygodniejszy dostęp przez `datasets` niż TSV z download.tatoeba.org |
| 3 | **sentence-transformers/parallel-sentences-*** (kolekcja HF) | 50+ języków, źródła: Tatoeba, WikiMatrix, OpenSubtitles, TED ✅ | różne (M par) | wg źródła (CC-BY / CC0) | open ✅ | https://huggingface.co/collections/sentence-transformers/parallel-sentences-datasets ✅ | np. `sentence-transformers/parallel-sentences-tatoeba`, `-wikimatrix`, `-opensubtitles` | parquet: `translation: {en, pl, …}` | Gotowe, oczyszczone zdania równoległe — idealne do losowania fraz w danym języku |
| 4 | **UDHR in Unicode** | 464+ języków/dialektów (wszystkie 30 ✅) | ~70 artykułów × 464 języki ≈ 30k zdań | „no copyright restrictions” wg OHCHR; domena publiczna de facto ✅ | open | ⚠️ unicode.org/udhr/ **przestało hostować dane od I 2024** — teraz link do UN/OHCHR ✅; lustro: http://research.ics.aalto.fi/cog/data/udhr/ ✅ | HF: `community-datasets/udhr` (464+ języków, tekst + lang, ungated) ✅ | txt / parquet (`text`, `lang` ISO 639-3) | Krótki, oficjalny, równoległy tekst — świetny „seed” dla każdego języka; mały (do augmentacji jako suplement, nie główne źródło) |
| 5 | **FLORES-200** (Meta) | 204 kombinacje język–skrypt (wszystkie 30 ✅) | 3001 zdań × 204 języki (dev 997 / devtest 1012 / test ukryty), ~21 słów/zdanie | CC BY-SA 4.0 ✅ (wg README) | open, **gated=auto** (akceptacja licencji na HF) ✅ | https://huggingface.co/datasets/facebook/flores ✅ | `load_dataset("facebook/flores", "all")` lub np. `pol_Latn`; mirror: `Muennighoff/flores200` | parquet, pola `id`, `sentence`, `url` | Wysokiej jakości profesjonalne tłumaczenia 842 artykułów — naturalne, dłuższe zdania; dobre jako „trudniejsze” frazy |
| 6 | **NLLB-Seed** (Meta) | 39 języków (subset naszych 30) | ~6000 zdań w 39 językach | CC BY-NC 4.0 (do badań) | open | https://github.com/facebookresearch/flores/tree/main/nllb_seed ✅ | pliki w repo `flores/nllb_seed/` | TSV per język | Zdania wzięte z „List of articles every Wikipedia should have” — tematycznie zróżnicowane |
| 7 | **Leipzig Corpora Collection** (sentences) | 250+ języków (wszystkie 30 ✅) | korpusy „sentences”: 1M / 3M / 10M zdań na język (np. eng_news_2023 = 78,5M zdań / 1,68B tokenów; pełny korpus) ✅ | open do badań/nauki (regulamin LCC; część korpusów CC-BY) | open | https://corpora.uni-leipzig.de/en ✅ (nowy portal `corpora.wortschatz-leipzig.de`) | strona korpusu → „Download parts of this corpus” (pliki `<corpusId>_<N>-sentences.tar.gz`, np. `eng_news_2023_1M-sentences.tar.gz`); skrypty: gist derlin/917a64e6 (unverified); HF mirror: `imvladikon/leipzig_corpora_collection` ✅ | tar.gz → pliki tekstowe, 1 zdanie/linia | **Najlepsze źródło dużej liczby naturalnych zdań newsowych per język**; losowe zdania = idealne frazy do renderu. Źródła: news, web, Wikipedia (zależnie od korpusu, np. `pol_news_2023`, `pol_web_2020`) |
| 8 | **OSCAR-2301** (bigscience, z Common Crawl) | 151 języków (wszystkie 30 ✅) | >1T tokenów total, ~7TB tekstu | **CC0-1.0** ✅ (tag HF) | open, **gated=manual** ✅ | https://huggingface.co/datasets/oscar-corpus/OSCAR-2301 ✅ | `load_dataset("oscar-corpus/OSCAR-2301", "pl")`; wersje: OSCAR-2201, OSCAR-2109, `oscar-corpus/oscar` | parquet per język, dokumenty (akapit ≠ zdanie — trzeba dzielić) | Webowy, „brudny” tekst — dobry do dłuższych fragmentów i słownictwa; nieidealny na krótkie frazy (hałaśliwy) |
| 9 | **CC-100** (Meta/Facebook, CCNet) | 100+ języków (prawie wszystkie 30) | ~2–300 GB na język (razem ~2,5T tokenów? wg karty: 10M–100M+ dokumentów) | ODC-BY 1.0 (data.statmt.org/cc-100); karta HF: „unknown” | open, ungated ✅ | https://data.statmt.org/cc-100/ ✅ + HF `statmt/cc100` ✅ | `load_dataset("statmt/cc100", "pl")`; bezpośrednio: `https://data.statmt.org/cc-100/xl/…` (monolingual, z Common Crawl) | txt / parquet per język | Wysokiej jakości wyczyszczony crawl (lepszy niż surowy CC) — dobry na dłuższe teksty |
| 10 | **mC4** (multilingual C4, Google) | 101 języków (wszystkie 30 ✅) | 6,6B stron, **6,3T tokenów**, ~27TB | ODC-BY 1.0 (dziedziczone z Common Crawl) | open | https://huggingface.co/datasets/google/mC4 (zablokowany dla automatów; mirror `izumi-lab/mc4-ja` pokazuje tag `license:odc-by`) | `load_dataset("google/mC4", "pl")`; TFDS `c4/multilingual` | JSON/parquet per język, dokumenty webowe | Duży, ale „surowy” crawl — używać po filtracji jakości (fastText langID + długość) |
| 11 | **MADLAD-400** (Google, audited) | 419 języków (wszystkie 30 ✅) | >1T tokenów, dokumenty z CC (wszystkie snapshoty do VIII 2022) | **ODC-BY** ✅ (tag HF), ungated ✅ | open | https://huggingface.co/datasets/allenai/MADLAD-400 ✅ | `load_dataset("allenai/MADLAD-400", languages=["pol"], split="clean")` (splity: clean / noisy / all) | parquet, dokumenty + lang | **„Clean” split = najlepsza jakość** spośród crawlów; dokument-level (nie zdania) |
| 12 | **CulturaX** (U Oregon, cleaned CC) | 42 języki (wszystkie 30 ✅) | ~6T tokenów | Apache-2.0 (`IKMLab-team/CulturaX`); oryginał `uonlp/CulturaX` gated=auto | open | https://huggingface.co/datasets/uonlp/CulturaX ✅ / `IKMLab-team/CulturaX` ✅ | `load_dataset("uonlp/CulturaX", "pl")` | parquet, dokumenty | Starannie wyczyszczony crawl (deduplikacja, filtry jakości) — dobry suplement |
| 13 | **Common Crawl** (surowe) | wszystkie (langID przez fastText/CLD) | ~3–4 mld stron na crawl (CC-MAIN-2024-10 etc.) | free & open, bez wymogu atribucji (Terms of Use III 2024) ✅ | open | https://data.commoncrawl.org/ ✅, https://commoncrawl.org/terms-of-use/ ✅ | WARC/WAT/WET: `https://data.commoncrawl.org/crawl-data/CC-MAIN-2024-10/…` (indeksy `collinfo.json`, `cc-index-table`); narzędzia: `commoncrawl/cc-downloader` (GitHub) ✅ | WARC (HTML), WET (sam tekst), WAT | Do samodzielnego miningu zdań; WET = płaski tekst z metadanymi URL i wykrytym językiem |
| 14 | **Wikipedia** (dumps + HF) | 300+ języków (wszystkie 30 ✅) | en 6,4M artykułów; razem ~60M+ artykułów (dump 20231101) | CC BY-SA 3.0 + GFDL ✅ (tag HF) | open, ungated ✅ | https://dumps.wikimedia.org/<lang>wiki/latest/ ; HF: https://huggingface.co/datasets/wikimedia/wikipedia ✅ | `load_dataset("wikimedia/wikipedia", "20231101.pl")`; dumps: `…/pages-articles-multistream.xml.bz2` | XML bz2 (dumpy) / parquet (`text`, `title`, `url`) | Naturalne, encyklopedyczne zdania; dobre jako „średnie” frazy; dłuższe akapity do cięcia na zdania |
| 15 | **WikiMatrix** (parallel sentences z Wikipedii) | 85–96 języków, 1620 par (wszystkie pary naszych 30 ✅) | 135M zdań równoległych | darmowe (LASER task); treść Wikipedii CC BY-SA | open | https://github.com/facebookresearch/LASER/tree/master/tasks/WikiMatrix ✅ (pobieranie) | HF: `Tyler/wikimatrix_collapsed` ✅, `sentence-transformers/parallel-sentences-wikimatrix` ✅ | TSV: zdanie A, zdanie B, score | Zdania równoległe minowane z Wikipedii — b. dobre jako frazy do renderu (krótkość + naturalność) |
| 16 | **CCMatrix** (parallel z Common Crawl) | 94 języki | 1,4B zdań równoległych | darmowe (CC BY 4.0 wg projektu; sprawdź) | open | https://github.com/facebookresearch/LASER/tree/master/tasks/CCMatrix ; HF: `yhavinga/ccmatrix` ✅ | `load_dataset("yhavinga/ccmatrix", "en-pl")` | parquet/TSV | Zdania z crawla — gorsza jakość niż WikiMatrix, ale więcej danych |
| 17 | **OpenSubtitles v2018** (OPUS) | 62 języki (wszystkie 30 oprócz może kilku ✅) | 3,35 mld fragmentów zdań, 22,1G tokenów, 3,7M plików bitext | darmowe (OPUS; cytowanie Lison & Tiedemann 2016) | open | https://opus.nlpl.eu/OpenSubtitles-v2018.php ✅ | HF: `open_subtitles`, `Helsinki-NLP/open_subtitles`, `sentence-transformers/parallel-sentences-opensubtitles` ✅ | XML/TMX bitext | **Mówiony, potoczysty język** — bardzo naturalne krótkie frazy (idealne na szyldy/notatki!) |
| 18 | **TED2020** (OPUS) | 100+ języków (wszystkie 30 ✅) | ~4000 talków, tłumaczenia na 100+ języków | darmowe (OPUS) | open | https://opus.nlpl.eu/TED2020 ✅ | HF: `ted_multi_translate` (TFDS); `sentence-transformers/parallel-sentences-ted` | bitext TSV/parquet | Mówione zdania TED — naturalne, pojedyncze frazy |
| 19 | **Dolma** (AI2) | głównie en (+ kod, ~11 źródeł) | 3T tokenów | ODC-BY ✅, ungated ✅ | open | https://huggingface.co/datasets/allenai/dolma ✅ | `load_dataset("allenai/dolma")` | parquet (OLMo format) | En-heavy — dla innych języków z naszej listy nieprzydatny; wymieniony jako „pretraining corpus” |
| 20 | **Falcon RefinedWeb** (TII) | en | 1T tokenów (~650GB) | Apache-2.0? (sprawdź kartę) | open ✅ | https://huggingface.co/datasets/tiiuae/falcon-refinedweb ✅ | `load_dataset("tiiuae/falcon-refinedweb")` | parquet | Tylko angielski |
| 21 | **The Pile** | głównie en (22 podzbiory: CC, Wikipedia, books, arXiv, GitHub…) | 825 GB | mieszane (per podzbiór) | open | https://pile-of-law… / HF `monotonic/pile` (defunct-datasets/the_pile_books3 ✅) | `load_dataset("monotonic/pile")` | JSONL | En-heavy; podzbiór „Pile-CC” = crawl |
| 22 | „Minerva” | — | — | — | — | — | — | ⚠️ **Nie znaleziono kanonicznego wielojęzykowego korpusu „Minerva”** — `sapienzanlp/Minerva-*` na HF to rodzina włoskich LLM, nie korpus. Prawdopodobnie chodziło o korpus pretreningowy LLM → praktyczne zamienniki: OSCAR / mC4 / CC-100 / MADLAD-400 / Dolma (powyżej) |

### 1.2 Pokrycie naszych 30 języków — rekomendowany „stack” per język

Dla każdego z 30 języków dostępne są **wszystkie** poniższe źródła (sprawdzone: Tatoeba/UDHR/FLORES-200/OSCAR/mC4/MADLAD-400/CulturaX/Leipzig/Wikipedia obejmują pełną listę; OpenSubtitles/TED2020/WikiMatrix prawie pełną):

| ISO-1 | ISO-3 (Tatoeba/Leipzig/HF) | Krótke naturalne zdania (render!) | Dłuższe teksty |
|-------|------------------------------|-------------------------------------|----------------|
| en | eng | Tatoeba, OpenSubtitles, TED2020 | Leipzig eng_news_2023, OSCAR en, mC4 en, Wiki |
| pl | pol | Tatoeba pol, OpenSubtitles pl, WikiMatrix | Leipzig pol_news_2023, OSCAR-2301 pl, MADLAD clean |
| de | deu | Tatoeba deu, TED2020 | Leipzig deu_news_2023 (33M zdań), CC-100 de |
| fr | fra | Tatoeba fra, OpenSubtitles | Leipzig fra_news_2023, OSCAR fr |
| es | spa | Tatoeba spa, OpenSubtitles | Leipzig spa_news_2023, OSCAR es |
| it | ita | Tatoeba ita, OpenSubtitles | Leipzig ita_news_2023, OSCAR it |
| pt | por | Tatoeba por, OpenSubtitles | Leipzig por_news_2023, OSCAR pt |
| nl | nld | Tatoeba nld, OpenSubtitles | Leipzig nld_news_2023, OSCAR nl |
| cs | ces | Tatoeba ces, OpenSubtitles | Leipzig ces_news_2023, CC-100 cs |
| sk | slk | Tatoeba slk, OpenSubtitles | Leipzig slk_news_2023, OSCAR sk |
| hu | hun | Tatoeba hun, OpenSubtitles | Leipzig hun_news_2023, CC-100 hu |
| ro | ron | Tatoeba ron, OpenSubtitles | Leipzig ron_news_2023, OSCAR ro |
| tr | tur | Tatoeba tur, OpenSubtitles | Leipzig tur_news_2023, CC-100 tr |
| sv | swe | Tatoeba swe, OpenSubtitles | Leipzig swe_news_2023, OSCAR sv |
| da | dan | Tatoeba dan, OpenSubtitles | Leipzig dan_news_2023, OSCAR da |
| fi | fin | Tatoeba fin, OpenSubtitles | Leipzig fin_news_2023, CC-100 fi |
| et | est | Tatoeba est, OpenSubtitles | Leipzig est_news_2023, OSCAR et |
| lt | lit | Tatoeba lit, OpenSubtitles | Leipzig lit_news_2023, OSCAR lt |
| ru | rus | Tatoeba rus, OpenSubtitles | Leipzig rus_news_2023, CC-100 ru, OSCAR ru |
| uk | ukr | Tatoeba ukr, OpenSubtitles | Leipzig ukr_news_2023, CC-100 uk, OSCAR uk |
| bg | bul | Tatoeba bul, OpenSubtitles | Leipzig bul_news_2023, CC-100 bg |
| el | ell | Tatoeba ell, OpenSubtitles | Leipzig ell_news_2023, CC-100 el |
| zh | cmn (zho) | Tatoeba cmn, UDHR, FLORES zho_Hans | Leipzig cmn_news_2023, OSCAR zh, Wiki 20231101.zh |
| ja | jpn | Tatoeba jpn, UDHR, FLORES jpn | Leipzig jpn_news_2023, mC4 ja (`izumi-lab/mc4-ja` ✅), OSCAR ja |
| ko | kor | Tatoeba kor, UDHR, FLORES kor | Leipzig kor_news_2023, OSCAR ko, Wiki ko |
| hi | hin | Tatoeba hin, UDHR, FLORES hin | Leipzig hin_news_2023, CC-100 hi, OSCAR hi |
| th | tha | Tatoeba tha, UDHR, FLORES tha | Leipzig tha_news_2023, mC4 th, OSCAR th |
| vi | vie | Tatoeba vie, OpenSubtitles, FLORES vie | Leipzig vie_news_2023, CC-100 vi, OSCAR vi |
| ar | ara | Tatoeba ara, UDHR, FLORES arb_Latn? (arb_Arab) | Leipzig ara_news_2023, CC-100 ar, OSCAR ar |
| he | heb | Tatoeba heb, UDHR, FLORES heb_Hebr | Leipzig heb_news_2023, CC-100 he, OSCAR he |

**Rekomendowany przepis (pipeline augmentacji):**
1. **Frazy krótkie (szyldy, notatki, 3–12 słów):** Tatoeba per-language TSV (lub `sentence-transformers/parallel-sentences-tatoeba`) + OpenSubtitles + TED2020 → filtrować długość 3–15 słów, bez cyfr/URL, unikalne.
2. **Frazy „urzędowe/oficjalne”:** UDHR (`community-datasets/udhr`) + FLORES-200 (`facebook/flores`).
3. **Frazy newsowe/dłuższe (bilbordy, akapity):** Leipzig `<lang>_news_2023_1M-sentences.tar.gz` + WikiMatrix/Wikipedia (`wikimedia/wikipedia`, `20231101.<lang>`).
4. **Duże wolumeny (rzadkie języki, oversampling):** OSCAR-2301 / MADLAD-400 `clean` / CC-100 / mC4 per język + własny podział na zdania (nltk/spacy/pysbd) i filtracja jakości.
5. **Format docelowy:** `sentences.jsonl` per język: `{lang, text, src, len}` — ładowany raz do pamięci, losowanie frazy O(1).

---

## Część 2 — Fonty do renderowania (handwriting / display per skrypt)

### 2.1 Skąd pobierać (zweryfikowane ścieżki)

| Źródło | URL / pattern | Format | Licencja | Uwagi |
|--------|---------------|--------|----------|-------|
| **google/fonts (GitHub)** — kanoniczne źródło | `https://github.com/google/fonts` ✅; plik: `https://raw.githubusercontent.com/google/fonts/main/ofl/<rodzina>/<Plik>.ttf` (zmienne: `Caveat%5Bwght%5D.ttf`); licencja w `ofl/<rodzina>/OFL.txt` ✅ | TTF / OTF (variable TTF) | **SIL OFL 1.1** (prawie wszystkie; są wyjątki — patrz OFL.txt per rodzina) | Najlepsze do pobrania **TTF** (PIL/FreeType nie czyta WOFF2 — patrz 2.4). Sprawdzone katalogi `ofl/`: caveat, mashanzheng, zhimangxing, liujianmaocao, longcang, kleeone, yujisyuku, yomogi, kiwimaru, nanumpen, nanumbrushscript, gaegu, himelody, singleday, yeonsung, jua, gamjaflower, arefruqaa, amiri, harmattan, lalezar, rakkas, scheherazadenew, charmonman, pattaya, koho, mitr, kalam, yatraone, amatica, karantina, secularone, rubik, notosanshebrew, notorashihebrew, notonastaliqurdu, notosansdevanagari, srisakdi, sriracha, zcoolkuaile, zcoolxiaowei, tirodevanagarihindi, marckscript, badscript, neucha, pacifico, patrickhand, shadowsintolight, gloriahallelujah, architectsdaughter, indieflower, gochihand, sacramento ✅ |
| **fonts.google.com — download zip** | `https://fonts.google.com/download?family=Caveat` (zip ze wszystkimi wariantami; łączenie wielu: `?family=Caveat|Kalam`) | TTF (zip) | OFL | Endpoint działa w przeglądarce; z automatu może zwrócić binarny zip (curl z UA) |
| **Google Fonts CSS API → woff2** | `https://fonts.googleapis.com/css2?family=Caveat:wght@400..700&display=swap` (z UA przeglądarki) → URL-e `https://fonts.gstatic.com/s/caveat/…woff2` (per subset: latin, latin-ext, cyrillic, greek, vietnamese, arabic, hebrew, devanagari, thai, japanese, korean, chinese-simplified…) ✅ | WOFF2 | OFL | Wygodne do web; **do PIL trzeba TTF** → patrz github raw / gwfh |
| **google-webfonts-helper (gwfh)** | `https://gwfh.mranftl.com/api/fonts/<id>?subsets=latin,latin-ext` → zip z **ttf/woff/woff2/eot/svg** + CSS ✅; kod: `github.com/majodev/google-webfonts-helper` ✅ | ttf/woff/woff2 | OFL | Najwygodniejszy bulk-download TTF per subset (na maszynę treningową) |
| **Noto (googlefonts/noto-fonts)** | `https://github.com/googlefonts/noto-fonts` (ttf hinted per skrypt: `ofl/notosansdevanagari/`, `ofl/notosanshebrew/`, `ofl/notonastaliqurdu/`, `ofl/notosansthai/`, `ofl/notosansarabic/`, `ofl/notosansjp/…` itd.) | TTF (hinted, duże — CJK 5–20 MB) | OFL | Fallback „printowy” gdy brak handwritingowego; Noto Sans JP/KR/SC/TC |
| **Developer API (lista fontów + subsety)** | `https://www.googleapis.com/webfonts/v1/webfonts?key=…` — zwraca `subsets` per rodzina ✅ | JSON | — | Do automatycznego sprawdzania, czy font obsługuje dany skrypt/subset (np. `vietnamese`, `cyrillic`, `greek`) |

### 2.2 Fonty per skrypt — pula do renderu

Konwencja: `id na Google Fonts` → ścieżka w `google/fonts` (`ofl/<id>/`). Wszystkie poniżej: **OFL 1.1**, pliki **TTF** (niektóre variable, np. `[wght]` = płynna grubość — darmowa wariancja „grubości długopisu”).

| Skrypt | Fonty handwritingowe / kaligraficzne (do renderu „odręcznego”) | Fonty „display/print” (szyldy, plakaty) | Uwagi |
|--------|------------------------------------------------------------------|------------------------------------------|-------|
| **Latin** (en pl de fr es it pt nl cs sk hu ro tr sv da fi et lt + **vi**) | Caveat (latin, latin-ext, cyrillic, greek, **vietnamese** — b. wszechstronny), Kalam (latin+devanagari), Patrick Hand, Architects Daughter, Shadows Into Light, Indie Flower, Gloria Hallelujah, Gochi Hand, Sacramento, La Belle Aurore, Amatic SC, Marck Script, Bad Script, Neucha, Pacifico, Yellowtail, Dancing Script, Caveat Brush | Roboto, Oswald, Bebas Neue, Montserrat, Bungee, Press Start 2P | Dla **vi** wystarczą fonty z subsetem `vietnamese` (Caveat, Be Vietnam Pro, Oswald mają) |
| **Cyrillic** (ru uk bg) | Caveat [wght], Marck Script, Bad Script, Neucha, Amatic SC, Pacifico, **Rubik** (cyrillic, display-ish) | Noto Sans/Serif Cyrillic, Roboto, Montserrat (cyrillic) | Caveat/Marck Script/Bad Script/Neucha mają pełny cyrillic subset ✅ |
| **Greek** (el) | Caveat (greek subset ✅) | Noto Sans/Serif Greek, Roboto (greek) | Mało „odręcznych” greckich na GF — Caveat + przekształcenia (slant/weight) |
| **Arabic** (ar) | **Aref Ruqaa** [wght] (ruqaa = odręczny), **Harmattan** (naskh „pisany”), **Amiri** (klasyczny naskh, kaligraficzny), **Noto Nastaliq Urdu** [wght] (nastaliq = kursywa), Gulzar (nastaliq) | Rakkas, Lalezar, Katibeh, Marhey, Reem Kufi, Scheherazade New, Noto Naskh/Kufi Arabic, Cairo, Tajawal, Almarai | **Konieczne raqm/HarfBuzz** (shaping + RTL) — patrz 2.4; nastaliq/ruqaa = „kursywa arabska” |
| **Hebrew** (he) | **Playpen Sans Hebrew** (odręczny, „zeszytowy”, na GF ✅), **Noto Rashi Hebrew** (półkursywa), Gveret Levin (szkolna kursywa — poza GF, licencja do sprawdzenia, unverified) | Secular One, Suez One, Karantina, Alef, Assistant, Heebo, Rubik (hebrew), Frank Ruhl Libre, Noto Sans/Serif Hebrew, Amatica SC (głównie latin) | RTL — jak arabic, shaping przez raqm |
| **Devanagari** (hi + rozszerzenia bn ta) | **Kalam** (latin + devanagari ✅ — jedyny prawdziwie „odręczny” na GF), Yatra One (display), Rozha One (display, wysoki kontrast) | Tiro Devanagari Hindi/Sanskrit, Noto Sans/Serif Devanagari, Mukta, Hind | shaping złożony (ligatury, „reph”) — raqm/HarfBuzz obowiązkowe |
| **Thai** (th) | **Charmonman**, **Srisakdi**, **Sriracha** (pędzelkowy), Pattaya (skryptowy) | KoHo, Mitr, Kanit, Prompt, Noto Sans Thai | Thai = znaki nad/pod linią — raqm; bez shapingu tekst się „rozjeżdża” |
| **Vietnamese** (vi) | Caveat (vietnamese ✅), Patrick Hand? (sprawdź subset), Be Vietnam Pro (print) | Oswald, Roboto, Montserrat (vietnamese ✅) | latin-ext + vietnamese subset |
| **Chinese SC** (zh) | **Ma Shan Zheng** (pędzel, najpopularniejszy ✅), **Zhi Mang Xing**, **Liu Jian Mao Cao** (kursywa), **Long Cang**, ZCOOL KuaiLe / XiaoWei / QingKe HuangYou (display) | Noto Sans/Serif SC | Pliki 5–15 MB (pełny GB18030); render wolniejszy; brak shapingu (każdy znak osobno) |
| **Japanese** (ja) | **Yomogi**, **Kiwi Maru**, **Klee One** (ołówek), **Yuji Syuku / Yuji Mai / Yuji Boku** (kaligrafia shūji), Zen Kurenaido, Kaisei Decol, Hina Mincho, Reggae One, RocknRoll One, Potta One, DotGothic16 | Noto Sans/Serif JP | jak zh — duże pliki, brak shapingu |
| **Korean** (ko) | **Nanum Pen Script**, **Nanum Brush Script**, **Gaegu**, **Hi Melody**, **Single Day**, **Yeon Sung**, **Jua**, **Gamja Flower**, Gugi, East Sea Dokdo | Noto Sans/Serif KR, Black Han Sans, Gowun Dodum/Batang | Hangul składa się sylabicznie — działa bez raqm, ale harfbuzz daje lepsze kerningi; patrz googlefonts.github.io/korean ✅ |

### 2.3 Zestaw startowy (rekomendacja do `augment/fonts/`)

- **Latin+vi+cyrillic+greek:** Caveat[wght], Marck Script, Bad Script, Neucha, Amatic SC, Kalam, Patrick Hand, Architects Daughter, Pacifico, Dancing Script (10 fontów, wszystkie z latin-ext; Caveat = vietnamese).
- **Arabic:** Aref Ruqaa[wght], Harmattan, Amiri, Noto Nastaliq Urdu[wght], Rakkas, Lalezar (6).
- **Hebrew:** Playpen Sans Hebrew, Noto Rashi Hebrew, Secular One, Karantina, Rubik (5).
- **Devanagari:** Kalam, Yatra One, Rozha One, Tiro Devanagari Hindi (4).
- **Thai:** Charmonman, Srisakdi, Sriracha, Pattaya, KoHo (5).
- **zh:** Ma Shan Zheng, Zhi Mang Xing, Liu Jian Mao Cao, Long Cang (4).
- **ja:** Yomogi, Kiwi Maru, Klee One, Yuji Syuku (4).
- **ko:** Nanum Pen Script, Nanum Brush Script, Gaegu, Hi Melody, Single Day, Yeon Sung (6).
- **Fallback print (wszystkie skrypty):** Noto Sans <script> (Arabic, Hebrew, Devanagari, Thai, JP, KR, SC, Cyrillic, Greek, Latin).
- Razem ~40 plików TTF, ~150–400 MB (CJK dominują). Pobrać przez `raw.githubusercontent.com/google/fonts/main/ofl/...` lub gwfh (z subsetem = mniejsze pliki CJK? — niestety subsetting CJK przez gwfh działa, ale glyph coverage traci; lepiej pełne TTF z GitHub).

### 2.4 Renderowanie w pipeline (PIL/FreeType — fakty techniczne)

- **PIL/FreeType renderuje TTF i OTF** ✅ (`ImageFont.truetype(path, size)`); **nie renderuje WOFF/WOFF2** → pobierać TTF z GitHub/gwfh albo konwertować: `fonttools ttLib.woff2 decompress` (wymaga `brotli`).
- **Zmienne fonty** (`[wght]`): `ImageFont.truetype(..., variation_set=(…))`? — w Pillow: `font.set_variation_by_axes([700])` ✅ → darmowa wariancja grubości linii (symulacja nacisku długopisu).
- **Skrypty złożone (arabic, hebrew, devanagari, thai) wymagają libraqm** w Pillow (HarfBuzz+FriBiDi): bez tego brak shapingu (arabskie litery niełączące się) i błędny RTL. Sprawdzenie: `PIL.features.check("raqm")`. Alternatywy: `uharfbuzz` (shaping → glyphy → FreeType ręcznie; patrz `anthonychkwn/thai-text-render` dla Thai ✅), lub `ImageFont.Layout.RAQM` przy `draw.text(..., direction="rtl", features=[…])`.
- CJK nie wymaga shapingu, ale fonty są duże i render wolniejszy — cache'ować wyrenderowane linie.
- **Transformacje „odręczności” po renderze:** affine shear (pochylenie ~ N(0, 0.08)), losowa grubość przez `set_variation_by_axes`, rozmycie Gaussa σ∈[0,0.8] + „bleed” atramentu (dilate kanału alfa), szum, JPEG.

---

## Część 3 — Modele font→handwriting (style transfer / generacja pisma)

| Model | Co robi | Repo | Uwagi |
|-------|---------|------|-------|
| **HiGAN** (Gan & Wang, AAAI 2021) | Handwriting imitation GAN — dowolna długość tekstu + styl z referencji | https://github.com/ganji15/HiGAN ✅ | PyTorch; trenowany na IAM (EN) |
| **HiGAN+** (ACM TOG 2022) | HiGAN z disentangled style — kontrola cech stylu | https://github.com/ganji15/HiGANplus ✅ |jw. |
| **ScrabbleGAN** (Fogel et al., CVPR 2020) | Semi-supervised varying-length handwritten text generation | https://github.com/amzn/convolutional-handwriting-gan ✅ (oficjalny), `sberbank-ai/ScrabbleGAN`, `Nikolai10/scrabble-gan` | Potrzebuje IAM/RIMES; checkpointy EN/FR |
| **GANwriting** (Kong et al., ECCV 2020) | Word-level, styl z obrazka referencyjnego + content z tekstu | https://github.com/omni-us/research-GANwriting ✅ | EN/FR, word-level |
| **HWT — Handwriting Transformers** (Bhunia et al., ICCV 2021) | Transformer style-content, line-level | https://github.com/ankanbhunia/Handwriting-Transformers ✅ (+ demo ankanbhunia.github.io/Handwriting-Transformers) | Colab demo; EN (IAM/CVL) |
| **handwriting-synthesis** (RNN, Graves 2013) | Sekwencja→stroke'y (x,y,pen-up), najprostszy klasyk | https://github.com/sjvasquez/handwriting-synthesis ✅ | Generuje **wektorowe ścieżki** — można renderować dowolnym „piórem” i kolorem; działa dla dowolnego alfabetu po przekonwertowaniu danych (EN domyślnie) |
| **GAN-handwriting-styler** | Stylizacja fontu → pismo odręczne (z PLAN.md) | https://github.com/jeina7/GAN-handwriting-styler (unverified) | |
| **One-DM** (ECCV 2024) | One-shot diffusion mimicker — 1 obraz referencyjny = styl | https://github.com/dailenson/One-DM ✅ | Najnowszy; diffusion (wolniejszy) |
| **AnyText / AnyText2** | Diffusion do renderowania **wielojęzykowego tekstu w scenie**; przyjmuje własny TTF (`font/`), dataset AnyWord-3M | https://github.com/tyxsspa/AnyText ✅, https://github.com/tyxsspa/anytext2 ✅ | Świetne jako źródło in-the-wild (uzupełnienie), mniej kontroli języka; AnyText2 = edycja + atrybuty |
| **Lista przeglądowa HTG** | 30+ prac handwritten text generation | https://github.com/koninik/awesome-handwritten-text-generation ✅ | |

**Wniosek dla nas:** ww. modele są trenowane głównie na **IAM/CVL/RIMES (łacina)** — dla naszych 30 języków **nie** mamy gotowych modeli per skrypt. Praktyczna ścieżka: **font handwritingowy + wariacje (weight/slant/blur) + opcjonalnie fine-tuning HiGAN/One-DM na własnych danych (IAM + CVL + nasze syntetyki)**. AnyText2 przydaje się jako suplement danych in-the-wild.

---

## 3.4 Podsumowanie rekomendacji

1. **Korpusy:** Tatoeba per-language (krótkie frazy, wszystkie 30 języków, CC-BY) + OpenSubtitles/TED2020 (mówione) + UDHR + FLORES-200 (oficjalne) + Leipzig 1M sentences (newsowe) + WikiMatrix/Wikipedia (średnie) + OSCAR-2301/MADLAD-400-clean (duże wolumeny). Wszystko → `sentences.jsonl {lang, text, src, len}`.
2. **Fonty:** ~40 TTF z `google/fonts` (OFL), po ~5–10 na skrypt (tabele 2.2–2.3); pobrać raw z GitHub lub przez gwfh; trzymać TTF (nie woff2) dla PIL.
3. **Render:** Pillow + **libraqm** (arabic/hebrew/devanagari/thai) lub uharfbuzz; variable fonts → wariancja grubości; post: shear, blur/bleed, szum, JPEG.
4. **Modele HTG:** HiGAN+/ScrabbleGAN/HWT/One-DM jako opcja „premium” (EN na start), AnyText2 jako suplement scen.

*Źródła weryfikowane 2026-11-27 przez otwarcie URL-i (HF API, downloads.tatoeba.org, unicode.org, corpora.uni-leipzig.de, opus.nlpl.eu, data.commoncrawl.org, github.com/google/fonts, raw.githubusercontent.com) oraz wyszukiwarkę (Brave). Pozycje z „(unverified)” nie były otwierane.*
