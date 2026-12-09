# Cypro-Minoan, tested: is CM2 the same script and language as CM1?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25011798.svg)](https://doi.org/10.5281/zenodo.25011798)

Cypro-Minoan (Late Bronze Age Cyprus and Ugarit, c. 1550–1050 BCE) is undeciphered. Since Masson it has been divided into CM1 (most Cypriot texts), CM2 (three long clay tablets from Enkomi) and CM3 (texts from Ugarit). Opinions differ:
- Olivier and Ferrara treat it as one script with variation by medium.
- Duhoux (2010) judged CM1 and CM2 more likely to record different languages.
- Corazza, Tamburini, Valério & Ferrara (2022), working on sign *shapes*, found that the three-way split "loses substantial empirical basis".

We test sign *usage*. Is CM2's distribution of signs more different from CM1's than same-language variation can explain? Calibration comes from Linear A and Linear B, which have known answers.

## Method (`src/cm1_unity.py`)

**Corpus.** The cleaned corpus of Corazza et al. 2022 (sign2vec_d, CC BY-NC), read as sign sequences: 213 inscriptions (CM1 201, CM2 3, CM3 9) and 2,321 syllabograms. Readings follow Olivier 2007 and Ferrara 2012–13.

**Statistic.** Jensen–Shannon divergence between two groups' sign distributions. The null pools 20-sign within-document chunks of the two groups and reassigns them at random, then reports a z-score.

**Calibration panel.** Every control is subsampled to the exact token counts of the Cypro-Minoan pair, with 25 draws.

| control | what it represents |
|---|---|
| Linear B Knossos, random split | the same population, so z ≈ 0 |
| Linear B Knossos vs Pylos | same language, different site and scribes |
| Linear A tablets vs non-tablets | same language, different medium and genre |
| one Linear B series (PY An, Jn, Cn, Ep, Eb, KN X) vs the rest | same language, a single narrow archive like CM2's 3 tablets |
| Linear A vs Linear B (shared AB signs) | different language, cognate script |

**Confound controls.** Repeated formulas can inflate token-level divergence: the formulaic Pylos land-tenure series reach z ≈ 30 against the rest of Linear B. Much of CM2's raw distinctiveness comes from signs absent in CM1, and some of those are proposed allographs, e.g. CM088 in CM1 vs CM089/090 in CM2 (Corazza et al.). So the decisive configuration uses all three of the following:
- **DEDUP:** each distinct word is counted once.
- **SHARED:** only signs attested in both groups are kept. This is immune to renumbered allographs.
- **MERGE:** Corazza et al.'s proposed allograph merges are applied (039=049, 088=089=090, 015=021, 101=102).

## Results (CI run, 300 permutations, 25 draws; `results/`)

**Decisive configuration** (distinct words, shared signs, allographs merged):

| pair | CM z | same-language controls (max) | different language LA vs LB (range) |
|---|---|---|---|
| **CM1 vs CM2** | **10.95** | site 4.1 · medium 5.5 · single archive 4.0 | 9.9–18.3 |
| CM2 vs CM3 | 2.2 | ≤ 4.5 | 1.2–7.5 |
| CM1 vs CM3 | −0.16 | | |

**Reading.**
- CM2 uses the signs it shares with CM1 differently. The difference is as large as between Linear A and Linear B, which differ in language, and twice the largest same-language difference we could produce from site, medium or a single specialised archive. This holds after removing formula repetition, ignoring all signs either group lacks, and merging proposed allographs.
- CM1 and CM3 are statistically indistinguishable.
- CM3 (242 tokens) is too small to separate from CM2 under the strict configuration.

The result supports Duhoux's view that CM2 differs from CM1 in more than sign shape, i.e. in language or in orthographic convention. It does not decide which, because Linear A vs Linear B differ in both.

**Caveats.**
- CM2 is three tablets from one site.
- The corpus is the cleaned research release, with damaged signs removed.
- Sign identities follow Olivier's catalogue, and the merges are only those proposed by Corazza et al.

The token-level configurations are in `results/` for completeness. Without de-duplication, a formulaic single Linear B archive can match CM1–CM2's divergence, which is why the de-duplicated test is decisive.

## Credits

- Corpus: Corazza, Tamburini, Valério & Ferrara 2022 (PLoS ONE 17(7): e0269544; github.com/ashmikuz/sign2vec_d), after Olivier 2007 and Ferrara 2012–13.
- Linear B: DĀMOS (Aurora 2015).
- Linear A: lineara.xyz via [linear-a-tested](https://github.com/Frostbyrne/linear-a-tested).
- Prior art: Duhoux 2010; Valério 2016; Steele 2013, 2018; Donnelly 2024.

Built with AI assistance (Claude). Code MIT; data under source licences.
