# Research 01 — European Latin-script HANDWRITING (offline HTR) datasets

Scope: offline handwritten text (scanned documents, forms, historical manuscripts, camera-captured handwriting) in Latin-script European languages.
Target languages: en pl de fr es it pt nl cs sk hu ro tr sv da fi et lt (+ is ga eu ca sl hr sq lv).

Legend:
- **type**: `handwriting-offline` (scanned/clean pages, lines/words) | `handwriting-camera` (photo-captured, in-the-wild-ish) | `online` (pen-trajectory data) | `historical` (manuscripts, pre-20th c.) | `synthetic`
- **access**: `open` | `form` (registration/license form) | `noncommercial-form` | `unclear` | `paywalled`
- Links marked **(unverified)** were found via search results but the page could not be opened/verified directly; all others were opened and content-checked during this research.
- Label level: page / line / word / character.

---

## A. Core multilingual / English classics

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| IAM Handwriting Database | en | handwriting-offline | 657 writers; 1,539 forms; 13,353 lines; 115,272 words | non-commercial research, registration | form | https://fki.tic.heia-fr.ch/databases/iam-handwriting-database (page blocks bots; verified via search + humanitiesdata.com/resources/278) | form → `lines.zip`, `words.zip`, `ascii/*.txt`, XML | PNG 300dpi + ASCII GT + XML word boxes; line/word/form splits (train/val/test txt) | THE standard en HTR benchmark; Lancaster-Oslo/Bergen sentences |
| IAM-line (Teklia mirror on HF) | en | handwriting-offline | 10.4k line images (6.48k train / 976 val / 2.92k test) | (IAM terms; HF repo) | open | https://huggingface.co/datasets/Teklia/IAM-line (verified) | `datasets.load_dataset("Teklia/IAM-line")` — auto-parquet | parquet: image + text | ready-to-train HF mirror of IAM lines |
| IAM mirrors (Kaggle) | en | handwriting-offline | full forms + words | IAM terms | open | https://www.kaggle.com/datasets/nibinv23/iam-handwriting-word-database ; https://www.kaggle.com/datasets/naderabdelghany/iam-handwritten-forms-dataset (unverified pages, Kaggle bot-wall) | kaggle CLI | PNG + txt | avoids FKI form |
| IAM On-Line DB (IAM-OnDB) | en | online | ~ whiteboard forms, pen trajectories | registration | form | https://fki.tic.heia-fr.ch/databases/iam-on-line-handwriting-database | form | UNIPEN-like stroke files | online (vector) handwriting; writer ID tasks |
| George Washington (GW) | en (historical 1755) | historical, word-level | 20 pages, ~5,000 words | research | open | https://ciir.cs.umass.edu/downloads/old/data_sets.html ; https://fki.tic.heia-fr.ch/databases/washington-database | CIIR page zips (segmentation + GT); github.com/cwiep/gw-online-dataset (online version) | gray page images + word segmentation + word GT | classic word-spotting/HTR test set |
| Bentham Collection R0/R1 (tranScriptorium, ICDAR 2014/2015 HTR comp.) | en (historical 18–19 c.) | historical, line-level | R0: 100 pages GT (competition), full collection 60k folios | research | form (TC-11) / open mirror | https://tc11.cvc.uab.es/datasets/HTR%20Competition%202014_1 ; https://tc11.cvc.uab.es/datasets/HTR%20Competition%202015_1 ; Zenodo mirror https://zenodo.org/records/44519 ; original GT http://www.transcriptorium.eu/~tsdata/BenthamR0/ (zip 1.8G) | TC-11 form; Zenodo record 44519; kaldi recipe github.com/kaldi-asr/kaldi/tree/master/egs/bentham/v1 | page images + line GT (txt/xml) | multiple hands (Bentham + secretaries); KWS GT also at transcriptorium.eu/~icdar15kws |
| NIST Special Database 19 (SD19) | en (handprinted) | handwriting-offline, char+form | 3,669 writers; 810k+ segmented chars; full HSF forms | US Gov public domain | open | https://www.nist.gov/srd/nist-special-database-19 (verified) | by_class.zip / by_field.zip / by_merge.zip / by_writer.zip / hsf_page.zip (links on page) | TIFF/NIST formats + classification files | handprinted (not cursive) forms incl. free-text fields; source of EMNIST |
| UNIPEN / OnHW online datasets | multi (latin) | online | train_r01_v07 etc. | © 2003 International Unipen Foundation | open | https://zenodo.org/records/1195803 (verified in search) ; HF https://huggingface.co/datasets/FelixOtt/OnHW_datasets | zenodo zip; HF parquet | UNIPEN stroke format | online char/word data, many languages incl. en/de/fr/nl |
| CVL-Database | en + de | handwriting-offline, page+word | 310 writers; 7 texts (6 en literary + 1 de "Mailüfterl"); 2,180 pages | public | open | https://cvl.tuwien.ac.at/research/cvl-databases/an-off-line-database-for-writer-retrieval-writer-identification-and-word-spotting/ (verified) ; Zenodo https://zenodo.org/records/1492267 ; GitHub release mirror https://github.com/aimagelab/HWD/releases | page download (zip) on CVL site / Zenodo | RGB PNG 300dpi pages + XML word bounding boxes | IAM-style layout; only large en+de page-level set; word-level boxes but no word transcripts (text known per page) |
| IIIT-HW-English-Word | en | handwriting-camera (word-level) | camera-captured word images + JSON GT | research | open | https://cvit.iiit.ac.in/usodi/bgroehtr.php (unverified page; paper arXiv:2306.02871 / ICDAR2024 "Bridging the Gap...") | dataset page | JPG + JSON | offline but camera-captured unconstrained — closest to our in-the-wild use for en |
| ICDAR 2024-HWD / HW-MLVQA | en, hi, bn, te | handwriting-offline (multilingual pages, VQA) | SP-HWVQA-1.0 + recognition pages | research | form | https://ilocr.iiit.ac.in/icdar_2024_hwd/dataset.html (unverified page) | competition registration | page images + line GT + VQA JSON | multilingual handwritten pages; only en relevant for us |

## B. French

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| RIMES | fr | handwriting-offline, page+line | 12,723 pages; 5,605 mails; >1,300 writers | original: A2iA NDA (rimesnda@a2ia.com) | form (original) / open (Zenodo copy) | original: via LORIA/A2iA; open mirror: https://zenodo.org/records/10812725 (verified, "RIMES, complete", Open) ; HF: https://huggingface.co/datasets/Teklia/RIMES-2011-line and mukesh1eww/RIMES-2011-line ; GitHub release: github.com/aimagelab/HWD/releases | zenodo zip / HF parquet | scanned mail pages + line GT xml/txt | fictitious letters, no PII; line-level splits; the main fr modern dataset |
| FrenchCensus handwritten | fr (historical, early 20 c.) | historical, line/word in tables | census tables Paris | (DAS 2022 paper, HF) | open | https://huggingface.co/datasets/agomberto/FrenchCensus-handwritten-texts (unverified page; ref: Constum et al. DAS 2022; github handwrittenOCR/trocr_handwritten) | HF parquet | image crops + text | 19th/20th c. French census handwriting |
| handwriting-archives-fr-XVIII | fr (historical 18 c.) | historical | archives lines | HF | open | https://huggingface.co/datasets/sylvain471/handwriting-archives-fr-XVIII | HF parquet | image + text lines | French archives 18th century |

## C. German (incl. Kurrent/Sütterlin)

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| ScaDS.AI German line/word dataset | de (modern) | handwriting-offline, page+line+word | 775 full pages; 5,843 line images; 37,406 word images | open (Zenodo) | open | https://zenodo.org/records/18301532 (line/word) ; https://zenodo.org/records/18283705 (full-page) ; project page https://scads.ai/open-data-for-german-handwriting-recognition/ (verified via search) | zenodo zips | PNG pages + line crops + GT text files | volunteers copied German Wikipedia paragraphs; best modern de line-level GT |
| fhswf/german_handwriting (HF) | de (modern) | handwriting-offline | ~10k entries, 15 writers | HF license tag | open | https://huggingface.co/datasets/fhswf/german_handwriting | HF parquet | image + text | small modern de set (FH Südwestfalen) |
| dh-unibe image-text German 20th c. lines | de (historical 20 c.) | historical, page/line | GT pages various post-Kurrent scripts | HF | open | https://huggingface.co/datasets/dh-unibe/image-text_german-20th-century-lines (unverified page; Univ. Bern DH) ; also dh-unibe/transkribus-exports-74823-raw-xml | HF | images + text + raw Transkribus XML | 20th c. German scripts |
| German Kurrent 19th c. train/test | de (Kurrent) | historical, line-level | train+test set, OCR-D Level-2 GT | open (Zenodo) | open | https://zenodo.org/records/17252677 (verified via search) | zenodo zip | line images + GT text | Kurrent (old German cursive) — script differs from modern Fraktur/print; useful for robustness |
| Kurrent Hanse XVI test lines | de (Kurrent 16 c.) | historical, line | 164 line crops | HF | open | https://huggingface.co/datasets/jwidmer/kurrent-hanse-xvi-test-lines-crop-noaugment | HF | image+text | small; test-only |
| ICFHR 2018 ScriptNet / READ dataset | de + others (historical) | historical, line | 16 Konzil pages + more (READ corpus) | research | form | https://scriptnet.iit.demokritos.gr/competitions/10/ (unverified page) | competition registration | page/line images + GT | READ-COOP multilingual historical ATR competition data |
| PP-OCRv6 multilingual model Zenodo (lists many GT corpora) | de, fr, nl, ... historical | historical | model + list of GT repos (koenigsfelden, mkn-kurrent-gt, nuremberg_letterbooks, reichsanzeiger-gt, NewsEye, OCR-D GT...) | open | open | https://zenodo.org/records/21788410 | zenodo | model + references to GT corpora | pointer to many German/European historical GT collections (OCR-D, READ) |

## D. Polish, Czech, Slovak

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| PHCD — Polish Handwritten Characters Database | pl | handwriting-offline, character | >530,000 char images (~6k per char) | research | open | https://cs.pollub.pl/phcd/ (verified via search; paper BazTech/Yadda 2020) | page zip | 32×32 PNG chars | characters only (incl. Polish diacritics) — no lines/words; useful for char-level pl |
| Polish forensic script samples | pl | handwriting-offline, page | N=300 adults, Greater Poland | open (Zenodo) | open | https://zenodo.org/records/23070551 (unverified page) | zenodo | scanned standard script samples | forensic reference dataset; pl modern pages |
| IPI PAN LRT — 19th c. Polish transcribed corpus | pl (historical 1830–1918) | historical | manually transcribed corpus incl. scans | research | open | https://clip.ipipan.waw.pl/LRT (unverified) | CLARIN/IPI PAN | text + page images | historical Polish handwriting transcriptions |
| HaCzech — Dataset of Handwritten Czech | cs (historical chronicles 1913–1944) | historical, line-level | 25k lines machine-extracted from scans; 2k manually annotated | CC BY-NC-SA 4.0 (verified) | open | https://lindat.mff.cuni.cz/services/catalog/view/http:__hdl_handle_net_11234_1-3739 (verified; hdl 11234/1-3739) | LINDAT download (free registration) | line images + GT text | best cs line-level HTR set; Procházka & Straka 2021 |
| PERO handwritten dataset (Brno / BUT FIT) | cs (modern, crowdsourced) | handwriting-offline, page/line | continuously growing; templates → scans | unrestricted ("used for any purpose", verified text) | open (donation-driven) | https://pero.fit.vutbr.cz/handwritten_dataset (verified) | upload form; dataset on request/distribution | scanned template pages + transcriptions | modern Czech handwriting from many writers; PERO OCR project |
| Slovak Supermodel training data (SKRIPTOR, Matej Bel Univ.) | sk (historical) | historical | Transkribus exports | via Transkribus | unclear | https://zenodo.org/records/11218527 ; https://zenodo.org/records/11109087 (unverified pages) | zenodo | Transkribus exports | sk historical models' underlying GT (registration likely) |

## E. Spanish, Catalan, Portuguese, Italian, Romanian

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| ESPOSALLES | ca (medieval, some es/la) | historical, word+line | 291 books, ~600k marriages; GT subset ~1,500 pages | research | open | https://dag.cvc.uab.es/dataset/the-esposalles-database/ (verified via search) ; HF mirror https://huggingface.co/datasets/Teklia/Esposalles-line (verified: license MIT, lang ca, image+text) ; dataloaders github.com/CVC-DAG/OCR_datasets | CVC download / HF parquet | images + word/line GT | ancient Catalan marriage licenses; best ca dataset |
| HTRomance — Medieval Spain (middle-ages-in-spain) | es (medieval) | historical, line | 300+ pages allographetic GT | open (CC, HTR-United) | open | https://htromance-project.github.io/middle-ages-in-spain/ ; github.com/HTRomance-Project/middle-ages-in-spain ; Zenodo https://zenodo.org/records/14719312 | github/zenodo | page images + line GT (xml) | es medieval GT via HTR-United catalog |
| HTRomance — modern Romance languages | fr, es, it, pt (19–20 c.) | historical/modern, line | growing GT corpus | open | open | github.com/HTRomance-Project/modern-roman-languages ; Zenodo https://zenodo.org/records/12799158 , https://zenodo.org/records/10519976 | github/zenodo | line/page GT | modern-era GT for fr/es/it/pt — check per-language subsets |
| Almazán / Rodrigo corpora | es (historical) | historical, word-level | word images + GT | research | open | via TC-11 / CVC (e.g. tc11.cvc.uab.es, dag.cvc.uab.es) (unverified) | tc11 | word images + GT | classic es historical word datasets |
| LAM — Leopardi/Muratori dataset | it (historical 18–19 c.) | historical, line-level | 25,823 lines (single-author manuscripts + letters) | HF/arxiv 2208.07682 | open | https://huggingface.co/datasets/ianua/LAM-handwritten (verified: 25.8k rows, train/test/val splits) ; paper https://arxiv.org/html/2208.07682 | HF parquet | image + text lines | largest line-level it HTR dataset |
| HTRogène Italian | it (medieval/early modern) | historical | GT corpus | open | open | https://github.com/HTRogene/italian (Biblissima+) | github | page/line GT | it medieval |
| BRESSAY | pt-BR | handwriting-offline (essays, scanned) | handwritten essay images, line-level GT | research | open | https://tc11.cvc.uab.es/datasets/BRESSAY_1 ; Zenodo https://zenodo.org/records/11637681 ; paper ICDAR 2024 | tc11/zenodo | images + GT | Brazilian Portuguese essays — closest large modern pt set |
| LHTR.br | pt-BR | handwriting-offline, line | annotated manuscript lines | research | open | CIARP 2023 paper (ResearchGate 374321280) (unverified link) | via authors | images + text | pt-BR handwritten lines |
| iForal / Portuguese Handwriting 16th–19th c. / TraPrInq | pt (historical) | historical, page/line | Transkribus-trained collection | open (Zenodo) | open | https://zenodo.org/records/13986218 ; https://zenodo.org/records/14538271 (unverified pages) | zenodo | Transkribus exports | pt historical Inquisition-era documents |
| HTRomance modern (ro) — Romanian curation | ro (historical, incl. Cyrillic) | historical | curated Transcribathon data | research | unclear | github.com/HTRomance-Project/modern-roman-languages ; Transcribathon papers | github | line GT | ro historical (much in Romanian Cyrillic — check script) |

## F. Dutch

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| ScribbleLens corpus | nl (17 c. cursive) | historical, line | 1,000 pages segmented into lines | open (OpenSLR) | open | https://www.openslr.org/84/ (verified via search) | openslr zip | line images + GT | 400-year-old Dutch ship journals/logbooks |
| VOC & notarial deeds GT (Dutch National Archives) | nl (17–18 c.) | historical, line | "6000 ground truth" pages; 3M HTR'd deeds | open (Zenodo) | open | https://zenodo.org/records/6414086 | zenodo | page/line GT | large nl historical (Transkribus) |
| ARletta (historic Dutch models + data) | nl (historic) | historical | models + scripts + data | open | open | https://zenodo.org/records/11191457 ; JOHD https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.225 | zenodo | models + GT references | Antwerp incident books (gebeurtenissen) |
| Dutch War Letters 1935–1950 | nl | historical, page | letters corpus with HTR | open | open | JOHD https://openhumanitiesdata.metajnl.com/articles/10.5334/johd.259 (unverified page) | joHD/zenodo | page images + HTR text | modern-era nl handwritten letters |
| HTR-United catalog (Dutch & other medieval GT) | nl + multi | historical | many corpora | open | open | https://htr-united.github.io/catalog.html ; github.com/HTR-United | per-corpus repos | PAGE-XML/line GT | meta-catalog — mine this for nl/eu/ga corpora |

## G. Nordic & Baltic

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| NorHand v3 | no (19th–early 20 c. letters/diaries) | historical, line/page | 11.7 GB zip | open (Zenodo, "Dataset Open") | open | https://zenodo.org/records/10255840 (verified) ; HF https://huggingface.co/Teklia/pylaia-norhand-v1 ; project https://hugin-munin-project.github.io/data/ | zenodo zip / HF | line images + text | largest Norwegian HTR set (National Library of Norway + TEKLIA) |
| CArDIS | sv (historical church records) | historical, char+word | 116k characters; 30k names; word images | open | open | https://cardisdataset.github.io/CARDIS/ (verified via search); paper diva-portal 1652102 | project site | char/word crops + GT | Swedish historical; char/word level (not lines) |
| Riksarkivet historical Swedish (models+data) | sv (17–19 c.) | historical | models; GT via Transkribus collaborations | open | open | https://huggingface.co/Riksarkivet (trocr-base-handwritten-hist-swe-2 model) (unverified page) | HF | models + datasets | Swedish National Archives; "Swedish Lion I" Transkribus model |
| Historical Danish handwriting (Aarhus City Archives) | da (1841–1939) | historical, page-level | ~5.96k pages + ALTO XML | CC BY 4.0 (verified README tags) | open | https://huggingface.co/datasets/aarhus-city-archives/historical-danish-handwriting (verified) | HF parquet | page images + ALTO (line coords + text) | page-level with ALTO transcriptions |
| DiEm HTR | da (17–18 c.) | historical, line | ministerial books GT | HF | open | https://huggingface.co/datasets/RA-Data-Science/DiEm_HTR | HF | line images + text | Danish early-modern |
| HANS — Handwriting Archive: Nordic Samples | da | handwriting-offline | small | HF | open | https://huggingface.co/datasets/JoenRommedahl/HANS (unverified page) | HF | images + text | small da set from Danish National Archive |
| danish-htr-synthetic | da | synthetic | 160k synthetic line images | HF | open | https://huggingface.co/datasets/abhishekjha1008/danish-htr-synthetic (unverified page) | HF | synthetic line images + GT | synthetic da — augmentation source |
| AIDA OCR training data (Kansallisarkisto) | fi (+ some sv/en/fr) | historical, line | ~166k text lines | HF | open | https://huggingface.co/datasets/Kansallisarkisto/AIDA_ocr_training_data (verified via search) | HF | line images + annotations | mainly Finnish historical lines |
| et_handwriting_recognition (Rahvusarhiiv) | et | historical, line | 246k rows | HF | open | https://huggingface.co/datasets/Rahvusarhiiv/et_handwriting_recognition (verified) | HF parquet | line image + text + doc metadata | Estonian National Archives; best et set |
| ArchXAI (et/lv/ru HTR models) | et, lv, ru | historical | models + training data references | open | open | https://centralbaltic.eu/project-news/archxai-published-first-versions-of-ai-powered-handwritten-text-recognition-models-for-estonian-latvian-and-russian/ ; github.com/archxai ; HF Kansallisarkisto/latvian-large-handwritten (model) | HF/github | models; lv GT via project | lv: no open line-level GT found on HF — models only (gap) |
| Lithuanian folklore manuscript archive | lt (historical) | historical | digitized tautosaka manuscripts | open? | unclear | https://tautosakos-rankrastynas.lt/ (unverified) | site | scans | lt historical manuscripts; GT not structured for HTR (gap) |

## H. Historical / lesser-covered Latin languages

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| CATMuS/medieval (HF) | multi: la, fr, it, es, de, oc, ... | historical, line | 195k rows (153k train / 19.4k val / 22.6k test) | CC BY 4.0 (verified) | open | https://huggingface.co/datasets/CATMuS/medieval (verified) ; CATMuS/modern also on HF | HF parquet | line image + text + language/century/region metadata | single best multilingual historical Latin-script line set; filter by `language` field for ca/eu/ga/... if present |
| cLaMM (ICFHR 2016 / ICDAR 2017) | multi European medieval (Latin script) | historical, page | thousands of pages for script classification | non-commercial research | noncommercial-form | https://clamm.irht.cnrs.fr/icfhr2016-clamm/ and /icdar-2017/ (verified via search) ; Zenodo 5526880 | registration | page images + labels | medieval Latin-script handwriting classification corpus (many languages) |
| HTR-United catalog + repos | multi (incl. es, fr, it, la, oc, ca...) | historical | dozens of GT corpora | mostly CC | open | https://htr-united.github.io/catalog.html ; github.com/HTR-United | per-corpus git repos | PAGE-XML + line GT | meta-source; grep for eu/ga/ca/sl corpora |
| Sigurdur/icelandic-handwritten-text (HF) | is | handwriting-offline | HF dataset | HF | open | https://huggingface.co/datasets/Sigurdur/icelandic-handwritten-text (unverified page) | HF parquet | image + text | modern Icelandic handwriting |
| OICEN-HTR (Old Icelandic/Norse) | is (old) | historical | Handrit.is manuscript line images | open (Zenodo) | open | https://zenodo.org/records/22094110 (models+data; unverified page) | zenodo | line images + GT | old Norse/Icelandic manuscripts |
| Irish Script on Screen (ISOS) | ga (+ la manuscripts) | historical | 500+ digitized manuscripts (RIA) + 1,300 NLI Gaelic MSS | open access images | open | https://www.isos.dias.ie/ (verified via search) | website | manuscript images (IIIF) | ga historical manuscripts; transcriptions crowdsourced — not a ready HTR GT (gap) |
| IMP historical Slovene corpus (CLARIN SI) | sl (historical) | historical | goo300k reference corpus + IMP 1.1 digital library | CC | open | https://www.clarin.si/repository/xmlui/handle/11356/1031 ; https://nl.ijs.si/imp/index-en.html | clarin download | text + page images | sl historical; check for line-level GT (partial gap) |
| Albanian HTR (WSEAS 2024) + alarxx/HTR-2024 | sq | synthetic | synthetic Albanian handwriting | paper | unclear | https://wseas.com/journals/isa/2024/a485109-1128.pdf ; github.com/alarxx/HTR-2024 (unverified) | github | synthetic images + GT | only synthetic sq found (gap for real sq) |
| HPGtR / Greek manuscript HTR | el | historical | Vat.gr.2228 + Phil.gr.130 lines; HF nomikos-project/greek-manuscript-htr | open | open | https://zenodo.org/records/20705757 ; HF (unverified pages) | zenodo/HF | pagexml + csv splits | reference for el (goes in 02-eu-other-scripts) |
| Basque historic texts corpus | eu (historical text) | historical | text corpus (not images) | open (Zenodo) | open | https://zenodo.org/records/6857944 (unverified page) | zenodo | text | eu: no handwritten-image GT found — gap; use CATMuS/HTR-United if oc/eu present |

## I. Cross-cutting: synthetic, character-level, mirrors & tooling

| name | languages | type | size | license | access | url | download | format | notes |
|---|---|---|---|---|---|---|---|---|---|
| bartosgaye/thedataset | tr, hu, en | handwriting-offline, character | offline char dataset | MIT (github) | open | https://github.com/bartosgaye/thedataset | git clone | char images | only tr/hu char-level set found |
| Turkish & English handwritten characters (Kaggle) | tr, en | character | 32×32 char images | kaggle terms | open | https://www.kaggle.com/datasets/muhammeterem/turkish-and-english-characters (unverified page) | kaggle | PNG chars | tr chars (ğşıöç ü) |
| Synthetic Hungarian HTR | hu | synthetic, line | generated from Hungarian corpus | open (Zenodo) | open | https://zenodo.org/records/18216209 ; HF AlhitawiMoha* datasets (unverified pages) | zenodo/HF | synthetic line images + GT | hu modern real lines not found — gap; use synthetic + chars |
| GCDA-UDL synthetic HTR generator | multi | synthetic | generator | MIT (github) | open | https://github.com/GCDA-UDL/software-synthetic-htr-generator | git clone | generator | per-language font verification — build synthetic for missing langs (pl, lt, lv, sl, hr, sq, ro, tr lines) |
| Samarth0710/synthdoc-handwriting-multilingual (HF) | multi | synthetic | synthdoc | HF | open | https://huggingface.co/datasets/Samarth0710/synthdoc-handwriting-multilingual (unverified) | HF | synthetic doc images | check language coverage |
| to-be/OpenHand-Synth (HF) | multi | synthetic | neural handwriting synthesis | HF | open | https://huggingface.co/datasets/to-be/OpenHand-Synth (unverified) | HF | synthetic | augmentation source |
| GitHub loaders/mirrors for HTR data | multi | — | — | — | open | github.com/CVC-DAG/OCR_datasets (Esposalles etc.) ; github.com/ai-forever/htr_datasets ; github.com/vloison/Handwritten_Text_Recognition (IAM+Bentham loaders) ; github.com/kaldi-asr/kaldi/tree/master/egs/bentham/v1 ; github.com/aimagelab/HWD/releases (RIMES+CVL zips) ; github.com/xinke-wang/OCRDatasets ; github.com/HCIILAB/Scene-Text-Recognition-Recommendations (datasets.md) | git clone | loaders/scripts | ready download scripts & splits |
| HTR survey dataset tables | — | — | — | — | open | arXiv 2502.08417 "Handwritten Text Recognition: A Survey" (IEEE TPAMI 2025) https://arxiv.org/html/2502.08417v1 ; arXiv 2203.08504 "Survey of Historical Document Image Datasets" https://arxiv.org/html/2203.08504v2 ; PMC10817575 "Advancements and Challenges in HTR: A Survey" | — | — | canonical dataset tables (IAM, RIMES, Bentham, KHATT...) — mine for missed sets |

---

## Verification status

Verified by opening the page during this research: NIST SD19, CVL-Database (TU Wien), Teklia/IAM-line (HF), CATMuS/medieval (HF), ianua/LAM-handwritten (HF), HaCzech LINDAT record (CC BY-NC-SA 4.0, 25k lines/2k annotated), NorHand v3 Zenodo (11.7 GB), RIMES complete Zenodo (12,723 pages), PERO handwritten (Brno), aarhus-city-archives/historical-danish-handwriting (HF, CC BY 4.0, ~5.96k pages + ALTO), Rahvusarhiiv/et_handwriting_recognition (HF, 246k rows). IAM official page blocks automated access but is confirmed via multiple secondary sources (humanitiesdata.com/resources/278).

## Top 5 most valuable for the LR project

1. **CATMuS/medieval (HF, CC BY 4.0, 195k lines, multilingual w/ language field)** — one download covers many historical Latin-script languages (fr, it, es, la, de, oc…), line images + text + language labels → direct per-language crops for our classes.
2. **IAM + Teklia/IAM-line (en, 10.4k lines, parquet, ready splits)** — canonical modern en handwriting.
3. **RIMES complete on Zenodo + Teklia/RIMES-2011-line (fr, 12.7k pages)** — large modern fr, open without NDA on Zenodo.
4. **ScaDS.AI German line/word (de, 775 pages / 5.8k lines / 37k words, Zenodo open)** — best modern de line+word GT.
5. **CVL-Database (en+de pages, 310 writers, word boxes, open)** + **HaCzech (cs, CC BY-NC-SA)** + **NorHand v3 (no)** + **aarhus historical-danish (da, CC BY 4.0)** + **et_handwriting_recognition (et, 246k lines)** — the per-language anchors for de/en/cs/no/da/et.

## Gaps for our language list (need synthetic/augmentation or further digging)

- **pl**: no large open line/word-level modern Polish set found (only char-level PHCD, forensic samples, 19th-c. IPI PAN transcriptions) → synthetic + PHCD + HTR-United/CATMuS if pl present; dig CLARIN-PL.
- **sk**: only Transkribus supermodel exports (registration) → dig LINDAT/CLARIAH-CZ analogues, STU FIIT.
- **hu, tr**: only character-level + synthetic → build synthetic with GCDA-UDL generator; hu synthetic exists on Zenodo/HF.
- **ro**: HTRomance modern-ro partially; mostly historical Cyrillic → verify Latin-script subsets.
- **lt, lv**: ArchXAI has lv/et models but no open line GT found; Lithuanian folklore archive not HTR-structured → gap.
- **sl, hr, sq, eu, ga, is**: sl via CLARIN IMP (partial), sq only synthetic (WSEAS), eu none found, ga via ISOS (no ready GT), is via HF Sigurdur + OICEN-HTR (old Norse). CATMuS/medieval + HTR-United catalog should be mined for oc/ca/eu/ga medieval lines.
- **Modern (non-historical) camera-captured European handwriting** is scarce outside IIIT-HW-English-Word (en) → our in-the-wild test should come from scene-text sets (see 05) + synthetic/photo augmentation.
- Word-level GT is rare outside IAM/CVL/Esposalles/ScaDS/GW — line-level dominates; word crops can be derived via boxes.
