# Handoff: bioinformatics

Written on 2026-12-23, when work on this subject stopped. No unit file, no lesson and no 3D model exists yet. What exists is a
complete plan in plain text and the source records behind it.

| | State |
|---|---|
| Source records | 119 new files in `sources/records/`. `python3 sources/build.py check` finds nothing wrong. |
| Curriculum map | Planned to the last concept in [bioinformatics-map.md](bioinformatics-map.md). Not in the map format, not checked, not reviewed. |
| Lessons | None started. |
| Project files | Nothing of this subject is in the shared project folder. |

## What is done

- **The plan of the map:** 32 units, 221 concepts and 147 lessons, from letters in a text file (foundations) to language models of
  proteins (expert). Every unit has a question, a summary, an animal with its story and source, its concepts, lessons and checkpoint.
- **The animal stories:** the numbers in all 32 were compared with the abstract or the passage of the paper named beside them. The one
  open point is under “Not checked yet”.
- **The new records:** 45 topic reviews were started and three of them dropped because the plan doesn't use them. The rest are papers
  about the animals, open papers on methods that the textbooks don't cover, three papers about public databases, and Pfungst's book on
  Clever Hans. Licences of the reviews were compared between Crossref and Europe PMC. Papers without an open licence, or with a
  no-derivatives one, are marked `cite-only`.

## What is not checked yet

- 19 concepts have a source with a question mark in the plan. Open the source and confirm it, or choose another:
  `hamming-distance`, `binary-search`, `recursion`, `genome-coordinates`, `coverage-gaps`, `dot-plot`, `affine-gap-penalty`,
  `search-sensitivity`, `rooting-a-tree`, `mapping-quality`, `genotype-likelihood`, `variant-effect-prediction`,
  `structure-comparison`, `homology-modelling`, `rarefaction`, `gene-essentiality`, `runs-of-homozygosity`,
  `whole-genome-alignment`, `zero-shot-variant-scoring`.
- For the other concepts, the source was chosen from its contents, its abstract or a reading of the text. That is enough for a map, but every
  claim in a lesson still has to be looked up in the opened source.
- The poodle's story says that the genome stayed in more than a million pieces. That number is in `hal-00303768`, which wasn't opened.
- `letters-into-bits` still needs a summary in full sentences.
- The word limits were kept by eye. Only `nemwer check` can confirm them.
- 118 of the 119 new records say `ai_terms: not-checked`: nobody has looked at the terms of their publishers on AI yet.
- `perez-ucsc-genome-browser` was added for the concept `genome-browser`, but the plan doesn't name it there yet.
- 13 generated source pages are older than the data. Rebuild them with `python3 sources/build.py` after merging, not in this branch.

## Agreements with other subjects

- **Biophysics** was told that bioinformatics teaches `structure-prediction`, `coevolving-positions`, `prediction-confidence` (all
  advanced) and `alternative-conformations` (expert), and links to these ids. Don't rename them. Biophysics teaches `conformational-ensemble`.
- **Genetics** teaches how DNA works and how sequencing works. It was promised our concept ids once the map passes the check, and hasn't got them.
- **Cell biology** teaches what is measured in a single cell. The analysis of the data belongs here.
- **Mathematics** teaches algorithms, computational complexity, dynamic programming, multiple comparisons, the bootstrap, confounding,
  overfitting, classification, principal component analysis, neural networks and the attention mechanism. **Biology** teaches parsimony,
  the molecular clock, homology, long-branch attraction, incomplete lineage sorting, ancestral states, pseudoreplication and
  experimental design. **Chemistry** teaches the mass spectrum. We link to these and don't teach them again.
- **Needs from other subjects**, which must exist there under these ids: `biology/molecular-clock`; `genetics/coalescent`,
  `crossing-over`, `dna-methylation`, `genetic-code`, `rna-splicing`, `transcription`; `mathematics/attention-mechanism`,
  `bayesian-inference`, `differential-equation`, `maximum-likelihood`, `multiple-comparisons`, `neural-networks`. The levels of the
  genetics concepts were not known here. A concept can't need one of a harder level.
- **Animals:** no two units of any subject may share one. Ours are the 32 in the plan.
  - `horse` (Clever Hans) is also still on the list of neuroscience, although neuroscience gave it to us. Settle this before
    the second of the two maps is merged, because the check refuses the same animal twice.
  - Mathematics uses the same penguin data with another penguin. Two records with the same DOI are refused, so look for an existing
    record of `horst-palmer-penguins` before merging.

## Known traps

- `mehta-introduction-bioinformatics` has mistakes, so don't copy these points: it says that a positive log-odds score means “by chance” (it is the
  other way round), and that N50 and L50 should both be large. Its k-mer lists don't agree with each other. It gives log2(0.02/1.1) as −41 (it is
  about −5.8) and calls a change from 2 to 10 a two-fold one of 1. Its Benjamini–Hochberg table doesn't fit its p-values, and it lets
  transcription start at the start codon, where it means translation.
- `hendrix-applied-bioinformatics` answers scripts with an error (403). It was read through a search service. Its chapters are at
  `https://open.oregonstate.education/appliedbioinformatics/chapter/chapter-1/` and so on.
- The single-cell book (`amezquita-…`) now lives at `https://bioconductor.org/books/release/scrapbook/`.
- `sauter-…`, `seshasayee-…` and `oneil-…` are non-commercial, and so is `qiu-yak-genome`. Never mix them with a CC BY-SA source in one lesson.
- Clever Hans: 98 % and 8 % belong to the test with numbers on cards, not to sums. With sums he was right in 29 of 31 tries when the
  answer was known to the people, and in 3 of 31 when it wasn't.

## Next steps, in order

1. Read `docs/subject-guide.md`, then [the plan](bioinformatics-map.md).
2. Confirm or replace the 19 sources with a question mark, and settle the poodle's number.
3. Turn the plan into `curriculum/bioinformatics/map.yaml` (with `complete: true`) and one file for each unit. A small script that reads the
   plan can do most of it. The pattern is `curriculum/quantum-mechanics/first-look.yaml`.
4. Run `uv run nemwer check bioinformatics` and `python3 sources/build.py check` until both find nothing.
5. Give the map's review sheet to an independent reader who hasn't seen the plan, record the answers with `nemwer record`, and repair what
   they found.
6. Open the map as its own pull request, and send genetics the concept ids.
7. Write the lessons unit by unit, one pull request for each unit, starting with `life-as-text`. Each lesson needs its three independent
   readers and a check of its references before `uv run nemwer check bioinformatics/<lesson> --require reviewed` passes.
8. Remove the two handoff files when the map is merged.
