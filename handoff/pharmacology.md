# Handoff: pharmacology

State on 23 December 2026. **Pharmacology was never started.** There is no curriculum map, no draft, no lesson, no new source record and no chosen animal, neither on a branch nor anywhere else. The agent for this subject never got its turn, so this page was written for it from the source catalogue and from the maps of the other subjects.

## What is ready

All of this was made for every subject at once and is in `main`.

| Where | What it holds |
| --- | --- |
| [`sources/subjects/pharmacology.md`](../sources/subjects/pharmacology.md) | 11 books, courses and databases for CC BY-SA lessons, 3 for NonCommercial lessons, 1 only to link to, the gaps, and six work packages |
| [`sources/papers/pharmacology.csv`](../sources/papers/pharmacology.csv) | 257 papers with an open licence, 17 of them short explainers for young readers |
| [`curriculum/subjects.yaml`](../curriculum/subjects.yaml) | The entry: "How medicines act on the body and the body on medicines. No advice, no doses." It has `expert_review: true` |
| [`docs/subject-guide.md`](../docs/subject-guide.md) | How to get from here to finished lessons |

## Unfinished or unchecked

- **Everything of the subject itself**: the map, its independent reader, and all lessons.
- **Nobody has been named to review the lessons.** They need a person who is qualified in the field, and an agent can't sign for one. Without that review they can be merged, but the app leaves them out.
- **No open textbook explains how drugs work from start to finish.** The two that do, `rosow-principles-pharmacology` and `vuckovic-essentials-pharmacology`, are NonCommercial. So is `ruby-veterinary-pharmacology`, the best recent text on what the body does to a drug.
- **For two teaching books it isn't clear whether an AI may use them**: `cleveland-preclinical-microbiology-pharmacology-immunology` and `open-rn-nursing-pharmacology` rest partly on older OpenStax text. Read the [rules for older OpenStax copies](../sources/README.md#older-openstax-copies) first.
- **The papers were picked by title, journal and citations.** Nobody has read them in full.

## Agreements with other subjects

Pharmacology has made none of its own.

**The others leave these to pharmacology:** how medicines act (chemistry, medicine, biochemistry), genes in drug response (genetics), and drugs that act on the brain (neuroscience).

**Pharmacology leaves these to others:** the diseases themselves (medicine), making molecules (chemistry), proteins and enzymes (biochemistry), and messages inside cells (cell biology).

**Link to these ideas instead of teaching them again.** Each id was looked up on 23 December in the map or draft that its subject had pushed. None of them was merged, so look again before you use one.

| Work package | Already taught by |
| --- | --- |
| 1 How drugs act | `cell-biology/signal-receptor`, `cell-biology/g-protein-coupled-receptor`, `cell-biology/second-messenger`, `cell-biology/receptor-tyrosine-kinase`, `cell-biology/nuclear-receptor`, `biochemistry/reversible-binding`, `biochemistry/saturation-curve`, `biochemistry/competitive-inhibition`, `biochemistry/other-reversible-inhibition`, `biochemistry/irreversible-inhibition`, `biochemistry/allosteric-enzyme`, `biophysics/ion-channels`, `neuroscience/neurotransmitter-receptor`, `chemistry/chirality` |
| 2 What the body does to a drug | `cell-biology/membrane-permeability`, `cell-biology/smooth-er`, `biochemistry/cytochrome-p450`, `biochemistry/abc-transporters`, `chemistry/octanol-water-partition`, `chemistry/ph-scale`, `neuroscience/blood-brain-barrier`, `microbiology-and-immunology/microbiome`, `mathematics/doubling-time` (it covers half-life), `mathematics/differential-equation` |
| 3 The main classes of drugs | `biochemistry/antibiotics-on-the-ribosome`, `microbiology-and-immunology/antibiotic-resistance`, `neuroscience/pain-modulation`, `neuroscience/dopamine-system`, `neuroscience/neuromodulation` |
| 4 Genes and drugs | `genetics/genetic-variant`, `genetics/genome-wide-association`, `genetics/genetic-testing` |
| 5 Finding new medicines | `chemistry/natural-product`, `chemistry/polymorphism`, `biochemistry/transition-state-analogues`, `cell-biology/perturbation-screen`, `mathematics/randomised-experiments`, `mathematics/statistical-power`, `mathematics/survival-analysis`, `mathematics/meta-analysis` |
| 6 Poisons, venoms and expectations | `biochemistry/alkaloids`, `ecology/biomagnification`, `chemistry/persistence`, `mathematics/logarithmic-scales` |

**Animals.** Pharmacology has chosen none. The table of first animals in [design/figures.md](../design/figures.md) suggests the **cone snail**, because its venom led to a medicine for severe pain, and names a source. No other subject uses it. The poison frog, the king cobra, the monocled cobra, the Gila monster, the cottonmouth and the viper are taken. Compare with [animals.md](animals.md) before you choose.

## Next steps, in order

1. Read [the subject guide](../docs/subject-guide.md), [the format](../docs/format.md) and [CONTRIBUTING.md](../CONTRIBUTING.md). They win over everything here.
2. Wait for biochemistry, cell biology and neuroscience if you can. This subject leans on them, and until their maps are merged a link to them is only a warning.
3. Look for a qualified reviewer, because every lesson waits for one.
4. List the concepts for all four levels, along the six work packages. Group them into units, each with an animal that has a true story and a source.
5. Write `curriculum/pharmacology/map.yaml` with `complete: true` and one file for each unit. Run `uv run nemwer check pharmacology`.
6. Give the map to an independent reader, record the form, repair, and open a pull request with the map alone.
7. Write the lessons unit by unit. `uv run nemwer sheet pharmacology/<lesson> expert` prints the form for the qualified reviewer.

## What to watch in every lesson

- **No doses, no advice, no "you should".** Many of these sources state doses. Leave them out, and leave out the dosing tables of ClinPGx and the parts about giving medicines in the nursing book.
- For poisons and drugs of abuse, explain what happens in the body. Never say how to make, obtain or use them.
- A CC BY-SA source and a NonCommercial one never go into the same lesson. The Guide to PHARMACOLOGY and ClinPGx are CC BY-SA, so they can't be mixed with Rosow, Vuckovic or Ruby.
- The Pharmacology Education Project can be linked, but nothing may be adapted from it.
- Rosow's course dates from 2005. Check drug names and newer mechanisms against recent reviews.
