# Handoff: biochemistry

State on 23 December 2026. Work stopped in the middle of the curriculum map, on purpose, so that someone else can go on.
Start with [docs/subject-guide.md](../docs/subject-guide.md) and
[sources/subjects/biochemistry.md](../sources/subjects/biochemistry.md), then read this page.

## In short

- **Written:** the whole curriculum map in [curriculum/biochemistry/](../curriculum/biochemistry/). It has 38 units,
  249 concepts, 124 lessons planned by title and goal, and one real animal with a story for each unit.
- **Not written:** any lesson. No lesson was begun.
- **The check fails.** `uv run nemwer check biochemistry` finds 132 errors. All of them say that a source record is
  missing (82 records). There are no other errors. The map's review hasn't been done either.
- **Nobody but the author has read the map.** Treat every sentence in it as a draft.

## What is done

| Part | State |
|---|---|
| Units 1 to 38 | written, no errors of format or text; one summary in `switching-enzymes` is a word too long (warning) |
| Levels | 29 foundations, 169 core, 38 advanced, 13 expert |
| Animal stories, units 11 to 38 | compared with the abstract of their source by the author |
| Animal stories, units 1 to 10 | have a source and a place in it, but weren't compared a second time |
| Links to genetics and biology | all ids exist on those subjects' branches (`claude/project-thread-fopr9z`, `claude/project-thread-w0egbj`) |
| Links to chemistry, biophysics, cell biology, neuroscience, quantum mechanics | ids come from those subjects' plans, not from their maps |

`nemwer check` shows 103 `map/waiting` warnings for links to other subjects. They become errors here once the other map
is merged and lacks the id, so look at them again after each merge.

## What is missing or unchecked

### 82 source records

[biochemistry-sources.csv](biochemistry-sources.csv) lists each missing record with its id, DOI, title, first author, year,
the licence in the publisher's Crossref entry, and the concepts that use it. The records still have to be written in
`sources/records/`. Use the fields of an existing record, for example `kim-looping-genome-smc-complexes.yaml`.

- **The licence column isn't proof.** For Stollar and Smith (see below) the article and Crossref disagree. Open the article.
- No Creative Commons licence in the column means: `licence: "LicenseRef-none-shown"` and `use: "cite-only"`, unless the
  article itself says something else. Four are noted as open although Crossref doesn't show it:
  `bailly-roscoff-worm`, `devaux-epaulette-shark` and `leong-fluoroacetate` as CC BY 4.0, and
  `rodriguez-green-blooded-lizards` as CC BY-NC 4.0. Confirm it on the article.
- `judge-metabolism` is used by 43 concepts. It is CC BY-NC-ND 4.0, so it can be cited but not adapted.
  `nolfi-donegan-electron-transport-chain` is CC BY-NC-ND too. `yakovchuk-base-stacking` has its own non-commercial
  terms. `shi-tau-filament-folds` was read as an author's manuscript. Treat all of them as cite-only.
- `kousoulis-stomach-secretion` has no DOI. Its page in PubMed Central says CC BY-NC-SA 3.0.
- The two Nobel lectures (`kendrew-…`, `shimomura-…`): the terms of nobelprize.org weren't read, because the address tried
  gave "not found". Cite only until someone has read them.

### Sources that nobody opened

The concepts were written, but these sources weren't read. Open them or replace them.

| Source | Concept |
|---|---|
| `de-haan-human-glycocode` | `building-sugar-trees` |
| `vocadlo-lysozyme-covalent-intermediate` | `lysozyme-mechanism` |
| `paddon-artemisinin-yeast` | `pathway-engineering` |
| `buchanan-functional-amyloids` | `useful-amyloid` |

### `sources:` lists that are probably wrong

A concept's list should name only records that really cover it. These don't, or weren't confirmed:

- `acid-base-catalysis`, `covalent-catalysis`, `metal-ion-catalysis`, `coenzyme-chemistry` name `ahern-biochemistry`. Its
  section 4.03 covers serine proteases and metalloproteases, and 6.01 covers thiamine pyrophosphate. No opened source was
  found for the three tricks in general or for vitamin B6 (pyridoxal phosphate).
- `shapes-of-dna` names `minchin-nucleic-acids`, which doesn't cover it. A 2022 review does: 10.3389/fgene.2022.959258.
- `dna-melting`: Minchin doesn't cover it. Ahern 8.07 covers annealing. `rna-hydroxyl` in Minchin isn't confirmed.
- `nitrogen-fixation` names Ahern, whose section 6.05 has no nitrogenase. Use `threatt-nitrogen-fixation-perspective`.
- `building-sugar-trees`: 10.1007/s10719-015-9626-2 may fit, but its text wasn't searched through.
- `protein-turnover` names Ahern, not confirmed. 10.1002/pmic.201700108 may fit.
- `metals-in-proteins`: Hay Mele covers iron and copper. For zinc add `ahern-biochemistry` (4.03) or `robinson-enzymes`.
- `isotope-tracing` names `johnson-photosynthesis`, where no passage on carbon-14 was found.
- `handling-iron`: Ahern only mentions transferrin. Ferritin in `hawaii-human-nutrition` isn't confirmed.

### How far the facts were checked

For units 20 to 31 the facts were looked up in open reviews and textbooks while writing. For units 32 to 38 the key claims
were looked up in open reviews first, but the finished sentences weren't compared with them again. For units 1 to 19 there
is no written record of such a check. The map's reader (step 3 below) has to judge all of them.

## Fundamentals of Biochemistry (Jakubowski and Flatt)

**Nothing in this map comes from the book, and nothing beyond nine open pages is cleared so far.**

- Nine pages can be used, and only for NonCommercial lessons: 1.1 to 1.4, 2.1, 2.2, 17.2, 17.3 and 31.1. They are labelled
  CC BY 4.0. Their record is `jakubowski-fundamentals-biochemistry-open-pages`. Look at the label on each page again first.
- Five more pages (8.1, 8.3, 13.3, 23.1 and 23.3) are labelled CC BY-SA 4.0, which can't go into a NonCommercial lesson. They
  wait for the second author, like the rest of the book.
- The rest of the book stays `ask-first` (`jakubowski-fundamentals-biochemistry`).
- One of the two authors has agreed, for their own part, to non-commercial use under CC BY-NC-SA 4.0. Lessons drafted with AI
  are fine with this author too, as long as someone has checked them for accuracy.
- The other author hasn't answered. The two authors' parts can't be separated cleanly, because both worked on most chapters.
  So don't try to clear the book page by page: apart from the nine open pages, wait until the other author agrees too.
- If the other author agrees, two conditions stay: the lessons are non-commercial, and each one is checked for accuracy
  before it is published. The agreement doesn't say who has to check. The safe reading is a person, not only AI readers.
- [Pull request 28](https://github.com/onyxtide/nemwer/pull/28) records this answer in the catalogue. Until it is merged, `main`
  still has the older list of 14 pages.
- Text under CC BY-NC-SA can only go into a lesson that is itself CC BY-NC-SA. Never mix it with CC BY-SA text.

Other traps with licences:

- `stollar-protein-structure` is cite-only: the article in PubMed Central (PMC7545034) says CC BY-NC-ND 4.0, although Crossref
  says CC BY 4.0. Pull request 28 corrects the record.
- `ahern-biochemistry` is non-commercial. Its chapter on nucleic acids is missing on LibreTexts.
- Citing a fact in your own words is fine from any reliable publication. Adapting text or pictures isn't.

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
- **Animals:** each animal belongs to one unit of one subject. The 38 here were agreed. The 3D models don't exist yet and
  are made by the design work, not by this subject.

## Next steps, in order

1. Write the 82 source records from the CSV, open the four unread sources, and correct the `sources:` lists above. Then
   `python3 sources/build.py check` and `uv run nemwer check biochemistry` should find no errors.
2. Fetch the branches of the other subjects and compare the links again.
3. Give the map to a fresh reader who sees only the sheet, as the guide says
   (`uv run nemwer sheet biochemistry map`), and record the filled form. Then repair everything in one go.
4. When `uv run nemwer check biochemistry --require reviewed` finds nothing, the pull request with the map can be merged.
   Ids of units, concepts and lessons never change after that, so rename before.
5. Write the lessons, one pull request for each unit. Begin with `life-in-water`. The guide has the steps, and
   `lessons/quantum-mechanics/the-cat-in-the-box` is the example.

## Looking things up

- Crossref (`api.crossref.org/works/<doi>`) answers "too many requests" when asked in parallel. Ask one at a time.
- Full texts with their own licence line: PubMed Central. Abstracts: PubMed. Open reviews by topic: Europe PMC.
- LibreTexts pages open with plain `curl`. NCBI Bookshelf shows a robot check.
- [sources/papers/biochemistry.csv](../sources/papers/biochemistry.csv) lists 1,102 open papers.
