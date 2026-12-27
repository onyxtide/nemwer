# Handoff: genetics

State on 24 December 2026. Branch `claude/project-thread-fopr9z`, [pull request 7](https://github.com/onyxtide/nemwer/pull/7), ready for the repository owner to merge. Start with [docs/subject-guide.md](../docs/subject-guide.md), which holds the whole way of working.

## Done

- **The curriculum map** in `curriculum/genetics/`: 25 units, 188 concepts, 119 lessons and 25 checkpoints, from traits and alleles to genes that cheat. Every unit has an animal with a true story and a source record.
- **All 26/26 parts passed independent AI reading** (25 units + `map`), recorded in `curriculum/genetics/review.yaml`. `uv run --no-sync nemwer check genetics --require reviewed` exits `0` with no errors (`59 to think about`: 54 `map/waiting` warnings and 5 `style/long` warnings).
- **Changes after the earliest reading** (`e0fb7d3`, prior to the swarm rounds below):
  - new concepts `end-joining`, `testing-a-ratio` (chi-squared test), `rna-sequencing` and `genetic-privacy`, the last three with a lesson of their own;
  - genomic imprinting no longer says "always", and names tissues;
  - heritability in the broad and the narrow sense, and the narrow one in the breeder's equation;
  - the elephant's story no longer claims that large animals don't get cancer more often, because two studies of 2025 found that they do (doi `10.1158/2159-8290.CD-24-0573` and `10.1073/pnas.2422861122`).
- **Independent review rounds and conversation IDs** (audit Finding 11; also posted on PR #7):
  - **First reader** (`5fc6327`, 23 December 2026): `reader-genetics` (`b6bcababc4184fc0cdd59d27f3b856f3`) — checked the 19 changed/unsealed parts (18 units + `map`); 9 `ok` (including `map`) and 10 `fix` (leaving 16 `ok` and 10 `fix` overall).
  - **Repair author** (`86a5149`, 23 December 2026): `author-genetics` (`ee5489e429f5d8291cc8ca0e67329e74`) — repaired all 10 `fix` units (`shuffling-the-deck`, `beyond-simple-ratios`, `reading-a-gene`, `errors-and-repairs`, `genes-on-the-move`, `tools-of-genetics`, `selection-and-chance`, `many-genes-one-trait`, `cancer-genetics`, `rewriting-genes`) and 2 source records (`kyrou-gene-drive-doublesex.yaml`, `sutton-chromosome-group-brachystola.yaml`).
  - **Second reader** (`f0405d2`, 24 December 2026): `reader-genetics-2` (`ed30e12a5b4d30e79e5a007298122515`) — re-read all 10 repaired units; 10/10 `ok` (26/26 `ok` overall).

## Unfinished or unchecked

- **17 concepts have empty `sources`** (mostly advanced or expert): `base-editing`, `fine-mapping`, `expression-qtl`, `deep-mutational-scanning`, `omnigenic-model`, `fluctuation-test`, `functional-dna`, `de-novo-gene`, `driver-mutation`, `clonal-evolution`, `mutational-signature`, `genetic-conflict`, `transposon-silencing`, `b-chromosome`, `programmed-dna-elimination`, `supergene`, `sex-chromosome-evolution`. The readers found their summaries true, so per the 24 December 2026 audit they do not block merging PR #7, but sources must be added before writing their lessons. Open reviews that may help are listed below.
- **5 `style/long` warnings remain** (26–30 words, down from 11 noted in the earlier handoff: `from-association-to-cause.yaml:21`, `genes-that-cheat.yaml:59`, `inheritance-and-sex.yaml:21`, `inheritance-and-sex.yaml:49`, `memory-of-cells.yaml:50`), plus **54 `map/waiting` warnings** for links to concepts in maps not yet merged. Do **not** edit the map now: shortening summaries or applying the audit's plain-language refinements (Finding 6) would invalidate the approved review seals. Apply both when writing the lessons.
- **Optional human spot-check** (audit Finding 11): `review.yaml` records `by: ai` without individual reader names. Reading 3 random units with `uv run nemwer sheet genetics map --everything` is recommended as a spot-check.
- **No lesson is written.** For unit 1 there are the evidence, a plan for four lessons and the checkpoint, and the five pictures of the first lesson, all in [genetics/unit-1-plan.md](genetics/unit-1-plan.md). Neither plan nor pictures have been checked by anybody else. **Keep `handoff/genetics/`** — do not delete its files when merging PR #7.
- **Papers come only from [our paper lists](../sources/papers/README.md)** since 27 December 2026. Three papers of the plan for unit 1 aren't in them, so their records are gone, and [the plan](genetics/unit-1-plan.md) says what to use instead. Three ideas of the map had only such papers. `genetic-rescue` and `genetic-privacy` have [new sources](sources.md#where-the-sources-explain-an-idea), and `variant-effect-prediction` [has none now](sources.md#ideas-without-a-source).

## Next steps, in order

1. The owner reviews and merges PR #7 (optionally spot-checking 3 random units via `uv run nemwer sheet genetics map --everything`). Leave `curriculum/genetics/` untouched until merge so all 26 review seals stay valid, and **keep `handoff/genetics/`** (it holds the unit 1 plan and pictures).
2. After merging PR #7, run `python3 sources/build.py` on `main` to regenerate the source catalogue pages.
3. Add sources for the 17 concepts with empty `sources` before writing their lessons (see the open CC BY reviews below).
4. Write unit 1 after [genetics/unit-1-plan.md](genetics/unit-1-plan.md), in a pull request of its own. Apply the plain-language refinements and resolve the 5 `style/long` wording lengths when writing lessons.
5. Give each lesson three independent readers (questions, sources, reading), and check every reference.
6. Go on unit by unit, in the order of `map.yaml`. The lessons of unit 1 can serve as the standard for the rest. Take `handoff/genetics/` out only after it has served its purpose.

## Agreements with other subjects

Other maps link to these ids, so keep them: dna-carries-genes, double-helix, dna-replication, transcription, rna-splicing, genetic-code, translation, chromosome, meiosis, crossing-over, mutation, dna-repair, transposable-element, horizontal-gene-transfer, operon, enhancer, rna-interference, dna-methylation, histone-marks, genomic-imprinting, x-inactivation, allele-frequency, hardy-weinberg, genetic-drift, gene-flow, selection-coefficient, neutral-theory, coalescent, linkage-disequilibrium, heritability, genome-wide-association, polygenic-score, genome-size, structural-variant, ancient-dna, dna-sequencing, pcr, recombinant-dna, crispr-cas9, gene-drive, gene-therapy, hox-genes, oncogene, tumour-suppressor.

| Subject | What was agreed |
| --- | --- |
| Biology | teaches natural selection, evolution, fitness, bacteria and viruses. We link to them |
| Cell biology | teaches mitosis, the cell cycle, ribosome, chromatin, telomeres and single-cell sequencing. `transcription` stays at core or easier; `dna-methylation`, `histone-marks`, `oncogene` and `tumour-suppressor` at advanced or easier |
| Bioinformatics | teaches files, alignment, assembly, variant calling and the analysis of expression data. We teach how sequencing works |
| Mathematics | its ids are final. We use them for probability, the chi-squared test and variance |
| Biochemistry | was asked who teaches the chemistry of DNA and RNA, and hasn't answered. We assume that it does |
| Agriculture, medicine, pharmacology | breeding, genetic diseases and genes in drug response are theirs |

`rna-sequencing` is new and hasn't been mentioned to bioinformatics or cell biology yet.

## Notes for the lessons

- Tell what changed since a story was written. The fox experiment is a lesson about its critics too (Lord and others, doi 10.1016/j.tree.2019.10.011). An odd number of chromosomes alone doesn't explain why mules are infertile. Short legs in dogs also come from a second extra copy, on chromosome 12 (doi 10.1073/pnas.1709082114). Neither of these two papers is in our lists, so a lesson needs a listed paper or a textbook for what they say.
- Lessons never interpret anybody's test results, and give no medical advice. The paper on genetic privacy describes attacks on databases. Keep those methods out of the lesson.
- Leave out sources whose record says that permission is needed.
- Check these again when their lessons are written, because no source was opened for them yet: who forbids germline editing, how much of the genome matters, whether structural variants change more letters than single ones, how old the oldest readable DNA is.
- Online Open Genetics 1.6 says that genome size grows with complexity. Kimball 10.4 and our map say that it hardly does.

Open reviews (CC BY) from our paper lists for the advanced units, not read yet. `python3 sources/build.py record <doi>` starts a record: 10.1146/annurev-genet-111523-102651, 10.1146/annurev-genet-072920-013842, 10.1146/annurev-genom-120120-081921, 10.1146/annurev-genom-121222-120601, 10.1146/annurev-genom-111723-103557, 10.1146/annurev-genom-120121-101149, 10.1146/annurev-genom-111221-103208, 10.1146/annurev-genom-112921-123710, 10.3389/fgene.2020.00424, 10.3389/fgene.2022.920390, 10.1093/genetics/iyab178, 10.1093/genetics/iyab134, 10.1093/genetics/iyad036, 10.3390/genes11111239, 10.7554/elife.83364.

## Helpers

In `handoff/genetics/tools/`, none of them needed by the repository:

- `fetch_libre.py <address> <folder>` keeps the text of a LibreTexts book page by page, `pmc.py <folder> PMC123 …` that of open papers.
- `find.py <words> [books]` searches those texts. It expects them in `handoff/genetics/src/`, in folders named as in its list. That folder is ignored by git. Don't commit the texts of others.
