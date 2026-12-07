# Data sources

## cm_corpus.json (built by src/build_cm_corpus.py)

**Upstream:** `ashmikuz/sign2vec_d` (GitHub; code/data for Corazza, Tamburini, Valério & Ferrara 2022,
"Unsupervised deep learning supports reclassification of Bronze age Cypriot writing system", PLoS ONE 17(7): e0269544,
doi:10.1371/journal.pone.0269544). File used: `data/contexts/context.csv` (commit in raw/sign2vec_d/COMMIT).
Raw copy: raw/sign2vec_d/ (~1 MB; sign images and model weights NOT downloaded, as the paper says the images are copyrighted).

**Licence:** the repo LICENSE file is CC BY-NC 4.0 (Attribution-NonCommercial). The underlying readings are Olivier 2007
(HoChyMin, ##002-##217) and Ferrara 2012-13 (##ADD); transcription numbering = Olivier sign numbers. Use for
noncommercial research only, with attribution to Corazza et al. 2022 and the editions. Don't redistribute commercially.

**What context.csv is:** one row per sign trigram (prev, centre, next), in reading order. Each sign is an image filename
`CM[ADD]_<SITE>.<Material+Object>.<NNN[face]>.<line>.<pos>_<label>.png`. `None` = the authors' artificial divider at an unknown
sequence edge; `0`/`False` = document boundary padding. This is the paper's *cleaned paleographic* dataset: 2,899 sign tokens,
213 inscriptions. The authors removed 556 damaged signs and 10 wholly damaged inscriptions, and excluded ##001 (archaic) and the
Cypro-Greek ##092, 170-172, 189-190. They also excluded sign 083 and the last two signs of ##088.

**Conversion rules (mine):**
- `I` -> `|` (word divider). `boh` (Italian "dunno", i.e. unidentified sign) -> `?`.
- A gap in the within-line position numbering (a damaged sign the editors removed) -> `?` (248 cases). An interior `None` -> `?` (20).
  Runs of `?` are collapsed: `?` = a lacuna of unknown length. Edge `None`s at document boundaries are dropped
  (count kept in `n_edge_markers_dropped`).
- Numeric labels -> `CM###` (Olivier number). `012bis`, `201`, `202` are kept as they are (201/202 sit next to numerals, so they
  are probably logograms; unverified). Roman-numeral labels -> `NUM:...` (numerals, e.g. on ENKO Aost 001).
  `et`, `punto`, `P`, `SPACE` -> `MARK:...`. These are editorial marks whose exact meaning I have not verified. `P` occurs at line
  ends on RASH Atab 004; `et` occurs on ENKO Arou 001.
- A label suffix `_` is read as an uncertain reading. Its index goes in `uncertain_idx` (320 tokens; this interpretation is unverified).
- `lines` keeps the face:line grouping. `signs` is the flat concatenation and adds no separator at line ends.
  CAVEAT: 213 inscriptions occupy 232 non-contiguous runs in context.csv, so some faces (A/B) are merged in file order.
  The face order within a record is therefore not guaranteed.
- `subgroup` is derived: CM2 = ENKO Atab 002-004; CM3 = RASH + SYRI + RS-1963; CM1 = everything else. This exactly reproduces the
  paper's token counts (1,153 / 1,430 / 316).
- Site and object codes follow Olivier's sigla (material A=clay, M=metal, P=stone, I=ivory; bou=ball, vas=vessel, tab=tablet,
  sce=seal, rou=cylinder, ...). Expansions marked [unverified] are guesses.

**Counts:** 213 inscriptions (CM1 201, CM2 3, CM3 9). 2,321 syllabogram tokens across 98 types, 497 dividers, 278 lacunae,
44 marks, 12 numerals. The median inscription has 3 syllabograms; 112 inscriptions have 3 or fewer.

**Known limitations:** the dataset excludes damaged signs, so it is NOT a full diplomatic corpus. Ferrara 2013 vol. II
(or HoChyMin) is needed for a complete one. Readings are pre-correction: the paper's relabelings are in
context_*_corrections.csv and are not applied here.

## Checked and rejected
- hawkinsnick/Cypro-Minoan ("CM Open Corpus", CC BY-NC 4.0): 21 records with metadata only; `transcriptions` are empty.
- ryanpavlicek/pyaegean (Apache-2.0): CM sign inventory only; its sample_inscriptions.json is labelled "illustrative" (not real).
- Zenodo "cypro-minoan" hits from 2026 (Molina; "Complete Decipherment"; CTF etc.): non-peer-reviewed. Some are restricted or have
  no data files.
