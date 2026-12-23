# Handoff: genetics

State on 23 December 2026. Branch `claude/project-thread-fopr9z`, [pull request 7](https://github.com/onyxtide/nemwer/pull/7), a draft that hasn't been merged. Start with [docs/subject-guide.md](../docs/subject-guide.md), which holds the whole way of working.

## Done

- **The curriculum map** in `curriculum/genetics/`: 25 units, 188 concepts, 119 lessons and 25 checkpoints, from traits and alleles to genes that cheat. Every unit has an animal with a true story and a source record.
- **One independent reading of the whole map**, recorded in `curriculum/genetics/review.yaml`. All 25 stories follow from their sources. 20 units passed, 5 parts needed a fix.
- **Everything the reader found has been changed**, in one go, together with the small remarks that clearly helped:
  - new concepts `end-joining`, `testing-a-ratio` (chi-squared test), `rna-sequencing` and `genetic-privacy`, the last three with a lesson of their own;
  - genomic imprinting no longer says "always", and names tissues;
  - heritability in the broad and the narrow sense, and the narrow one in the breeder's equation;
  - the elephant's story no longer claims that large animals don't get cancer more often, because two studies of 2025 found that they do (doi 10.1158/2159-8290.CD-24-0573 and 10.1073/pnas.2422861122).

## Unfinished or unchecked

- **The changed units haven't been read again.** These 18 and the map as a whole need a new independent reader: shuffling-the-deck, beyond-simple-ratios, inheritance-and-sex, genes-in-families, reading-a-gene, errors-and-repairs, genes-on-the-move, tools-of-genetics, what-your-dna-says, memory-of-cells, selection-and-chance, many-genes-one-trait, whole-genomes, cancer-genetics, rewriting-genes, histories-in-genomes, from-association-to-cause, genes-that-cheat.
- **The check on pull request 7 is red, and only for that reason.** It runs `nemwer check --require reviewed`. Without `--require reviewed` there is nothing to fix.
- Eleven summaries are one to five words longer than the 25 that the style asks for. That is a warning, not an error. Shorten them before the new reading, because each change needs another one.
- 17 concepts, nearly all advanced or expert, have no `sources` yet: base-editing, fine-mapping, expression-qtl, deep-mutational-scanning, omnigenic-model, fluctuation-test, functional-dna, de-novo-gene, driver-mutation, clonal-evolution, mutational-signature, genetic-conflict, transposon-silencing, b-chromosome, programmed-dna-elimination, supergene, sex-chromosome-evolution. The reader found their summaries true. Find a source before writing their lessons. Open reviews that may help are listed below.
- **No lesson is written.** For unit 1 there are the evidence, a plan for four lessons and the checkpoint, and the five pictures of the first lesson, all in [genetics/unit-1-plan.md](genetics/unit-1-plan.md). Neither plan nor pictures have been checked by anybody else.
- Five new source records are in `sources/records/`: `lowe-transcriptomics-technologies` and `edge-genetic-privacy-genealogy-uploads` for the map, `abbott-mendel-plant-hybrids`, `yokoyama-tyrosinase-albino-mice` and `goel-abo-blood-group` for unit 1.

## Next steps, in order

1. Shorten the long summaries, if you want to change anything in the map at all.
2. `uv run nemwer sheet genetics map > build/sheets/genetics/map.md`, and give it to a fresh agent with the brief from the guide. It asks only for the parts that changed. Record the answer with `uv run nemwer record genetics build/sheets/genetics/map.yaml --by ai`. Repeat until `uv run nemwer check genetics --require reviewed` passes.
3. Fetch main and look for animals or ids that clash with maps merged meanwhile. Then mark pull request 7 ready. The owner of the repository merges.
4. Write unit 1 after the plan, in a pull request of its own. Take `handoff/` out of the branch when it has served its purpose.
5. Give each lesson three independent readers (questions, sources, reading), and check every reference.
6. Go on unit by unit, in the order of `map.yaml`. The lessons of unit 1 can serve as the standard for the rest.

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

- Tell what changed since a story was written. The fox experiment is a lesson about its critics too (Lord and others, doi 10.1016/j.tree.2019.10.011). An odd number of chromosomes alone doesn't explain why mules are infertile. Short legs in dogs also come from a second extra copy, on chromosome 12 (doi 10.1073/pnas.1709082114).
- Lessons never interpret anybody's test results, and give no medical advice. The paper on genetic privacy describes attacks on databases. Keep those methods out of the lesson.
- Leave out sources whose record says that permission is needed.
- Check these again when their lessons are written, because no source was opened for them yet: who forbids germline editing, how much of the genome matters, whether structural variants change more letters than single ones, how old the oldest readable DNA is.
- Online Open Genetics 1.6 says that genome size grows with complexity. Kimball 10.4 and our map say that it hardly does.

Open reviews (CC BY) found for the advanced units, not read yet. `python3 sources/build.py record <doi>` starts a record: 10.1146/annurev-genet-111523-102651, 10.1146/annurev-genet-111523-102603, 10.1146/annurev-genet-111523-102413, 10.1146/annurev-genet-111523-102124, 10.1146/annurev-genet-072920-013842, 10.1146/annurev-genom-120822-105708, 10.1146/annurev-genom-021623-081639, 10.1146/annurev-genom-120120-081921, 10.1146/annurev-genom-121222-120601, 10.1146/annurev-genom-111723-103557, 10.1146/annurev-genom-120121-101149, 10.1146/annurev-genom-111221-103208, 10.1146/annurev-genom-112921-123710, 10.1098/rsob.210074, 10.1098/rsob.180181, 10.1098/rsob.180267, 10.3389/fgene.2020.00424, 10.3389/fgene.2022.920390, 10.1093/genetics/iyab178, 10.1093/genetics/iyab134, 10.1093/genetics/iyad036, 10.3390/genes11111239, 10.7554/elife.83364.

## Helpers

In `handoff/genetics/tools/`, none of them needed by the repository:

- `fetch_libre.py <address> <folder>` keeps the text of a LibreTexts book page by page, `pmc.py <folder> PMC123 …` that of open papers.
- `find.py <words> [books]` searches those texts. It expects them in `handoff/genetics/src/`, in folders named as in its list. That folder is ignored by git. Don't commit the texts of others.
