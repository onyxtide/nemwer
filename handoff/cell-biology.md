# Cell biology: handoff

State on 24 December 2026. The curriculum map is written in full, passed first-round fixes (`769fe1d`) and a plain-language pass on the changed entries, and passes the automatic checks. Fourteen changed units plus `map` now await a fresh independent reader (the other 16 units still hold valid `ok` seals from the first review), so PR #17 isn't ready to merge yet. No lesson has been started.

## What is here

| Place | What it holds |
| --- | --- |
| [`curriculum/cell-biology/`](../curriculum/cell-biology/) | The whole map: `map.yaml` (`complete: true`), 30 units with 204 concepts, 140 planned lessons and 30 checkpoints, plus `review.yaml` (recorded via `nemwer record --by ai`) |
| `sources/records/` | 73 new source records on this branch (64 initial plus 9 added in `769fe1d`: 2 replacement animal-story sources and 7 sources for added concepts and fixes) |
| [`cell-biology/`](cell-biology/) | Five small helper scripts, described [below](#helper-scripts) |

The map has 20 concepts at foundations, 77 at core, 85 at advanced and 22 at expert. The YAML files are the only version to work on.

## Done

- The order of topics, with a level and needs for every concept. The topics were compared with the tables of contents of three standard textbooks (*Essential Cell Biology*, *Molecular Biology of the Cell*, *Molecular Cell Biology*), and reordered in `769fe1d` after the first independent review.
- A story for each of the 30 animals, written from the source that is named with it. The field `where` says which part was read.
- Every concept names at least one source.
- **First-round independent map review (`e3c08b9`).** Read by `reader-cellbio` (`20cf4b9b866697efaa0187cdca0c0dcd`): 26 `ok`, 0 `partly`, 5 `fix` (`seeing-cells`, `cells-on-the-move`, `growth-signals`, `ageing-cells`, `map`).
- **First-round fixes (`769fe1d`).** Applied by `author-cellbio` (`c737b31e8e56ffa720d90aebc44388e7`) across 14 unit files plus `map.yaml`:
  - `seeing-cells`: qualified the ~200 nm limit to an ordinary light microscope, added `super-resolution-microscopy` (STED, PALM, STORM, SIM), updated the glassfrog `where` field to include main-text paragraphs 3, 4 and 7, and updated `electron-microscope`.
  - `cells-on-the-move`: qualified `cilium` to eukaryotic cilia and flagella and distinguished bacterial and archaeal flagella.
  - `growth-signals`: replaced the cottonmouth source with the primary paper Cohen & Levi-Montalcini 1956 (`cohen-nerve-growth-snake-venom`, `PMC534252`, p. 571), and updated `stats-and-smads` needs from `receptor-tyrosine-kinase` to `signal-receptor` and `protein-switch`.
  - `ageing-cells`: replaced the storm-petrel source with Haussmann & Mauck 2008 (`haussmann-storm-petrel-telomeres`, `PMID 18071200`), reporting selective disappearance rather than lengthening with age, and qualified `replicative-limit` to most normal human body cells (somatic cells).
  - `map` and ordering/gaps: reordered units so `protein-switch`, `protein-sorting`, `molecular-chaperone`, `microtubule`, `centrosome`, `filament-turnover`, `actin-filament`, `prokaryotic-cytoskeleton`, `bacterial-envelope` and `smc-complexes` appear before concepts that need them; added `bacterial-envelope`, `molecular-chaperone`, `chloroplast-protein-import`, `prokaryotic-cytoskeleton`, `meiotic-segregation`, `super-resolution-microscopy` and `plasmodesmata`; updated cross-subject links (`biochemistry/atp`, `biochemistry/protein-folding`, `biochemistry/chaperones`, `biology/bacterial-cell`, `genetics/meiosis`).
- **Plain-language pass (24 December 2026).** Shortened and simplified changed unit summaries, concept summaries and lesson goals inside the 14 touched units into short everyday sentences with British spelling, keeping every accuracy qualifier, fact, source and link intact.
- `uv run --no-sync nemwer check cell-biology` finds 0 errors, 55 `map/waiting` warnings (links to sibling maps not yet in `main`), and 1 `review/map` todo listing only the 14 changed units plus `map`. The other 16 units still hold valid `ok` seals from `e3c08b9`.
- `python3 sources/build.py check` passes (rebuilding generated pages happens after merging).
- The check "Retracted papers and dead links" passed on pull request 17 prior to the latest fixes; CI will re-run it on push.

## Unfinished or unchecked

- **Fourteen changed units plus `map` await a fresh independent reader:** `the-cells-edge`, `across-the-membrane`, `protein-addresses`, `the-nucleus`, `vesicle-traffic`, `power-stations`, `repair-and-recycling`, `the-cells-skeleton`, `cells-on-the-move`, `cell-division`, `growth-signals`, `seeing-cells`, `holding-together`, `ageing-cells`, and `map`. `curriculum/cell-biology/review.yaml` must only be updated via `nemwer record`, never edited by hand. Until that re-review is recorded, `--require reviewed` fails as expected.
- **The summaries of the concepts were compared with sources only by authors and (for the first round) `reader-cellbio`.** The `sources` of a concept say where to look first. They don't prove every sentence, and the places in the books aren't noted.
- **Nine stories rest on the abstract alone:** `the-cells-edge`, `repair-and-recycling`, `go-or-wait`, `cell-death`, `measuring-cells`, `becoming-different`, `ageing-cells`, `rooms-without-walls`, `the-cell-as-a-system`.
- **Licences.** For 33 of the 34 initial papers behind concepts, the licence was compared with Crossref, Europe PMC or the article itself; `hutchison-minimal-genome` shows no open licence, and its record is gone since 27 December 2026. Of the 30 current story sources, 14 are `cite-only` (including the two replacement papers `cohen-nerve-growth-snake-venom` and `haussmann-storm-petrel-telomeres`). Of the 7 new concept/review records added in `769fe1d`, 6 are `CC-BY-4.0` and 1 (`turner-diversity-of-peptidoglycan`) is `CC-BY-3.0`, all `adapt`.
- The record `bergtrom-cell-molecular-biology` links to a sample of 57 pages. The complete book is at Minds@UW, see [Sources](#sources-worth-knowing). The guide allows changing the link after reading the licence there again.
- Links to biochemistry (`biochemistry/atp`, `biochemistry/protein-folding`, `biochemistry/chaperones`) and `biology/bacterial-cell` are now included as waiting links. Check their exact ids once those maps merge into `main`.

## Agreements with other subjects

These were agreed between the subjects' authors. The project owner did not decide them.

| Subject | It teaches | Cell biology teaches |
| --- | --- | --- |
| Genetics | DNA, chromosomes, transcription, translation, meiosis, mutation, repair in outline, enhancers, `genome-folding` (loops and enhancers), histone marks, DNA methylation, CRISPR, oncogenes and tumour suppressors as genes | Chromatin and packing, `nuclear-organisation`, `smc-complexes`, mitosis, `meiotic-segregation`, cell cycle, `cell-memory`, `cell-reprogramming`, cancer as a behaviour of cells |
| Biophysics | Diffusion, ion channels, Nernst potential, muscle contraction, super-resolution, cryo-EM, forces and motors as physics, phase separation as physics | Why every cell has a voltage, who carries what, light and electron microscopes, fluorescent labels, `super-resolution-microscopy`, flow cytometry, `cryo-tomography`, `biomolecular-condensate` |
| Biology | Signs and origin of life, many-celled life, microbes, viruses, the embryo as a whole, immunity, why ageing evolved | `cell`, `cell-theory`, `two-kinds-of-cell`, `cell-size`, `bacterial-envelope`, `prokaryotic-cytoskeleton`, `endosymbiosis`, `cell-differentiation`, `phagocytosis`, `morphogen`, `turing-pattern` (in tissues), `minimal-cell` |
| Biochemistry | ATP, enzymes, polymerases, metabolism, lipids and proteins as molecules, protein folding, chaperones | Where these things happen in the cell, `molecular-chaperone` |
| Neuroscience | Neuron, resting and action potential, synapse | `membrane-potential` in outline |
| Bioinformatics | How to analyse expression data | What is measured, as in `single-cell-sequencing` |
| Physics | `resolution-limit`, `voltage` | |

- **Links out of this map.** `needs`: `biochemistry/atp`, `biochemistry/protein-folding`, `biophysics/diffusion`, `biophysics/ion-channels`, `chemistry/molecular-polarity`, `genetics/crispr-cas9`, `genetics/dna-methylation`, `genetics/histone-marks`, `genetics/meiosis`, `genetics/oncogene`, `genetics/transcription`, `genetics/tumour-suppressor`. `related`: `biochemistry/atp`, `biochemistry/chaperones`, `biology/bacterial-cell`, `biology/natural-selection`, `biology/signs-of-life`, `biology/three-domains`, `biology/virus-structure`, `biophysics/cryo-em`, `biophysics/ion-channels`, `biophysics/muscle-contraction`, `biophysics/nernst-potential`, `biophysics/super-resolution`, `chemistry/ion`, `genetics/chromosome`, `genetics/dna-repair`, `genetics/dna-replication`, `genetics/enhancer`, `genetics/genome-folding`, `genetics/histone-marks`, `genetics/meiosis`, `genetics/translation`, `mathematics/surface-to-volume-ratio`, `physics/resolution-limit`, `physics/voltage`.
- **What was compared.** The links to and from genetics fit the map in pull request 7, in both directions and in level. The links to the other subjects fit the lists of ids that their authors had planned on 23 December. Compare again when their maps are merged, because a missing id then becomes an error here.
- **Links into this map.** Genetics links to `cell-cycle`, `cancer-cell`, `morphogen`, `cell-signalling`, `mitochondrion`, `endosymbiosis`, `cell-memory`, `chromatin`, `cell-reprogramming`, `ribosome`, `mitosis` and `cell-differentiation`. Biology links to the ids in its row above. Don't rename these.
- **Left out on purpose**, because another subject teaches it: muscle, nerve, immunity, gene expression, protein chemistry and metabolism (genetics covers meiosis overall; cell biology now covers `meiotic-segregation`). Proteomics, cell fusion and septins were left out too, and could be added.
- **Animals.** No two units of any subject may share one. The 30 in this map are taken. Given back and free for others: ostrich (engineering took it), sand-dollar, leopard-frog, amphiuma, emerald-rockcod, planarian (bioinformatics took it).

## Sources worth knowing

- **Start with** [`sources/subjects/cell-biology.md`](../sources/subjects/cell-biology.md). The list `sources/papers/cell-biology.csv` has 721 open papers, among them 18 explainers from Frontiers for Young Minds.
- **Bergtrom, *Cell and Molecular Biology*, 5th edition**, complete and CC BY 4.0: [basic edition](http://digital.library.wisc.edu/1793/94437) and [annotated edition](http://digital.library.wisc.edu/1793/94440). Only the printed edition is CC BY-NC-SA. It has slips in its history. Section 1.4, for example, says that Gurdon and Yamanaka transplanted frog nuclei together in 1962. Check names and years elsewhere.
- **Kimball's Biology** (`kimball-biology`, CC BY 3.0) is short and good for foundations.
- **NonCommercial books** (`dalton-fundamentals-cell-biology`, `wong-cells`, `leclair-cell-biology-genetics-biochemistry`): never in one lesson with CC BY-SA sources.
- **Compare a licence with the article itself.** Crossref can say CC BY where the article says CC BY-NC-ND.
- **Full texts** of open papers come most reliably from NCBI (`efetch` with `db=pmc`). The full-text address of Europe PMC answered with errors.
- **For unit 29**, `first-and-made-cells`: the cell with 473 genes is in `kimball-biology` 5.9, and `garner-principles-synthetic-biology` explains minimal cells. The study itself (doi 10.1126/science.aad6253) and "Evolution of a minimal cell" (doi 10.1038/s41586-023-06288-x) aren't in our paper lists. A preprint of July 2026 on a cell built from parts (doi 10.64898/2026.07.01.735724) may only appear in a step with `unsettled: true`.

### Care with two units

- `uninvited-guests` explains what happens in the cell, and nothing that would help to make a microbe more dangerous.
- `cell-death` avoids the word "suicide".

## Helper scripts

They change nothing in the repository, and need nothing but Python, `curl` and, for `xlinks.py`, the environment of this repository.

- `epmc.py find "query" [n]`, `epmc.py doi <doi>`, `epmc.py text <PMCID> <file>`: search Europe PMC and save an open full text.
- `manytext.py <list.tsv> <folder>`: save many full texts at once.
- `kw.py <file> <regex>`: print the sentences around each match.
- `lic.py <record id>...`: show what Crossref, Europe PMC and the article say about the licence, and any notice of a retraction.
- `uv run python handoff/cell-biology/xlinks.py <branch> <subject>`: compare the links between cell biology and the map on another branch, in both directions. Without arguments, it lists all links to other subjects.

## Next steps, in order

1. Give the updated map sheet (`uv run --no-sync nemwer sheet cell-biology map`) to a fresh independent reader to review the 14 changed units plus `map`.
2. Record the review with `uv run --no-sync nemwer record cell-biology <sheet.yaml> --by ai`, mend anything still marked `fix`, and repeat until `uv run --no-sync nemwer check cell-biology --require reviewed` finds nothing.
3. Remove `handoff/cell-biology.md` and `handoff/cell-biology/` when they are no longer needed, and merge pull request 17 on its own. After the merge, ids must never change.
4. Write the lessons unit by unit, starting with `first-look-at-cells` (`meet-the-cell`, `why-cells-are-small`, `two-ways-to-build-a-cell`, `one-body-many-cells` and the checkpoint), with one pull request per unit. [`lessons/quantum-mechanics/the-cat-in-the-box`](../lessons/quantum-mechanics/the-cat-in-the-box/) is the example to follow.
5. Give each lesson to its three independent readers and check its references before it is merged.
6. Confirm the waiting links to biochemistry, biology, biophysics, chemistry, genetics, mathematics and physics as their maps merge into `main`.
