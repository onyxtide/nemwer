# Medicine: handoff

State on 23 December 2026. **Medicine has not been started.** Too many subjects were running at the same time, so the agent for medicine only got its turn when the project was already being wrapped up. There is no curriculum map, no draft, no lesson, no new source record and no chosen animal, here or anywhere else. `uv run nemwer status medicine` says so too: "Medicine has no map yet."

This page collects what the next author needs to begin.

## What is ready

| Where | What it holds |
| --- | --- |
| [`sources/subjects/medicine.md`](../sources/subjects/medicine.md) | The sources with their licences, the gaps, and eight work packages: 26 books, courses and databases for CC BY-SA lessons, 12 for NonCommercial lessons, and 2 that need permission first |
| [`sources/papers/medicine.csv`](../sources/papers/medicine.csv) | 1,532 papers with an open licence, 313 of them short explainers for young readers |
| [`curriculum/subjects.yaml`](../curriculum/subjects.yaml) | The entry for medicine, with `expert_review: true` |
| [`docs/subject-guide.md`](../docs/subject-guide.md) | How to get from here to finished lessons |

All of this was made for every subject at once and is in `main`.

## Unfinished or unchecked

- **Everything of the subject itself**: the map, its independent reader, and all lessons.
- **Nobody has been named to review the lessons.** Medicine lessons need a person who is qualified in the field, and an agent can't sign for one. Without that review they can be merged, but the app leaves them out.
- **The papers were picked by title, journal and citations.** Nobody has read them in full.
- **Two anatomy books wait for permission**: `openstax-anatomy-physiology-current` and `biga-anatomy-physiology-2e`. Leave them alone until their records say otherwise. Many other open anatomy and physiology books hold older OpenStax text, with [rules of their own](../sources/README.md#older-openstax-copies). Nolan, Hilliard, Kimball and Kaiser don't, so start with those.
- **Diseases by organ system have no open textbook.** This is the largest gap. The older Osmosis videos and the pathology reviews cover much of it.

## Agreements with other subjects

Medicine has made no agreements of its own. What follows comes from the source catalogue and from the maps of the other subjects.

**The others leave these to medicine:** the human body (zoology), infection and disease in people (biology), genetic diseases (genetics), cancer as a disease (cell biology), epidemics in populations (mathematics), human diet and health (agriculture), medical imaging in practice (biophysics), the diseases themselves (pharmacology), and diagnosis and care of patients (neuroscience).

**Medicine leaves these to others:** how medicines act (pharmacology), how the brain works (neuroscience), microbes in themselves (biology), devices and prostheses (engineering), and bodies in space (space science).

**Link to these ideas instead of teaching them again.** Each id was looked up on 23 December in the map that its subject had pushed, or in the draft of the map for biophysics, physics and bioinformatics. None of these maps was merged yet, so look again before you use an id.

| Work package | Already taught by |
| --- | --- |
| 1 Anatomy and medical words | `cell-biology/specialised-cell`, `cell-biology/epithelium`, `cell-biology/extracellular-matrix`, `biophysics/levers-in-the-body`, `biophysics/tendons-as-springs`, `biophysics/tissue-stiffness` |
| 2 How the body works | `biology/homeostasis`, `biology/negative-feedback`, `biology/exchange-surfaces`, `biology/body-temperature`, `biology/ageing`, `biophysics/heart-as-a-pump`, `biophysics/frank-starling-law`, `biophysics/pulse-wave`, `biophysics/branching-vessels`, `biophysics/flow-through-a-tube`, `biophysics/wall-tension`, `biophysics/lung-surfactant`, `biophysics/muscle-contraction`, `biochemistry/myoglobin-and-haemoglobin`, `biochemistry/bohr-effect`, `biochemistry/blood-buffer`, `biochemistry/clotting-cascade`, `biochemistry/digestive-enzymes`, `biochemistry/organs-and-their-fuels`, `biochemistry/hormone-types`, `biochemistry/insulin-signalling`, `biochemistry/nitric-oxide` |
| 3 Infection and immunity | `biology/germ-theory`, `biology/bacterium`, `biology/virus`, `biology/fungus`, `biology/microbiome`, `biology/infection-cycle`, `biology/virus-emergence`, `biology/antibiotic-resistance`, `biology/phagocyte`, `biology/pattern-recognition`, `biology/complement`, `biology/inflammation`, `biology/interferon`, `biology/antibody`, `biology/clonal-selection`, `biology/t-cell`, `biology/self-tolerance`, `biology/immune-memory`, `biology/vaccination`, `cell-biology/host-cell-entry` |
| 4 Diseases by organ system | `genetics/pedigree`, `genetics/inheritance-patterns`, `genetics/carrier`, `genetics/penetrance`, `genetics/repeat-expansion`, `genetics/mosaicism`, `genetics/aneuploidy`, `genetics/heterozygote-advantage`, `genetics/genetic-testing`, `biochemistry/sickle-cell-haemoglobin`, `biochemistry/amyloid`, `biochemistry/prions`, `biochemistry/lipoproteins`, `biochemistry/uric-acid`, `biochemistry/haem-breakdown`, `biochemistry/ketone-bodies` |
| 5 Cancer and radiation | `genetics/oncogene`, `genetics/tumour-suppressor`, `genetics/two-hit-hypothesis`, `genetics/driver-mutation`, `genetics/clonal-evolution`, `genetics/mutational-signature`, `cell-biology/cancer-cell`, `cell-biology/tumour-evolution`, `cell-biology/tumour-microenvironment`, `cell-biology/cell-invasion`, `cell-biology/apoptosis`, `biochemistry/warburg-effect`, `physics/ionising-radiation`, `biophysics/absorbed-dose`, `biophysics/radical-damage`, `biophysics/cell-survival-curve`, `biophysics/low-dose-question` |
| 6 Health of populations | `mathematics/bayes-theorem` (also under the name `sensitivity-and-specificity`), `mathematics/sampling`, `mathematics/confidence-intervals`, `mathematics/randomised-experiments`, `mathematics/confounding`, `mathematics/causal-inference`, `mathematics/survival-analysis`, `mathematics/meta-analysis`, `mathematics/logistic-equation`, `mathematics/branching-processes`, `genetics/mendelian-randomisation`, `bioinformatics/genomic-epidemiology` |
| 7 Nutrition | `biochemistry/vitamins`, `biochemistry/b-vitamins`, `biochemistry/vitamin-b12`, `biochemistry/fat-soluble-vitamins`, `biochemistry/vitamin-c-and-collagen`, `biochemistry/essential-amino-acids`, `biochemistry/essential-fatty-acids`, `biochemistry/handling-iron`, `biochemistry/fed-and-fasting`, `biochemistry/long-fasting` |
| 8 Imaging and measuring the body | `biophysics/ultrasound-echoes`, `biophysics/depth-or-detail`, `biophysics/heart-dipole`, `physics/electromagnetic-spectrum`, `physics/doppler-effect`, `physics/radioactivity`, `physics/half-life`, `quantum-mechanics/magnetic-resonance`, `chemistry/isotopic-tracer` |

Neuroscience had not pushed its map when this was written. It planned to teach nerve cells, synapses, the senses, sleep and body clocks, and hormones as far as the brain controls them. Pharmacology had not pushed anything either.

**Three overlaps are open.** Biology's map already teaches the immune system, biochemistry's the vitamins and hunger, and biophysics' draft the physics of heart, lungs, ultrasound and radiation. A suggestion that nobody has agreed to: they explain the mechanism, and medicine teaches the whole organ, what goes wrong with it, and what that means for people.

**Animals.** Medicine has none yet, and no two units of any subject may share one. The check `map/same-animal` only sees maps in the same checkout, so compare with `handoff/animals.md` from the main handoff as well. These would have suited medicine but are taken:

- cow (Jenner's vaccine) and starfish (Metchnikoff's immune cells): biology
- medicinal leech, Dalmatian (uric acid) and capybara (vitamin C): biochemistry
- cockle (a cancer that spreads): cell biology. Tasmanian devil (the same): bioinformatics
- bulldog (an early ECG) and fainting goat: biophysics
- giraffe, naked mole-rat (pain) and horseshoe crab: neuroscience
- guinea pig: chemistry. White mouse, mosquito, pig, sheep and hen: genetics

## Next steps, in order

1. Read the maps of biology, cell biology, biochemistry, genetics, biophysics, neuroscience and mathematics. Medicine leans on them more than most subjects do, so it helps when they are merged first. Until then a link to them is only a warning, and afterwards a wrong id is an error.
2. Settle the three overlaps above.
3. List the concepts for all four levels. Take the tables of contents of Nolan, Hilliard, Kimball and Kaiser for the healthy body, and the Osmosis videos, organ by organ, for the diseases. Group them into units and choose an animal with a true story and a source for each.
4. Write `curriculum/medicine/map.yaml` and one file per unit, as [`docs/format.md`](../docs/format.md#the-map) describes. Run `uv run nemwer check medicine`, give the map to an independent reader, record the form, and open a pull request with the map alone.
5. Look for a qualified reviewer while the map is being read, because every lesson waits for one.
6. Write the lessons unit by unit, with one pull request for each. Packages 1 and 2 have the strongest sources. `uv run nemwer sheet medicine/<lesson> expert` prints the form for the qualified reviewer.

## What to watch in every lesson

- Explain what happens in the body. No doses, no treatment plans, no "you should". Leave out the parts about treatment in the Osmosis videos and the Binks books.
- A CC BY-SA source and a NonCommercial one never go into the same lesson. The Binks books on heart and lungs are NonCommercial.
- StatPearls can be cited but not adapted.
- A single new study or a preprint can only appear as an open question, in a step with `unsettled: true`.
