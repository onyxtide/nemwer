# Cell biology: handoff

State on 29 December 2026. The curriculum map is finished, read by independent readers (all 30 units and `map` passed `ok`), and merged on `main` since 25 December ([pull request 17](https://github.com/onyxtide/nemwer/pull/17)). No lesson has been started yet.

## What is here

| Place | What it holds |
| --- | --- |
| [`curriculum/cell-biology/`](../curriculum/cell-biology/) | The whole map: `map.yaml` (`complete: true`), 30 units with 204 concepts, 140 planned lessons and 30 checkpoints, plus `review.yaml` (all 31 entries `ok`, recorded via `nemwer record --by ai`) |
| `sources/records/` | 73 source records added with the map |
| [`cell-biology/`](cell-biology/) | Five small helper scripts, described [below](#helper-scripts) |

The map has 20 concepts at foundations, 77 at core, 85 at advanced and 22 at expert. The YAML files are the only version to work on.

## Done

- The order of topics, with a level and needs for every concept. The topics were compared with the tables of contents of three standard textbooks (*Essential Cell Biology*, *Molecular Biology of the Cell*, *Molecular Cell Biology*), and reordered in `769fe1d` after the first independent review.
- A story for each of the 30 animals, written from the source that is named with it. The field `where` says which part was read.
- All but two concepts (`asgard-archaea` and `archaeal-cell-division` in `first-and-made-cells`) name at least one source.
- **Independent map reviews and merge.** First-round review (`reader-cellbio`, 26 `ok` / 5 `fix`), repairs (`author-cellbio`), plain-language pass (`polish-cellbio`), and second independent review (`reader-cellbio-3`, 15/15 `ok`, 0 `fix`) all passed. Pull request 17 merged on 25 December 2026; ids are now locked.

## Unfinished or unchecked

- **Two concepts (`asgard-archaea`, `archaeal-cell-division`) need a catalogued source** before lessons for `first-and-made-cells` are written.
- **The summaries of the concepts were compared with sources only by authors and independent map readers.** The `sources` of a concept say where to look first. They don't prove every sentence, and the places in the books aren't noted.
- **Two stories rest on the abstract alone:** `ageing-cells` and `rooms-without-walls`.
- **Licences.** For 33 of the 34 initial papers behind concepts, the licence was compared with Crossref, Europe PMC or the article itself; `hutchison-minimal-genome` shows no open licence, and its record is gone since 27 December 2026. The sources of 4 of the 30 stories are `cite-only` (including `cohen-nerve-growth-snake-venom` and `haussmann-storm-petrel-telomeres`). Of the 7 new concept/review records added during repairs, 6 are `CC-BY-4.0` and 1 (`turner-diversity-of-peptidoglycan`) is `CC-BY-3.0`, all `adapt`.
- The record `bergtrom-cell-molecular-biology` links to a sample of 57 pages. The complete book is at Minds@UW, see [Sources](#sources-worth-knowing). The guide allows changing the link after reading the licence there again.
- Links to unmerged sibling maps (`biochemistry`, `biophysics`, `chemistry`, `mathematics`, `physics`) remain `map/waiting` warnings until those maps merge into `main`.

## The animals' stories

Since 27 December 2026 a story may rest only on a listed paper or an open textbook. 18 units have a new one, each read by an independent reader:

- **Fifteen have a new animal:** `across-the-membrane` desert iguana, `ageing-cells` Dolly the sheep, `becoming-different` mud snail, `building-a-body` snake, `cell-death` frog, `cell-signals` spongy moth, `first-and-made-cells` mealybug, `go-or-wait` mother mouse, `growth-signals` racehorse, `inside-the-cell` Portuguese man-of-war, `measuring-cells` black flying fox, `power-stations` German wasp, `protein-addresses` Indian cobra, `seeing-cells` spotted gar and `the-cell-as-a-system` lizard.
- **Three keep theirs, with another source:** `cancer-cells`, `repair-and-recycling` and `the-cells-edge`.

### What the last readers left for the lessons

These are remarks of the readers, not errors in the map. Open the source before a lesson says any of it.

- **`the-cells-edge`:** take no numbers about the bull shark from Hilliard's box. Pillans and Franklin (2004) measured about 70% of the salt and 52% of the urea.
- **`repair-and-recycling`:** 70 °C is the ground. The ant's own limit is about 54 °C (Gehring and Wehner 1995), and it makes the helper proteins before it meets the heat. In yeast, autophagy ends in the vacuole.
- **`power-stations`:** the figures are for the flight muscles of insects in general. `mitophagy` could need protein import.
- **`across-the-membrane`:** Hilliard doesn't say how the salt gland works. Membrane proteins with several oily stretches often need more than the channel (Smalinskaitė and Hegde 2023).
- **`building-a-body`:** the segmentation clock also needs a front. About 1 in 2,000 babies is born with joined fingers or toes, so say "most people's fingers".
- **`becoming-different`:** the first two cells of the mud snail differ because of its polar lobe (Render 1990), not because of the RNAs. `rna-localisation` could need motor proteins.
- **`go-or-wait`:** up to 15% of cells still leave the cycle after the point of no return (10.1038/s41586-023-06274-3).
- **`the-cell-as-a-system`:** in the story of the lizard, what is missing is the surroundings, not chance.
- **`first-and-made-cells`:** a synthetic cell of July 2026 (preprint) grew, copied its DNA and divided. The Asgard archaeon that was grown showed no actin filaments in its cell body.
- **`cancer-cells`:** `cell-invasion` could add "alone or in groups" (Lusby et al. 2022, 10.1042/BST20220452). `tumour-evolution` could need natural selection.
- **`growth-signals`:** in the frog egg, beta-catenin seems to be saved by the protein Huluwa, without Wnt (Yan et al. 2018, 10.1126/science.aat1045). Brakes can also just steady a signal. `map-kinase-cascade` could need `genetics/transcription`.
- **`cell-signals`:** most smell receptors of insects are ion channels (Sato et al. 2008, 10.1038/nature06850), not G-protein-coupled receptors like ours. Say so when the spongy moth comes back in a lesson.
- **`protein-addresses`:** the lesson on the Golgi should name exocytosis, the last step of the way out.
- **`ageing-cells`:** "Was she born old?" needs a careful answer, because other cloned sheep aged in good health (Sinclair et al. 2016, 10.1038/ncomms12359). `telomere` could need the copying of DNA, and `hallmarks-of-ageing` could need `telomere`. An expression of concern (2026) stands on Demaria et al. 2014, so cite 10.1038/s41556-026-01948-2 instead.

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
- **Animals.** No two units of any subject may share one. The 30 in this map are taken. What was given back is in [the shared list](animals.md).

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

1. Write the lessons unit by unit, starting with `first-look-at-cells` (`meet-the-cell`, `why-cells-are-small`, `two-ways-to-build-a-cell`, `one-body-many-cells` and the checkpoint), with one pull request per unit. [`lessons/quantum-mechanics/the-cat-in-the-box`](../lessons/quantum-mechanics/the-cat-in-the-box/) is the example to follow.
2. Give each lesson to its three independent readers and check its references before it is merged.
3. Add sources for `asgard-archaea` and `archaeal-cell-division` before writing lessons for `first-and-made-cells`.
4. Give `ageing-cells`, `cell-signals`, `growth-signals` and `protein-addresses` an animal whose story rests on a listed paper or an open textbook, and a new reader.
5. Confirm the waiting links to biochemistry, biophysics, chemistry, mathematics and physics as their maps merge into `main`.
