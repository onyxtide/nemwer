# Handoff: biochemistry

Updated 29 December 2026 on branch `claude/project-thread-fungzg` (after merging `origin/main`).
Start with [docs/subject-guide.md](../docs/subject-guide.md) and
[sources/subjects/biochemistry.md](../sources/subjects/biochemistry.md), then read this page.

## In short

- **Written:** the whole curriculum map in [curriculum/biochemistry/](../curriculum/biochemistry/). It has 38 units,
  254 concepts, 126 lessons planned by title and goal, and one real animal with a verified story for each unit.
- **Not written:** any lesson. No lesson was begun.
- **Checks pass cleanly:** `python3 sources/build.py check` exits 0, and `nemwer check biochemistry` exits 0 with
  **0 errors**, 64 warnings (`59 map/waiting` for unmerged maps + `5 map/no-source`), and `1 review/map` todo.
- **Pending:** r2 independent re-review of the 23 repaired parts (`build/sheets/biochemistry/map-r2.md`), merging into `main`, then writing lessons.
- **Ordering note from r1 review:** `vitamins-and-metals` sits at unit 30, after units 12 and 20–22 introduce NAD/FAD/CoA, PLP and folate; kept in place for r2 to preserve passed unit seals, and consider moving it earlier if a structural pass is done later.

## What changed on 29 December 2026

- Merged `origin/main` cleanly into `claude/project-thread-fungzg` (picking up `biology`, `cell-biology`, `genetics`,
  and `quantum-mechanics`, plus the audited-paper policy in `sources/build.py`).
- Added **40 new source records** in `sources/records/` (none outside the audited paper lists, none watchlisted, none in `outside.json`):
  - **23 listed paper records** (21 Tier 1, 2 Tier 2 where no Tier 1 fit, all CC BY, verified via Europe PMC XML / PMC / Crossref):
    - Existing map-referenced listed papers (8): `buren-biosynthesis-nitrogenase-cofactors`, `gilbert-mrna-regulation-rna-modifications`, `hoffman-mechanism-radical-initiation-radical`, `kastritis-enzymatic-complexes-across-scales`, `lai-understanding-biochemistry-hormones-message` (`recent, few citations` — paired with `ahern-biochemistry`), `mele-oxidoreductases-metal-cofactors-functioning`, `omini-tca-cycle-malate-dehydrogenase`, `smiles-new-developments-ampk-mtorc1`.
    - Replacement concept papers (9): `naidu-keap1-cysteine-based-sensor`, `dodson-nrf2-plays-critical-role`, `minervini-pvhl-neglected-functions-tale`, `vazquez-cancer-metabolism-glance`, `wang-harnessing-yeast-saccharomyces-cerevisiae`, `zotchev-inter-species-horizontal-transfer`, `qiu-artificial-intelligence-aided-protein`, `beck-designing-de-novo-tim` (`recent, few citations` — paired with `jakubowski-fundamentals-biochemistry`), `bhambhani-diversity-chemical-structures-biological` (Tier 2 MDPI, `alkaloids`).
    - Animal-story listed papers (6): `burley-electron-microscopy-holdings-protein` (Springer w/ `PMC9715422` link), `bordon-animal-poisons-venoms-medicines` (Tier 2 Frontiers, `PMC7396678`), `bhattacharya-host-coral-bleaching-response` (`PMC12835581`), `lorenzo-orts-molecular-mechanisms-underpinning` (`PMC11088918`), `borodina-biology-ergothioneine-antioxidant-nutraceutical` (`PMC7653990`), `lopes-ferreira-blessing-disguise-fish` (`frym.2023.892781`).
  - **17 verified non-paper reference records** (`kind: reference` or `monograph`, no `journal` field, opened HTTP 200): `vance-structure-function-natural-surfactant`, `wikisource-popular-science-monthly-83-425`, `wikipedia-ruppells-vulture`, `pdb101-acetylcholinesterase`, `sydney-honeypot-ant-honey-2023`, `wikipedia-spring-peeper`, `wikipedia-sodium-fluoroacetate`, `ballinger-brown-adipose-tissue-jeb-2017`, `smithsonian-extreme-milks-2015`, `sciencedaily-lsu-green-blood-2018`, `cornell-riney-huu-dalmatian`, `scitechdaily-moa-dna-half-life-2012`, `hiroshima-bear-hibernation-muscle-2022`, `wikipedia-capybara`, `shimomura-nobel-lecture-2008`, `pdb101-crystallins`, `wikipedia-methyl-coenzyme-m-reductase`.
  - *(Note: 23 listed + 17 non-paper = 40 new records total; existing `sources/records/` were not modified.)*
- Removed all **37 outside-list/deleted concept source references** (including `judge-metabolism`, `jonsson-biomolecules-intro`, `morris-protein-function`, `yakovchuk-base-stacking`, `nolfi-donegan-electron-transport-chain`, `shi-tau-filament-folds`, and the unread `de-haan-human-glycocode`, `vocadlo-lysozyme-covalent-intermediate`, `paddon-artemisinin-yeast`, `buchanan-functional-amyloids`).
- Fixed all previously flagged `sources:` inaccuracies (`acid-base-catalysis`, `covalent-catalysis`, `metal-ion-catalysis`, `coenzyme-chemistry`, `shapes-of-dna`, `dna-melting`, `rna-hydroxyl`, `nitrogen-fixation`, `building-sugar-trees`, `protein-turnover`, `metals-in-proteins`, `isotope-tracing`, `handling-iron`) and trimmed `clotting-cascade` summary in `switching-enzymes.yaml` to 24 words.
- Adjusted 4 concept summaries to strictly match opened sources (`useful-amyloid`, `moonlighting-proteins`, `metabolic-models`, `terpenes`).
- Replaced all 38 unit `animal:` blocks with verified sources (keeping 23 original animals and swapping 15 to unique animals with zero clashes against `handoff/animals.md` or other subjects on disk; `alligator` moved from `life-in-water` to `four-families`). Updated [handoff/animals.md](animals.md).

## 5 concepts intentionally left with `sources: []`

No audited textbook or listed paper opened during this pass adequately verified these 5 summaries:

- `enzymes-at-the-limit/electrostatic-preorganisation`
- `enzymes-at-the-limit/enzyme-motions` (note: do **not** cite Jakubowski Unit IV §4.01 — it reprints unlisted `10.3390/quantum3010006`)
- `enzymes-at-the-limit/hydrogen-tunnelling` (existing T2 `roston-isotope-effects-enzyme-hydrogen-transfer` / `PMC4342783` could not be opened in full text this pass)
- `enzymes-at-the-limit/making-methane` (**easy future textbook fix:** catalogue Bertini et al. *Bioinorganic Chemistry* §7.7 on LibreTexts, CC BY-NC-SA 4.0, which covers `F430` nickel-corphin in MCR)
- `designing-proteins/new-to-nature-enzymes` (no carbon–silicon bond source in catalogued books or listed papers)

## Licence and quality traps noted

- **`jakubowski-fundamentals-biochemistry`** is now open under `CC-BY-NC-SA-4.0` (`adapt-nc`) with `person_check: true` (both authors agreed). Never mix with `CC-BY-SA`, ignore Claude-written Learning Goals headers, avoid the *Nature* 2025 CC BY-NC-ND figure on §22.02, and **do not cite** Unit IV §2.09 (unlisted *Science Advances* 2016 reprint `10.1126/sciadv.1600200`) or Unit IV §4.01 (unlisted *Quantum Reports* 2021 reprint `10.3390/quantum3010006`).
- **`ahern-biochemistry`** is `CC-BY-NC-SA-4.0` (`adapt-nc`). Note its §6.01 table misprints citrate as activating PFK-1 (it inhibits PFK-1).
- **`dalton-fundamentals-cell-biology`** is `CC-BY-NC-4.0` (`adapt-nc`).
- **`stollar-protein-structure`** is `cite-only` (`CC-BY-NC-ND-4.0` on PMC).
- **`pdb101-acetylcholinesterase`** and **`pdb101-crystallins`** are `LicenseRef-own-terms` (`cite-only` for facts; article text needs permission).
- **2 Tier 2 paper records** used because no Tier 1 source verified the exact facts: `bhambhani-diversity-chemical-structures-biological` (MDPI *Molecules*, 652 cites) and `bordon-animal-poisons-venoms-medicines` (Frontiers, `PMC7396678`).
- **2 `recent, few citations` Tier 1 records** paired with textbooks: `lai-understanding-biochemistry-hormones-message` (with `ahern-biochemistry`) and `beck-designing-de-novo-tim` (with `jakubowski-fundamentals-biochemistry`).
- Generated `sources/README.md` and `sources/subjects/*.md` were intentionally left untouched (rebuild with `python3 sources/build.py` after merging).

## Agreements with other subjects

- **Genetics** teaches DNA as information, reading genes, riboswitches, and DNA damage and repair in outline. Biochemistry
  teaches the molecules and machines. That's why there is no unit on riboswitches here, and why unit 24 stays with the
  enzymes. Don't use genetics' titles "Riboswitches", "DNA repair", "DNA damage" and "Mending a broken molecule".
- **Biophysics** teaches the physics of folding (Levinthal's paradox, funnels), ion channels, ATP synthase as a motor,
  X-ray crystallography and cryo-electron microscopy. The map links to these.
- **Cell biology** teaches signalling in general, organelles, autophagy and the unfolded protein response.
- **Biology** teaches the origin of life. **Medicine** and **pharmacology** teach diseases and medicines.
- Possible overlaps that nobody has settled: cell biology's `ubiquitin-proteasome-system` with `ubiquitin` and `proteasome`
  here; chemistry's `active-site` and `turnover-number` with `enzyme-pocket` and `km-and-kcat` here.
- **Animals:** all 38 unit animals are unique across all subjects on disk and in [handoff/animals.md](animals.md).

## Next steps, in order

1. Generate the blank review sheet (`nemwer sheet biochemistry map`) and assign fresh independent read-only readers (not the author).
2. Fix any `fix` verdicts from the readers in one pass, re-seal, and confirm `nemwer check biochemistry --require reviewed` passes cleanly.
3. Open a PR against `main`, then rebuild generated `sources/` pages (`python3 sources/build.py`) after merging.
4. Write the lessons, one pull request for each unit, beginning with `life-in-water`.

## Looking things up

- Crossref (`api.crossref.org/works/<doi>`) answers "too many requests" when asked in parallel. Ask one at a time.
- Full texts with their own licence line: PubMed Central / Europe PMC `fullTextXML` REST API. Abstracts: PubMed.
- LibreTexts pages open with plain `curl`. NCBI Bookshelf shows a robot check.
- [sources/papers/biochemistry.csv](../sources/papers/biochemistry.csv) lists 1,102 open papers.
