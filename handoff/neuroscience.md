# Neuroscience: handoff

State on 23 December 2026. Nothing of neuroscience is in `main` yet. The curriculum map is designed from start to end in a short notation, but not yet written as the YAML files that the checks and the app read. No source record has been added and no lesson has been started.

## What is here

| File | What it holds |
| --- | --- |
| [`neuroscience/map-design.yaml`](neuroscience/map-design.yaml) | The whole map: 44 units in course order, 287 concepts with their level and what they need, 193 lessons with the concepts they teach, and links to other subjects |
| [`neuroscience/animals.yaml`](neuroscience/animals.yaml) | The animal of each unit, what its source says, where it says so, and the licence of the source |
| [`neuroscience/sources.md`](neuroscience/sources.md) | What the open books cover, which of their pages may be used, 99 open reviews by topic, and which sites refuse a plain download |
| [`neuroscience/book-chapters.txt`](neuroscience/book-chapters.txt) | The chapters of the two main books with length, licence and address |

The notation is explained at the top of each file.

## Done

- The order of topics from the basics to expert: 8 units of foundations, 17 core, 13 advanced and 6 expert.
- A small script read the design. Every concept is taught by exactly one lesson, nothing needs a later or a harder concept, no id appears twice, and every unit keeps to the limits of the format.
- The links to genetics and biology were compared with the maps on their branches (`claude/project-thread-fopr9z` and `claude/project-thread-w0egbj`). All ids exist there, and no animal is shared.
- Every animal has a source. For 30 of them the full text was opened, for 14 only the abstract. Every DOI was looked up, and its title fits.

## Unfinished or unchecked

- **The map isn't in `curriculum/neuroscience/`.** `nemwer check neuroscience` has never run on it. Still to be written:
  - titles of the units, concepts and lessons (most ids are meant to become the title, such as "All or nothing")
  - summaries of the units and concepts
  - the goal of each lesson, and the title and goal of each checkpoint
  - aliases, and short titles where a title has more than 28 characters
  - the 44 animal stories in their final words, at most 40 each
- **The concepts have no `sources` yet.** Open each book or review before naming it.
- **No source records were made**, neither for the animals nor for the reviews.
- **No independent reader has seen anything here.** Only the author compared the animal notes with their sources.
- The choice of topics follows what the standard textbooks usually cover, but from general knowledge. Their tables of contents weren't opened. The map sheet asks its reader to do that.
- The `note` lines in `animals.yaml` name what is still open for single animals. These matter most:
  - giraffe and barn owl: the licence of the source is unknown
  - quail: the abstract doesn't say which way the transplants went
  - white-crowned sparrow: the original study wasn't open, so two later papers stand in for it
  - fairy wasp: the sources describe two families of wasps, only one of which is called fairy wasps
- The record `ju-neuroscience` needs another look, because the first unit of that book looks like older OpenStax text. See `sources.md`.

These ideas are argued over, so their steps need `unsettled: true` or careful words: new nerve cells in adults, how far adult maps change, mirror neurons in people, predictive coding, turning glia into nerve cells, theories of consciousness, what the mirror test proves, and whether nerve cells arose once or twice.

## Agreements with other subjects

- **Biophysics** (agreed, so don't change these ids on either side). Neuroscience teaches nerve cells and their signals as the body uses them: `neuron`, `resting-potential`, `action-potential`, `threshold`, `refractory-period`, `myelin`, `synapse`, `neurotransmitter`, `receptive-field`, the senses and what the brain makes of them, motor units and the nerve–muscle junction, models of whole neurons such as `integrate-and-fire`, body clocks and sleep, hormones as the brain controls them, and learning rules. Biophysics teaches `diffusion`, `membrane-capacitance`, `nernst-potential`, `goldman-equation`, `ion-channels`, `muscle-contraction`, `patch-clamp`, `hodgkin-huxley-model`, `cable-equation`, and the physics of the inner ear, of hair-cell channels and of rhodopsin.
- **Cell biology** teaches why every cell has a voltage (`membrane-potential`), the sodium-potassium pump, how cells release and take in packets, receptors and signals inside a cell, cell death, stem cells and fluorescent labels.
- **Genetics** teaches transcription, mutation, heritability, polygenic scores and Hox genes.
- **Biology** teaches homeostasis, negative feedback, body temperature, the early embryo, antibodies and the origin of our species. There `molecular-clock` means the rate of mutation, so the genes of the body clock are `clock-genes` here.
- **Mathematics** teaches statistics, Bayes' theorem, entropy, stability, neural networks and backpropagation.
- **Medicine and pharmacology** teach diagnosis, care, treatment and drugs. Neuroscience explains how a disease arises, and no more.
- `sensory-adaptation` exists in biophysics too, so the one here needs another title, such as "Getting used to things".
- The ids of mathematics were announced as final. Those of physics, biophysics, cell biology and quantum mechanics came from plans that could still change, so compare them again.
- **Animals:** no two units of any subject may share one. The 44 in `animals.yaml` are reserved for neuroscience. Bioinformatics has the horse, astrophysics the jumping spider, mathematics the archerfish and physics the ferret. Physics also lists a `hamster`, a different model from the `golden-hamster` here.

## Next steps, in order

1. Turn the design into `curriculum/neuroscience/map.yaml` with `complete: true` and one file per unit, as [`docs/format.md`](../docs/format.md#a-unit) describes. A short script can write the frame. The titles, summaries and goals need care, because a beginner reads them first.
2. Add a source record for each animal source, and for each book or review that a concept names. `python3 sources/build.py record <doi>` starts one for papers on the paper lists. The others are written by hand from what Crossref shows.
3. Run `uv run nemwer check neuroscience` and `python3 sources/build.py check`, and mend what they find.
4. Give the map to an independent reader, as the [subject guide](../docs/subject-guide.md) says: `uv run nemwer sheet neuroscience map`. Record the form, mend, and pass `uv run nemwer check neuroscience --require reviewed`.
5. Open the map for merging on its own. This pull request can become that one once the files in `handoff/` are no longer needed.
6. Write the lessons unit by unit, starting with `nerve-cells`, with one pull request per unit. Each lesson needs its three independent readers and a check of its references.
