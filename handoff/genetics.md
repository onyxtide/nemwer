# Handoff: genetics

State on 27 December 2026. The map is on `main` since 25 December ([pull request 7](https://github.com/onyxtide/nemwer/pull/7)). Start with [docs/subject-guide.md](../docs/subject-guide.md), which holds the whole way of working.

## Done

- **The curriculum map** in `curriculum/genetics/`: 25 units, 189 concepts, 119 lessons and 25 checkpoints, from traits and alleles to genes that cheat. Every unit has an animal with a true story and a source record.
- **All 26 parts have passed independent AI reading** (25 units and `map`, the list as a whole), recorded in `curriculum/genetics/review.yaml`. `uv run nemwer check genetics --require reviewed` finds no errors and 35 things to think about: 18 concepts without a source, 14 links to ideas of maps that aren't merged yet, and 3 long summaries.
- **Changes after the earliest reading** (`e0fb7d3`, before the rounds below):
  - new concepts `end-joining`, `testing-a-ratio` (chi-squared test), `rna-sequencing` and `genetic-privacy`, the last three with a lesson of their own;
  - genomic imprinting no longer says "always", and names tissues;
  - heritability in the broad and the narrow sense, and the narrow one in the breeder's equation;
  - the elephant's story no longer claims that large animals don't get cancer more often, because two studies of 2025 found that they do (doi `10.1158/2159-8290.CD-24-0573` and `10.1073/pnas.2422861122`).
- **Independent review rounds and conversation IDs** (audit Finding 11; also posted on PR #7):
  - **First reader** (`5fc6327`, 23 December 2026): `reader-genetics` (`b6bcababc4184fc0cdd59d27f3b856f3`) — checked the 19 changed/unsealed parts (18 units + `map`); 9 `ok` (including `map`) and 10 `fix` (leaving 16 `ok` and 10 `fix` overall).
  - **Repair author** (`86a5149`, 23 December 2026): `author-genetics` (`ee5489e429f5d8291cc8ca0e67329e74`) — repaired all 10 `fix` units (`shuffling-the-deck`, `beyond-simple-ratios`, `reading-a-gene`, `errors-and-repairs`, `genes-on-the-move`, `tools-of-genetics`, `selection-and-chance`, `many-genes-one-trait`, `cancer-genetics`, `rewriting-genes`) and 2 source records (`kyrou-gene-drive-doublesex.yaml`, `sutton-chromosome-group-brachystola.yaml`).
  - **Second reader** (`f0405d2`, 24 December 2026): `reader-genetics-2` (`ed30e12a5b4d30e79e5a007298122515`) — re-read all 10 repaired units; 10/10 `ok` (26/26 `ok` overall).
  - **New readers on 27 December 2026** for the 18 units with [a new story](#the-animals-stories) and the list as a whole: ten units passed at once, eight after a repair. `reading-a-gene` has a new concept since then, `cap-and-tail`.

## Unfinished or unchecked

- **18 concepts have no source** (mostly advanced or expert): `base-editing`, `fine-mapping`, `expression-qtl`, `deep-mutational-scanning`, `variant-effect-prediction`, `omnigenic-model`, `fluctuation-test`, `functional-dna`, `de-novo-gene`, `driver-mutation`, `clonal-evolution`, `mutational-signature`, `genetic-conflict`, `transposon-silencing`, `b-chromosome`, `programmed-dna-elimination`, `supergene`, `sex-chromosome-evolution`. The readers found their summaries true, but each needs a source before its lesson is written. Open reviews that may help are listed below.
- **3 summaries are longer than 25 words:** `genes-that-cheat.yaml:59`, `inheritance-and-sex.yaml:21` and `inheritance-and-sex.yaml:49`. Shorten them when you write their lessons, because a changed summary needs a new reader.
- **Optional human spot-check** (audit Finding 11): `review.yaml` records `by: ai` without individual reader names. Reading 3 random units with `uv run nemwer sheet genetics map --everything` is recommended as a spot-check.
- **No lesson is written.** For unit 1 there are the evidence, a plan for four lessons and the checkpoint, and the five pictures of the first lesson, all in [genetics/unit-1-plan.md](genetics/unit-1-plan.md). Neither plan nor pictures have been checked by anybody else, so **keep `handoff/genetics/`** until the lessons are there.
- **Papers come only from [our paper lists](../sources/papers/README.md)** since 27 December 2026. Three papers of the plan for unit 1 aren't in them, so their records are gone, and [the plan](genetics/unit-1-plan.md) says what to use instead. Three ideas of the map had only such papers. `genetic-rescue` and `genetic-privacy` have [new sources](sources.md#where-the-sources-explain-an-idea), and `variant-effect-prediction` [has none now](sources.md#ideas-without-a-source).

## The animals' stories

Since 27 December 2026 every story rests on a listed paper or an open textbook. 18 units got a new one, each read again by an independent reader:

- **Six have a new animal:** `shuffling-the-deck` meadow grasshopper, `what-your-dna-says` house sparrow, `genes-in-families` marbled newt, `from-association-to-cause` brown Norway rat, `switching-genes` a champion polo mare, and `tools-of-genetics` giant mouse.
- **Twelve keep theirs, with another source:** `alleles-in-populations`, `beyond-simple-ratios`, `cancer-genetics`, `errors-and-repairs`, `genes-build-bodies`, `genes-on-the-move`, `histories-in-genomes`, `maps-of-genes`, `memory-of-cells`, `reading-a-gene`, `selection-and-chance` and `whole-genomes`.

`where` in each unit names the place in the source.

## Next steps, in order

1. Find a source for the 18 concepts that have none before their lessons are written (see the open CC BY reviews below).
2. Write unit 1 after [genetics/unit-1-plan.md](genetics/unit-1-plan.md), in a pull request of its own.
3. Give each lesson three independent readers (questions, sources, reading), and check every reference.
4. Go on unit by unit, in the order of `map.yaml`. The lessons of unit 1 can serve as the standard for the rest. Take `handoff/genetics/` out once it has served its purpose.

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

- Tell what changed since a story was written. The fox experiment is a lesson about its critics too (Lord and others, doi 10.1016/j.tree.2019.10.011). Their paper isn't in our lists, so a lesson needs a listed paper or a textbook for what it says. An odd number of chromosomes alone doesn't explain why mules are infertile.
- Lessons never interpret anybody's test results, and give no medical advice. The paper on genetic privacy describes attacks on databases. Keep those methods out of the lesson.
- Leave out sources whose record says that permission is needed.
- Check these again when their lessons are written, because no source was opened for them yet: who forbids germline editing, how much of the genome matters, whether structural variants change more letters than single ones, how old the oldest readable DNA is.
- Online Open Genetics 1.6 says that genome size grows with complexity. Kimball 10.4 and our map say that it hardly does.

### What the last readers left for the lessons

Their whole notes stand in [`review.yaml`](../curriculum/genetics/review.yaml). A paper that they name may be outside our lists. The most important ones:

| Unit | For its lessons |
| --- | --- |
| `maps-of-genes` | `recombination-frequency` should name the test cross. Male fruit flies have no crossing over, so the hybrid parent is a female |
| `reading-a-gene` | Don't repeat Kimball's guess that we make ten times more proteins than we have genes |
| `switching-genes` | The genes of an operon are copied into one shared RNA. Keep the "can" in the lesson on folded DNA. Bergtrom's book names Yamanaka beside Gurdon for the frogs of 1962, so take that part from elsewhere |
| `what-your-dna-says` | The fingerprints of 1987 were bands, not the lengths at about twenty places that make a profile today |
| `memory-of-cells` | One lesson should come back to the cat, and say why two animals with the same DNA can look different |
| `alleles-in-populations` | No concept says how variety is measured. The panthers still gained after five generations, so show "may fade" with another case |
| `selection-and-chance` | No concept teaches the clue of the story, that one gene stands out from the rest. A sentence in `selective-sweep` could do it |
| `cancer-genetics` | The question rests on size, which no summary names. Most of the elephant's extra copies seem to help p53, so don't picture 40 brakes |
| `histories-in-genomes` | Leave open why the island mammoths died out |
| `from-association-to-cause` | A broken copy shows which gene matters, not which of the linked changes |
| `whole-genomes` | Keep "is thought to" for the lungfish, because its number goes back to an old measurement |

The reader of the whole list missed a few ideas for later years: traits that show only past a threshold, traits that change together under selection, genes that make up for each other, and how the gene behind a rare disorder is found.

### Open reviews

These reviews (CC BY) from our paper lists are for the advanced units. Only 10.3389/fgene.2020.00424 was opened so far. Like `allayee-systems-genetics-complex-traits`, which has a record already, it explains fine-mapping and the way from a place to a gene. `python3 sources/build.py record <doi>` starts a record: 10.1146/annurev-genet-111523-102651, 10.1146/annurev-genet-072920-013842, 10.1146/annurev-genom-120120-081921, 10.1146/annurev-genom-121222-120601, 10.1146/annurev-genom-111723-103557, 10.1146/annurev-genom-120121-101149, 10.1146/annurev-genom-111221-103208, 10.1146/annurev-genom-112921-123710, 10.3389/fgene.2020.00424, 10.3389/fgene.2022.920390, 10.1093/genetics/iyab178, 10.1093/genetics/iyab134, 10.1093/genetics/iyad036, 10.3390/genes11111239, 10.7554/elife.83364.

## Helpers

In `handoff/genetics/tools/`, none of them needed by the repository:

- `fetch_libre.py <address> <folder>` keeps the text of a LibreTexts book page by page, `pmc.py <folder> PMC123 …` that of open papers.
- `find.py <words> [books]` searches those texts. It expects them in `handoff/genetics/src/`, in folders named as in its list. That folder is ignored by git. Don't commit the texts of others.
