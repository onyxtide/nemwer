# Cell biology: handoff

State on 23 December 2026. The curriculum map is written in full and passes the automatic checks. No independent reader has seen it yet, so it isn't ready to merge. No lesson has been started.

## What is here

| Place | What it holds |
| --- | --- |
| [`curriculum/cell-biology/`](../curriculum/cell-biology/) | The whole map: `map.yaml` (`complete: true`) and 30 units with 197 concepts, 137 planned lessons and 30 checkpoints |
| `sources/records/` | 64 new source records: 30 for the animal stories, 34 for papers and reviews behind single concepts |
| [`cell-biology/`](cell-biology/) | Five small helper scripts, described [below](#helper-scripts) |

The map has 20 concepts at foundations, 72 at core, 83 at advanced and 22 at expert. The YAML files are the only version to work on.

## Done

- The order of topics, with a level and needs for every concept. The topics were compared with the tables of contents of three standard textbooks (*Essential Cell Biology*, *Molecular Biology of the Cell*, *Molecular Cell Biology*).
- A story for each of the 30 animals, written from the source that is named with it. The field `where` says which part was read.
- Every concept names at least one source.
- `uv run nemwer check cell-biology` finds nothing to fix. It lists 47 warnings, all about links to maps that aren't in `main` yet, and one review to do.
- `uv run pytest` and `python3 sources/build.py check` pass. The second one says that 14 generated pages are older than the data. That is expected: they are rebuilt after merging.

## Unfinished or unchecked

- **No independent reader has seen the map.** There is no `curriculum/cell-biology/review.yaml`, so the check `--require reviewed` in this pull request fails. That is correct, and the file must only be made by `nemwer record`.
- **The summaries of the concepts were compared with sources only by the author, and not all of them.** The `sources` of a concept say where to look first. They don't prove the summary, and the places in the books aren't noted.
- **Ten stories rest on the abstract alone:** `ageing-cells`, `becoming-different`, `cell-death`, `go-or-wait`, `measuring-cells`, `repair-and-recycling`, `rooms-without-walls`, `seeing-cells`, `the-cell-as-a-system`, `the-cells-edge`.
- **Licences.** For 33 of the 34 papers behind concepts, the licence was compared with Crossref, Europe PMC or the article itself. The last one, `hutchison-minimal-genome`, shows no open licence and is `cite-only`. So are 13 of the 30 sources behind the stories: they can be cited, but not adapted.
- `uv run nemwer online` has not been run by hand. It runs in the pull request and looks up DOIs and retractions.
- The record `bergtrom-cell-molecular-biology` links to a sample of 57 pages. The complete book is at Minds@UW, see [Sources](#sources-worth-knowing). The guide allows changing the link after reading the licence there again.
- Biochemistry hadn't published its concept ids. Once it has, add `related` links to it, for example from `active-transport` to its concept for ATP.

## Agreements with other subjects

These were agreed between the subjects' authors. The project owner did not decide them.

| Subject | It teaches | Cell biology teaches |
| --- | --- | --- |
| Genetics | DNA, chromosomes, transcription, translation, meiosis, mutation, repair in outline, enhancers, `genome-folding` (loops and enhancers), histone marks, DNA methylation, CRISPR, oncogenes and tumour suppressors as genes | Chromatin and packing, `nuclear-organisation`, `smc-complexes`, mitosis, cell cycle, `cell-memory`, `cell-reprogramming`, cancer as a behaviour of cells |
| Biophysics | Diffusion, ion channels, Nernst potential, muscle contraction, super-resolution, cryo-EM, forces and motors as physics, phase separation as physics | Why every cell has a voltage, who carries what, light and electron microscopes, fluorescent labels, flow cytometry, `cryo-tomography`, `biomolecular-condensate` |
| Biology | Signs and origin of life, many-celled life, microbes, viruses, the embryo as a whole, immunity, why ageing evolved | `cell`, `cell-theory`, `two-kinds-of-cell`, `cell-size`, `endosymbiosis`, `cell-differentiation`, `phagocytosis`, `morphogen`, `turing-pattern` (in tissues), `minimal-cell` |
| Biochemistry | ATP, enzymes, polymerases, metabolism, lipids and proteins as molecules | Where these things happen in the cell |
| Neuroscience | Neuron, resting and action potential, synapse | `membrane-potential` in outline |
| Bioinformatics | How to analyse expression data | What is measured, as in `single-cell-sequencing` |
| Physics | `resolution-limit`, `voltage` | |

- **Links out of this map.** `needs`: `biophysics/diffusion`, `biophysics/ion-channels`, `chemistry/molecular-polarity`, `genetics/crispr-cas9`, `genetics/dna-methylation`, `genetics/histone-marks`, `genetics/oncogene`, `genetics/transcription`, `genetics/tumour-suppressor`. `related`: `biology/natural-selection`, `biology/signs-of-life`, `biology/three-domains`, `biology/virus-structure`, `biophysics/cryo-em`, `biophysics/muscle-contraction`, `biophysics/nernst-potential`, `biophysics/super-resolution`, `chemistry/ion`, `genetics/chromosome`, `genetics/dna-repair`, `genetics/dna-replication`, `genetics/enhancer`, `genetics/genome-folding`, `genetics/meiosis`, `genetics/translation`, `mathematics/surface-to-volume-ratio`, `physics/resolution-limit`, `physics/voltage`.
- **What was compared.** The links to and from genetics fit the map in pull request 7, in both directions and in level. The links to the other subjects fit the lists of ids that their authors had planned on 23 December. Compare again when their maps are merged, because a missing id then becomes an error here.
- **Links into this map.** Genetics links to `cell-cycle`, `cancer-cell`, `morphogen`, `cell-signalling`, `mitochondrion`, `endosymbiosis`, `cell-memory`, `chromatin`, `cell-reprogramming`, `ribosome`, `mitosis` and `cell-differentiation`. Biology links to the ids in its row above. Don't rename these.
- **Left out on purpose**, because another subject teaches it: meiosis, muscle, nerve, immunity, gene expression, protein chemistry and metabolism. Proteomics, cell fusion and septins were left out too, and could be added.
- **Animals.** No two units of any subject may share one. The 30 in this map are taken. Given back and free for others: ostrich (engineering took it), sand-dollar, leopard-frog, amphiuma, emerald-rockcod, planarian (bioinformatics took it).

## Sources worth knowing

- **Start with** [`sources/subjects/cell-biology.md`](../sources/subjects/cell-biology.md). The list `sources/papers/cell-biology.csv` has 721 open papers, among them 18 explainers from Frontiers for Young Minds.
- **Bergtrom, *Cell and Molecular Biology*, 5th edition**, complete and CC BY 4.0: [basic edition](http://digital.library.wisc.edu/1793/94437) and [annotated edition](http://digital.library.wisc.edu/1793/94440). Only the printed edition is CC BY-NC-SA. It has slips in its history. Section 1.4, for example, says that Gurdon and Yamanaka transplanted frog nuclei together in 1962. Check names and years elsewhere.
- **Kimball's Biology** (`kimball-biology`, CC BY 3.0) is short and good for foundations.
- **NonCommercial books** (`dalton-fundamentals-cell-biology`, `wong-cells`, `leclair-cell-biology-genetics-biochemistry`): never in one lesson with CC BY-SA sources.
- **Compare a licence with the article itself.** Crossref can say CC BY where the article says CC BY-NC-ND.
- **Full texts** of open papers come most reliably from NCBI (`efetch` with `db=pmc`). The full-text address of Europe PMC answered with errors.
- **For unit 29**, `first-and-made-cells`: `hutchison-minimal-genome` describes a cell with 473 genes, 149 of them with unknown function. "Evolution of a minimal cell" (doi 10.1038/s41586-023-06288-x, CC BY) continues the story and has no record yet. A preprint of July 2026 on a cell built from parts (doi 10.64898/2026.07.01.735724) may only appear in a step with `unsettled: true`.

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

1. Bring this branch up to date with `main`, and run `uv run nemwer check cell-biology`.
2. Give the map to an independent reader, as the [subject guide](../docs/subject-guide.md#independent-readers) says: `uv run nemwer sheet cell-biology map`. Record the form, mend everything in one go, and have the changed parts read again until `uv run nemwer check cell-biology --require reviewed` finds nothing.
3. Remove `handoff/cell-biology.md` and `handoff/cell-biology/` when they are no longer needed, and open the map for merging on its own. This pull request can become that one. After the merge, ids must never change.
4. Write the lessons unit by unit, starting with `first-look-at-cells` (`meet-the-cell`, `why-cells-are-small`, `two-ways-to-build-a-cell`, `one-body-many-cells` and the checkpoint), with one pull request per unit. [`lessons/quantum-mechanics/the-cat-in-the-box`](../lessons/quantum-mechanics/the-cat-in-the-box/) is the example to follow.
5. Give each lesson to its three independent readers and check its references before it is merged.
6. Add the links to biochemistry when its map is there.
