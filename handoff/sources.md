# Handoff: the source catalogue

State on 27 December 2026. This page is for whoever looks after [`sources/`](../sources/README.md) next: what is done, who has given permission for what, what is unfinished, and what to do first.

## In short

- The catalogue covers all 27 subjects: **1,989 records and 8,773 papers**. Every record says where its licence was read and what a lesson may do with the source.
- **Papers come only from [our paper lists](../sources/papers/README.md).** On 27 December 2026 the project owner replaced the first lists with an audited one, and the check refuses the record of any other paper. Textbooks and courses don't have to be listed.
- **59 ideas on merged maps rested only on papers outside these lists.** 50 of them have another source now, and [six have none](#ideas-without-a-source). The other three belong to ecology, and got theirs with its complete map ([52](https://github.com/onyxtide/nemwer/pull/52)).
- **24 animal stories and four lessons still rest on such papers.** They are the next step. [What happens to them](#stories-of-animals-and-finished-lessons).
- **The six subjects that were added on 26 December have their sources, and since 27 December their maps too.** Read [what to know about them](#the-six-new-subjects) first.
- **Three owners were asked for permission.** Both co-authors of *Fundamentals of Biochemistry* have agreed. OpenStax replied that the request is under review, and 42 records still wait for it.
- **The licence of 757 open sources rests only on what the publisher registered.** That is nearly always right, but not always. Read the article itself before a lesson adapts it.
- The papers on the subjects' pages were picked by title, journal and number of citations, and those of the new subjects by their abstracts too, **not by reading them in full**. So read a paper before you build on it.
- The open pull requests of the first 21 subjects hold 693 record files, and **422 of them are for papers outside the lists**. [What each of them has to change](#in-the-open-pull-requests).

## Where things are

| Place | What it holds | Written |
| --- | --- | --- |
| [`sources/README.md`](../sources/README.md) | The way in: table of subjects, the four kinds of source, sources that need care | by hand, except the table |
| [`sources/records/`](../sources/records/README.md) | One file per source, with its licence. The only place to correct a fact about a source | by hand |
| `sources/subjects/<subject>.json` | Gaps, where to start, work packages | by hand |
| `sources/subjects/<subject>.md` | The page of each subject | by `build.py` |
| [`sources/papers/`](../sources/papers/README.md) | The lists of papers that may be used, one per subject, and `outside.json` with the exceptions | from the project owner's audited list |
| [`sources/libraries.md`](../sources/libraries.md) | Libraries of books, pictures and data, how to check a licence on each, and [sites nobody has checked yet](../sources/libraries.md#not-checked-yet) | by hand |

## Papers outside the lists

The audited list doesn't have 2,295 papers of the first lists, and most classic papers were never in either, because they aren't open. So on 27 December 2026:

- **321 records were deleted**, 177 at once and 144 after the ideas and stories that named them had other sources. No map, lesson or animal's story names them any more, only some older notes in `handoff/`. Git keeps them: `git log --diff-filter=D --name-only -- sources/records` shows their names.
- **28 records stay for now** as `still_used` in [`outside.json`](../sources/papers/README.md#papers-outside-the-lists), because the story of an animal or a finished lesson still names them. Nothing new may name them.
- **4 records stay as `stricter_licence`.** The audited list has these papers as open ones, but the articles themselves are NonCommercial: `thanukos-adaptation-got-its-start`, `thompson-four-central-points-coevolution`, `stollar-protein-structure` and `santos-nanopore-16s-metabarcoding`.

### What happened to the ideas

151 of the 978 ideas on the maps merged by then named a paper outside the lists, and for 59 of them it was the only source. No idea names such a paper any more:

- **87 ideas kept their other source**, and only lost the paper. Two of them, `biology/ageing` and `biology/origin-of-our-species`, got a new one as well.
- **50 ideas have new sources.** [The table below](#where-the-sources-explain-an-idea) says where each source explains its idea, and what it leaves out.
- **Six ideas have none now.** An empty entry is better than a wrong one, and the check keeps showing the gap.
- **Eight ideas got other sources with their complete maps:** six in ecology ([52](https://github.com/onyxtide/nemwer/pull/52)) and two in microbiology and immunology ([55](https://github.com/onyxtide/nemwer/pull/55)).

### Ideas without a source

| Idea | What was looked at |
| --- | --- |
| `biology/small-useful-steps` | `kimball-biology` 18.1, 18.3 and 18.8, and the sense organs in `hilliard-comparative-vertebrate-human-anatomy`. None of them tells how an eye arose in steps |
| `biology/evolvability` | The same pages of `kimball-biology`. In the lists, no paper that could be read explains it |
| `cell-biology/asgard-archaea` | `boundless-general-biology` 7.8C. It says that archaea and eukaryotes share genes, but nothing about this group |
| `cell-biology/archaeal-cell-division` | One sentence in the listed paper 10.1042/bst20260990 |
| `genetics/variant-effect-prediction` | The listed papers 10.3390/ijms242115858 and 10.1016/j.csbj.2024.09.031 mention such models, but don't explain them |
| `quantum-mechanics/lamb-shift` | `date-lectures-quantum-field-theory` has a section on it, 18.B.1. Nobody has read it yet, because the copy that opened stops before it. Look there first |

**Seventeen ideas of genetics never had one**, and [three of Earth science](earth-science.md) don't either. `uv run nemwer check <subject>` lists them.

**Three ideas of quantum computing rest only on a work that a lesson may cite but not adapt**, `de-wolf-quantum-computing`: `bqp`, `query-lower-bounds` and `singular-value-transformation`. In [AI and machine learning](ai-and-machine-learning.md), 19 ideas on search, planning, knowledge and doubt rest on one book of this kind. An open source would help all of them.

**36 ideas rest only on NonCommercial books**, so a CC BY-SA lesson can cite those, but not adapt them:

- Quantum computing: `von-neumann-entropy`, `quantum-compression`, `quantum-channel-capacity`, `entanglement-distillation`, `holevo-bound`
- Quantum mechanics: `zeeman-effect`, `stimulated-emission`, `degeneracy-pressure`, `classical-limit`, `ehrenfest-theorem`, `wkb-approximation`, `generalised-uncertainty`, `time-dependent-perturbation-theory`
- Robotics: `static-balance`, `slide-or-tip`, `fit-into-a-hole`, `compounding-errors`, `averaging-trap`, `action-chunking`, `vision-language-action-model`, `shared-robot-experience`, `space-that-wraps-around`, `mobile-manipulation`, `poses-on-a-group`, `small-turns-are-flat`, `uncertain-poses`, `error-state-filter`
- Ecology: `apparent-competition`, `home-range`, `abundance-and-range`, `resource-competition`, `rarefaction`
- Earth science: `mineral-thermometer`, `wind-sea-feedback`, `how-el-nino-ends`, `foreseeing-el-nino`

### Where the sources explain an idea

These are the ideas that got a new source since 26 December 2026. Each summary was compared with the text. A source counts when it explains the idea, not when it only mentions it. Where the last column says "abstract", nothing else could be read, so read the whole paper before the lesson.

| Idea | Source | Where it says so, and what it leaves out |
| --- | --- | --- |
| `biology/reciprocity` | `boundless-general-biology` | 45.6D, "Why Does Altruism Exist?" |
| `biology/family-conflict` | `ringler-amphibian-parental-care` | section 2 |
| `biology/multicellularity` | `briggs-inanimate-life` | chapter 5, "Multicellularity" and "Cellular Structure of Algae" |
| `biology/loss-of-parts` | `boundless-general-biology` | 18.5H, "Vestigial Structures in Evolution" |
| `biology/phenotypic-plasticity` | `ebert-daphnia-model-system` | section "Phenotypic plasticity" |
| `biology/genome-reduction` | `gupta-dynamics-insectmicrobiome-interaction-influence` | sections "Fate of Microbes Within an Insect Body" and "Mechanisms Driving the Transitional Evolution of Insect Endosymbionts", which has the lost DNA repair |
| | `rodriguez-gijon-genome-size-archaea-bacteria` | section "Impact of Ecosystem and Trophic Strategy on Genome Size" |
| `biology/hominins` | `boundless-general-biology` | 29.7B, "Human Evolution" |
| `biology/bipedalism` | `boundless-general-biology` | 29.7C, "Early Hominins: Genus Australopithecus" |
| `biology/origin-of-our-species` | `scerri-subdivided-populations-africa` | first paragraph |
| | `boundless-general-biology`, for the way out of Africa | 29.7D, "Humans: Homo sapiens". It names no continent that people reached, and gives our species a younger age |
| `biology/natural-experiment` | `searle-guppies-ecology-evolution` | the part on guppies as a model organism |
| | `reid-threespine-stickleback` | section 2 |
| | `wilson-conservation-biology-sub-saharan-africa` | 11.1, "Obtaining natural history data" |
| `biology/origin-of-multicellularity` | `bourke-conflict-major-transitions` | sections 1(b), 3(a) and 3(b) |
| | `ruiz-trillo-origin-metazoan-multicellularity`, for the single-celled relatives | abstract |
| `biology/ageing`, `biology/antagonistic-pleiotropy` | `kimball-biology` | 13.1, "Why Do We Age?" |
| | `martins-why-animals-get-old` | section "Previous Theories of Evolution and Aging", and the part on clams |
| `biology/disposable-soma` | `martins-why-animals-get-old` | section "Previous Theories of Evolution and Aging" |
| `biology/life-history-theory` | `gerhart-barley-ecology-evolution` | 6.1 and 6.2 |
| `biology/fitness-landscape` | `coop-population-genetics-notes` | chapter 8, on fitness landscapes. One sentence on drift, nothing on flat paths |
| `biology/cost-of-sex` | `roze-disentangling-benefits-sex` | Box 1 |
| `biology/exaptation` | `thanukos-adaptation-got-its-start`, NonCommercial | section "What is Exaptation?" |
| | `burkett-story-of-dinosaurs`, for the feathers | the week on feathers and flight |
| `biology/giant-virus` | `queiroz-amoebae-very-large-viruses` | abstract |
| `biology/metabolic-theory-of-ecology` | `vasseur-organism-size-ecosystem` | abstract |
| `biology/scientific-theory` | `nelson-nature-of-science-evolution` | "Instructional example 1", topic 3, and "Instructional example 3", group 2 |
| | `bergtrom-cell-molecular-biology` | section 1.2 |
| `biology/ancient-mixing` | `wolf-archaic-hominin-admixture` | introduction, and the section on how much they mixed |
| `biology/allometric-growth` | `bogin-leg-length-body-proportion` | section 4, where it speaks of Figure 6 |
| | `klingenberg-size-shape-form-allometry` | section on the Huxley–Jolicoeur school |
| `biology/scaling-from-networks` | `savage-sizing-up-allometric-scaling` | introduction, "Assumption 5" and discussion |
| | `harrison-hypometric-metabolic-scaling` | section "Efficient rates of transport through circulatory systems decline" |
| `biology/geographic-mosaic` | `hanifin-phenotypic-mismatches-arms-race` | introduction, and section "Mismatches at the Phenotypic Interface of Coevolution" |
| | `thompson-four-central-points-coevolution`, NonCommercial | pages 10 and 11 |
| `biology/major-transitions` | `okasha-major-transitions-evolution` | section 2.1 |
| | `bourke-conflict-major-transitions` | section 1(b) |
| | `szilagyi-origin-of-chromosomes`, for the chromosomes | introduction and discussion |
| `biology/historical-contingency` | `leon-innovation-contingent-adaptive-potential` | introduction |
| | `card-historical-contingency-antibiotic-resistance` | discussion |
| `biology/long-branch-attraction` | `philippe-more-sequences-not-enough` | section "Hurdles to Phylogenomics" and Box 2 |
| | `philippe-heterotachy-long-branch-attraction` | first paragraph of "Background" |
| `cell-biology/lineage-tracing` | `xue-single-cell-lineage-tracing` | first paragraph |
| `cell-biology/segmentation-clock` | `clark-arthropod-segmentation` | section "Segment patterning by a clock-and-wavefront mechanism". It is about arthropods, with one sentence on vertebrates |
| `cell-biology/cell-sorting` | `wu-tissue-morphogenesis` | section "Adhesion in morphogenesis" |
| `cell-biology/collective-migration` | `lusby-tumour-invasion` | section "Single-cell invasion vs collective cell invasion", for tumours |
| `cell-biology/tumour-evolution` | `kimball-biology` | 12.1, "Cancer is a Genetic Disease" |
| | `nussinov-tumour-heterogeneity` | section "Heterogeneity, state transitions, and disease", for the treatments |
| `cell-biology/tumour-microenvironment` | `baghban-tumour-microenvironment` | "Background" and the section on fibroblasts |
| `cell-biology/cell-cortex` | `rizzelli-crosstalk-cell-division` | sections 2.1 and 2.3 |
| `cell-biology/minimal-cell` | `kimball-biology` | 5.9, "A Minimal Genome?" |
| | `garner-principles-synthetic-biology` | section "Minimal cells". Neither says that a third of the genes were unknown |
| `cell-biology/synthetic-cell` | `li-hydrogel-artificial-cells` | introduction |
| `cell-biology/cell-polarity` | `javorsky-scribble-cell-polarity` | introduction |
| `cell-biology/mitochondrial-dynamics` | `ma-mitophagy-homeostasis` | section "The Interplay Between Mitochondrial Dynamics and Mitophagy" |
| | `wang-mitophagy-pathway` | section "Mitochondrial biogenesis and mitophagy jointly maintain mitochondrial homeostasis" |
| `cell-biology/heat-shock-response` | `kimball-biology` | 2.10, "Chaperones" |
| | `boundless-microbiology` | 6.9C, "The Heat-Shock Response" |
| `cell-biology/organ-size` | `tripathi-hippo-signalling-wing` | introduction, and "Developmental regulation of wing growth by Hippo signaling" |
| `cell-biology/stem-cell-niche` | `urban-stem-cell-quiescence` | the sections on entering, keeping and leaving the resting state. **In part:** not how daughters change that leave the niche |
| `cell-biology/organoid` | `davies-kidney-organoids` | introduction |
| | `zietek-organoids` | section "What Are Organoids?" |
| `cell-biology/cell-cycle-switch` | `simonini-cell-cycle-plant-gametes` | section "Cell cycle regulation in Arabidopsis" |
| `cell-biology/cell-fate-landscape` | `claussen-physical-principles-morphogenesis` | section "Topology of cell differentiation" |
| `cell-biology/whole-cell-model` | `landon-genome-driven-cell-engineering` | Box 1 and section "Whole-cell models" |
| `cell-biology/actin-network` | `fassler-actin-cryo-em` | "The multiscale regulation of the actin cytoskeleton" and the sections after it |
| `ecology/climate-carbon-feedback` | `varney-soil-carbon-turnover-warming` | abstract and introduction |
| `ecology/neutral-biodiversity-theory` | `condit-thirty-years-forest-census`, for trees | sections "Theory" and "Discussion" |
| | `behrenfeld-neutral-theory-plankton-biodiversity`, for plankton | abstract |
| `ecology/ecological-network` | `gaiarsa-interaction-strength-cascading-effects` | introduction and discussion |
| | `bascompte-plant-pollinator-networks`, `bluthgen-critical-evaluation-network-approaches` | abstracts |
| `ecology/species-diversity` | `bynum-biodiversity` | the book's first page, on richness and evenness |
| `genetics/genetic-rescue` | `minter-genetic-diversity` | section "What Happens When Genetic Diversity is Low?". It doesn't say that the gain may fade |
| `genetics/genetic-privacy` | `casaletto-federated-analysis` | section "Reconstruction Attacks". **In part:** not how a search finds somebody through relatives |
| `microbiology-and-immunology/fungus-farming` | `batey-fungus-growing-ants-pathogens` | section "Introduction: farmers at war" |
| `quantum-computing/data-loading` | `du-quantum-machine-learning` | section 2.3 |
| | `montanaro-quantum-algorithms` | section 6. **In part:** neither says how many gates an arbitrary list takes |
| `quantum-computing/dequantised-algorithms` | `larose-quantum-computational-advantage` | sections 2.1, 2.2.4 and 2.2.5. **In part:** not how ordinary methods learned to sample the data |
| `quantum-computing/logical-qubit-experiments` | `jiang-superconducting-quantum-computing` | Table 4 |
| `quantum-computing/correctable-errors` | `albert-error-correction-zoo` | [its page on finite-dimensional codes](https://errorcorrectionzoo.org/c/qecc_finite), "Knill-Laflamme error-correction conditions" |
| `quantum-computing/classical-simulation` | `larose-quantum-computational-advantage` | section 2.2.4 |
| | `fauseweh-quantum-many-body-simulations` | introduction, one sentence on tensor networks |
| `quantum-computing/cluster-states` | `albert-error-correction-zoo` | [its page on cluster states](https://errorcorrectionzoo.org/c/cluster_state). **In part:** it says that they are enough for any computation, but not why |
| `quantum-computing/adiabatic-computing` | `giovagnoli-quantum-approximate-optimization` | section 2.2 |
| | `montanaro-quantum-algorithms` | section 3.3 |
| `quantum-computing/quantum-annealing` | `montanaro-quantum-algorithms` | section 3.3 |
| | `meller-analogue-quantum-computing` | section 2.5 |
| `quantum-computing/classical-shadows` | `du-quantum-machine-learning` | section 2.3.2 |
| `quantum-computing/whole-machine-benchmarks` | `chen-trapped-ion-benchmarking` | section 3.2. **In part:** not what a single score hides |
| `quantum-computing/quantum-machine-learning` | `du-quantum-machine-learning` | section 1.2.3 |
| `quantum-mechanics/many-body-localisation` | `alishahiha-eigenstate-thermalization-primer` | section 7, among the open questions |
| `quantum-mechanics/many-body-scars` | `alishahiha-eigenstate-thermalization-primer` | section 6.1 |
| `quantum-mechanics/radical-pair-mechanism` | `aiello-quantum-sensing-proteins` | sections 1, 3 and 5. **In part:** nothing on birds |
| `quantum-mechanics/hidden-symmetry` | `antoine-group-theory-symmetry-physics` | section 5.2 |

### Stories of animals, and finished lessons

- **24 animal stories rest on a paper outside the lists**, nearly always the study in which the animal was seen doing it. They are four in cell biology and 20 in quantum mechanics. Six more in ecology and in microbiology and immunology got other sources with their complete maps. A new source for a story means a new independent reader, because the story and its source are sealed.
- **Four finished lessons cite such papers** as evidence, all in quantum mechanics: `first-look-checkpoint`, `seeing-without-touching`, `the-cat-in-the-box` and `two-ways-that-cancel-out`. None of them adapts anything from these papers.

On 27 December 2026 the project owner decided to **replace all of them**: each of these stories gets another source, another story or another animal, and the four lessons are rewritten. Sources come from the lists or from a catalogued textbook. Until its turn comes, each story and lesson stays as it is.

Quantum computing is finished, and so are 14 of the 18 stories in cell biology. Left are `ageing-cells`, `cell-signals`, `growth-signals` and `protein-addresses` in cell biology, which need another animal, then the 20 stories in quantum mechanics, and the four lessons last.

### In the open pull requests

The check of the catalogue fails on a branch that brings a record for a paper outside the lists. So before a merge, such records go, and the map takes a listed paper or a textbook instead.

| Pull request | Records it adds, and how many are for papers outside the lists | Deleted records that its drafts name |
| --- | --- | --- |
| [8](https://github.com/onyxtide/nemwer/pull/8) physics | 58, 49 outside | |
| [9](https://github.com/onyxtide/nemwer/pull/9) mathematics | 116, 71 outside | `bailleul-regularity-structures`, `bartlett-deep-learning-statistical-viewpoint` |
| [12](https://github.com/onyxtide/nemwer/pull/12) biophysics | | `bowman-alphafold-protein-folding`, `chugh-actin-cortex`, `henin-enhanced-sampling-molecular-dynamics`, `lerner-fret-structural-biology`, `liu-chromatin-organization`, `lo-bacterial-electrophysiology`, `morris-protein-function`, `subramanya-molecular-crowding`, `tkacik-information-biochemical-networks`, `zadeh-haghighi-magnetic-field-effects-biology` |
| [13](https://github.com/onyxtide/nemwer/pull/13) chemistry | 89, 73 outside | `capaldo-photocatalyzed-hydrogen-atom-transfer`, `henin-enhanced-sampling-molecular-dynamics`, `jonsson-essential-chemistry-biochemists`, `limmer-aerosol-interfaces`, `perez-botella-zeolites-adsorption-processes`, `vogt-catalyst-carbon-deposits` |
| [15](https://github.com/onyxtide/nemwer/pull/15) botany | | `morlon-phylogenetic-insights-diversification`, `nagel-plant-cryopreservation` |
| [16](https://github.com/onyxtide/nemwer/pull/16) bioinformatics | 119, 90 outside | `ahn-horst-whole-cell-model`, `bowman-alphafold-protein-folding`, `rule-ten-simple-rules-jupyter` |
| [18](https://github.com/onyxtide/nemwer/pull/18) biochemistry | | `jonsson-essential-chemistry-biochemists`, `morris-protein-function`, `sahu-proteasome` |
| [19](https://github.com/onyxtide/nemwer/pull/19) astrophysics | 1, in the lists | `beuther-star-formation-low-high-mass`, `birnstiel-dust-protoplanetary-disks`, `carr-primordial-black-holes`, `christensen-dalsgaard-solar-structure-evolution`, `kara-supermassive-black-holes-x-rays`, `marchant-evolution-massive-binary-stars` |
| [20](https://github.com/onyxtide/nemwer/pull/20) space science | 188, 59 outside | `christensen-dalsgaard-solar-structure-evolution`, `kacar-early-microbial-life`, `pappalardo-europa-clipper` |
| [21](https://github.com/onyxtide/nemwer/pull/21) marine biology | 122, 80 outside | `bograd-upwelling-systems-climate-change`, `connell-diversity-rain-forests-coral-reefs`, `herndl-prokaryotes-deep-ocean`, `mojica-marine-viruses`, `rahman-origin-early-evolution-echinoderms` |

Pull requests 22, 23, 25 and 26 bring no records and name none of the deleted ones.

## The six new subjects

Computer science, AI and machine learning, robotics, Earth science, ecology, and microbiology and immunology. The chapters that moved from biology to the last two brought their sources along.

- **Start at the subject's own page**, for example [ecology](../sources/subjects/ecology.md). It names books and courses to begin with, work packages, the gaps, and what to watch out for.
- **Most founding papers aren't open**, such as those of Turing, Shannon, Hutchinson and Kalman, so they aren't in our lists. The textbooks teach the same ideas.
- **Several of the best-known textbooks aren't open either.** `watch_out` on each page says which ones, and what to use instead.
- **Each shared record names every subject whose map uses it.** That was brought up to date on 27 December 2026, after all six maps were merged.

## Permissions

The letters and the replies are private, so they aren't in this repository. The project owner has them.

| Source | Owner | State | What it means for lessons |
| --- | --- | --- | --- |
| *Fundamentals of Biochemistry*, [`jakubowski-fundamentals-biochemistry`](../sources/records/jakubowski-fundamentals-biochemistry.yaml) | Patricia Flatt, co-author | **Agreed** on 23 December 2026, on three conditions: non-commercial, CC BY-NC-SA 4.0, and someone has checked the lesson for accuracy. AI may draft lessons and activities | Combined with Henry Jakubowski's agreement, the full book is now open under `adapt-nc` |
| The same book | Henry Jakubowski, co-author | **Agreed** on 23 December 2026, on the same conditions: non-commercial use under CC BY-NC-SA 4.0, and AI drafting lessons as long as a person checks the work for accuracy | Full book is now `adapt-nc` (CC BY-NC-SA 4.0); every lesson built from it must be checked for accuracy by a human, not only an AI reader |
| 42 records with text from OpenStax: 9 current books or books built on them (`ask-first`), and 33 older copies and adaptations (`ai_terms: unclear`) | OpenStax | **Under review.** Asked on 23 December 2026 whether AI may draft lessons from its text; OpenStax replied that the request is under review (can take eight weeks or longer). OpenStax also knows about the donations | Leave the current editions alone (`ask-first`). Older copies only under the [four rules](../sources/README.md#older-openstax-copies), and only when nothing else covers the topic |
| *Principles of Heliophysics*, [`schrijver-principles-heliophysics`](../sources/records/schrijver-principles-heliophysics.yaml) | its authors | **Not asked yet** | It could help space science, which is thin on the Sun |

Look for an answer from OpenStax around 20 January and 22 February 2027, and ask again if there is none.

### What biochemistry can use today

- **For CC BY-SA lessons:** the "Understanding Biochemistry" articles and the other open sources on the [subject's page](../sources/subjects/biochemistry.md). There is no complete textbook among them.
- **For NonCommercial lessons:** the full *Fundamentals of Biochemistry* (`jakubowski-fundamentals-biochemistry`) is now open under `adapt-nc` (CC BY-NC-SA 4.0), alongside *Biochemistry: Free For All* (`ahern-biochemistry`) and the two earlier books, one by each of the same authors (`flatt-defining-life-molecular-level` and `jakubowski-biochemistry-online`). Check the origin and licence of figures drawn from other sources; the earlier books' records say what to leave out.
- **Legacy record:** `jakubowski-fundamentals-biochemistry-open-pages` (which originally covered the nine pages labelled CC BY 4.0) is kept under `adapt-nc` so existing links never break; prefer `jakubowski-fundamentals-biochemistry` for new work.
- **The accuracy check.** Both authors' agreement requires a person to check every lesson built from *Fundamentals of Biochemistry* for accuracy. Both records carry `person_check: true`, so `nemwer check` requires `--by person` and `nemwer build` holds those lessons until signed. Lessons built from *Fundamentals of Biochemistry* will wait for a human sign-off (`--by person`), while other open biochemistry books (`flatt-defining-life-molecular-level`, `jakubowski-biochemistry-online`, etc.) can be used without waiting.

### Money

Nemwer will have no adverts and no paid plans, only voluntary donations through Ko-fi and PayPal. 107 records are NonCommercial and stay usable only while a donation unlocks nothing, every lesson is free for everyone, and the donation button sits outside the lessons. The reasons are in [`sources/README.md`](../sources/README.md#four-kinds-of-source). Ask the owners again before that ever changes.

## What is unfinished

### The licence check of papers and books

The licence of 757 sources that lessons may adapt rests only on what the publisher registered, mostly at Crossref (`checked_how: publisher-deposit`). **531 of them are already named in a merged map or a lesson, so begin with those.** This is what is left:

| How many | Named already | What | Where to read the licence |
| --- | --- | --- | --- |
| 12 | 2 | PubMed Central only has the authors' manuscript, under terms for text mining: `aroca-crevillen-neutrophils-physiology-pathology`, `evrony-single-cell-dna-sequencing`, `haidar-pharmacogenomics-preemptive-testing`, `hemenway-plant-epigenetics`, `jaeschke-acetaminophen-hepatotoxicity`, `kim-mutational-signatures`, `kubar-qm-mm-biomolecular-machines`, `marand-cis-regulatory-elements-plants`, `marshall-flagellar-length`, `paggi-molecular-docking`, `roston-isotope-effects-enzyme-hydrogen-transfer`, `tan-genomic-analysis-admixed-populations` | the publisher's page |
| 3 | 0 | PubMed Central gave no licence: `hathaway-solar-cycle` (PMC4841188), `lyumkis-cryo-em-single-particle` (PMC6442032), `nolan-brassinosteroids` (PMC7008487) | the article's page |
| 86 | 81 | The entry in PubMed Central names the same kind of licence. Only the article's own words are missing | the article's page, a quick look |
| 99 | 90 | Explainers from *Frontiers for Young Minds*, a journal that is CC BY as a whole | the article's page, a quick look |
| 264 | 191 | Papers from *Annual Reviews*, nearly all without a copy in PubMed Central | the publisher's page |
| 195 | 143 | Other papers from the lists without a copy in PubMed Central | the publisher's page, or arXiv |
| 94 | 20 | Books and handbooks | their own pages |
| 4 | 4 | Papers [outside the lists](#papers-outside-the-lists), which nothing new can use | |

In the lists themselves, `licence_check` says for every paper [where its licence was confirmed](../sources/papers/README.md#columns).

When you have read a licence, set `licence_page`, `checked_on` and `checked_how: "own-site"`. The script [`lic.py`](cell-biology/lic.py) shows what Crossref, Europe PMC and the article say about a record. In the open pull requests, another 393 of the 693 records are `publisher-deposit`.

### Clashes with open pull requests

On 27 December 2026, after the maps of the six new subjects were merged, the records of all 14 open pull requests were compared with the catalogue again. These don't fit. Nobody has changed them yet, because they belong to the subjects. An id in `main` never changes, so the pull request follows `main`.

| Clash | Pull request | What to do |
| --- | --- | --- |
| `casalbuoni-florentine-physics` is in `main` with other notes, and isn't in the lists | [8](https://github.com/onyxtide/nemwer/pull/8) physics | Leave the file out, and take another source |
| One paper, two ids: `kvon-snake-limb-enhancer`, and `kvon-progressive-loss-function-limb` in `main`. It isn't in the lists | [16](https://github.com/onyxtide/nemwer/pull/16) bioinformatics | Leave the file out, and take another source |
| `bradlyn-berry-phases-topology` and `zhang-dive-into-deep-learning` are in `main` with other notes or subjects | [9](https://github.com/onyxtide/nemwer/pull/9) mathematics | Keep the files from `main`, and add `mathematics` to the first |
| One paper, two ids: `lohmann-magnetic-maps-animal-navigation`, and `lohmann-magnetic-maps` in `main` | [9](https://github.com/onyxtide/nemwer/pull/9) mathematics | Use the id from `main`, and add `mathematics` |
| `freer-dvm-hide-and-seek`, `ling-soft-shell-crabs`, `lohmann-magnetic-maps`, `martini-dark-ocean-full-lights` and `schuster-are-all-sponges-spongy` are in `main` with other notes or subjects | [21](https://github.com/onyxtide/nemwer/pull/21) marine biology | Keep the files from `main`, and add `marine-biology` to `lohmann-magnetic-maps` |
| Six papers have another id in `main`: `ballentine-life-among-sand-grains` is `ballentine-life-sand-grains` there, `di-lorenzo-pacific-decadal-variability` is `lorenzo-modes-mechanisms-pacific-decadal`, `goulet-connections-on-the-reef` is `goulet-clownfish-anemones`, `pruss-cambrian-marine-realm` is `pruss-life-edge-cambrian-marine`, `roque-dorbcastel-fish-algae-oysters` is `dorbcastel-fish-algae-oysters-winning`, and `van-hespen-nature-sea-level-rise` is `hespen-nature-against-sea-level-rise` | [21](https://github.com/onyxtide/nemwer/pull/21) marine biology | Use the ids from `main` |

### Records that nobody has written yet

Compare each paper with [the lists](../sources/papers/README.md) first, because `build.py record` starts only from them.

- **Biochemistry** ([18](https://github.com/onyxtide/nemwer/pull/18)): 82 sources in `handoff/biochemistry-sources.csv` of that branch. 79 of them are papers, and only 10 of those are in the lists.
- **Botany** ([15](https://github.com/onyxtide/nemwer/pull/15)): 130 papers in `handoff/botany/sources-to-record.csv`, of which 41 are in the lists, and ten web pages and books.
- **Astrophysics** ([19](https://github.com/onyxtide/nemwer/pull/19)): its drafts name 105 papers by DOI, of which 65 are in the lists. None of those for the animal stories is.

### Gaps

The column "Thin on" in the [table of subjects](../sources/README.md#subjects) names what each subject lacks. The widest gaps:

- **First 21 subjects:** a biochemistry textbook that isn't NonCommercial, a general biophysics textbook, invertebrates, topology and measure theory, a textbook on how drugs work, and introductory astronomy without OpenStax text.
- **Six new subjects:** a full university textbook of ecology, minerals and weather at university level, compilers and computer graphics, the older kind of AI (search, logic and planning), walking robots, and fungi and protists for beginners.

## How to update the catalogue

```sh
python3 sources/build.py check          # after every change
python3 sources/build.py                # rebuild the generated pages
python3 sources/build.py record <doi>   # start a record for a listed paper, and only for those
python3 sources/build.py retractions    # every few weeks, and before lessons are published
```

- **Add a source:** follow [Adding a source](../sources/README.md#adding-a-source). [`records/README.md`](../sources/records/README.md) explains every field.
- **One paper gets one record, on all branches together.** Before you write a record, look whether an open pull request already has one with the same DOI, and copy that file as it is. The check sees only your own branch, and it refuses two records with one DOI as soon as both are merged. On 27 December 2026, 28 papers had two ids in the maps of the new subjects.
- **In a subject's pull request,** add record files only. Rebuild the generated pages in one go after merging, so that pull requests don't touch the same files.
- **When an owner answers,** change `licence`, `ai_terms` and `use`. Write in `licence_note` who agreed, to what, and when. Don't copy the letter or any address. Then look at the subject's `watch_out`, `start_here` and `work_packages`: the last two only take `adapt` sources.
- **When a licence turns out to be stricter,** change the record, take the paper out of `sources/papers/*.csv`, add its id to `stricter_licence` in `sources/papers/outside.json`, and look for lessons that already use it.
- **When nothing names a paper outside the lists any more,** delete its record and its line in `outside.json`. The check complains if you forget one of the two.
- **When the project owner has a new list,** replace the CSV files. The check then names every record that isn't in it.
- **Never** change an `id` that is in `main`, edit a generated page by hand, or put a CC BY-SA source and a NonCommercial one into the same lesson.

## Traps

- **Labels can be wrong.** Crossref, OpenAlex, LibreTexts and the Open Textbook Library have all been wrong at least once. The strictest label counts. Examples are in [`sources/README.md`](../sources/README.md#labels-that-are-wrong).
- **The web page and the PDF of one article can disagree.** `thompson-four-central-points-coevolution` and `thanukos-adaptation-got-its-start`, from *Evolution: Education and Outreach*, are CC BY on their web pages and NonCommercial in their PDFs. So read the PDF of every older article in this journal, and don't trust the web page alone.
- **New editions get stricter:** OpenStax, PhET (from 29 March 2026), Illustrative Mathematics v.360, and Annual Reviews, which announced CC BY-NC-ND for its volumes of 2026. Some of its articles of 2026 still show CC BY, so look at the article itself.
- **CK-12 forbids all AI use,** also for its pages inside LibreTexts books.
- **Pictures often have their own licence.** Look at each caption.
- **PubMed Central** is quickest to read from its open storage: `https://pmc-oa-opendata.s3.amazonaws.com/PMC<number>.1/PMC<number>.1.json` has the licence as `license_code`. "TDM" means text mining only, so that copy isn't open.
- **An OpenAlex key** is only needed to look for more candidates. What gets into the lists is the project owner's decision, and the project owner has the key. Keep it in an environment variable, never in a file.

## Next steps, in order

1. **Give [the animal stories and four lessons](#stories-of-animals-and-finished-lessons)** a source from the lists or a textbook. Each one needs a new independent reader.
2. **Look for a source for [the six ideas that have none](#ideas-without-a-source)**, and for the seventeen of genetics. A change of `sources` needs no new reader.
3. **Read the licences** of the sources that merged maps already name, always before a lesson adapts one. Then do the rest, subject by subject.
4. **When a subject's pull request is ready,** take out [what isn't in the lists](#in-the-open-pull-requests), settle its [clashes](#clashes-with-open-pull-requests), add the subject to the records that it shares with another one, merge it, and run `python3 sources/build.py` once.
5. **Find a person who can check biochemistry lessons for accuracy**, before the first one from *Fundamentals of Biochemistry* is published.
6. **When OpenStax answers,** update its 42 records and the section [Older OpenStax copies](../sources/README.md#older-openstax-copies). After a yes, many introductory books open up. After a no, lessons built on that text have to be rewritten.
7. **Ask the authors of *Principles of Heliophysics*.**
8. **An idea for the tools:** let `nemwer online` compare each record's licence with the one in PubMed Central, so that a wrong label is found by itself.
