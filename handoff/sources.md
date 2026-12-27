# Handoff: the source catalogue

State on 27 December 2026. This page is for whoever looks after [`sources/`](../sources/README.md) next: what is done, who has given permission for what, what is unfinished, and what to do first.

## In short

- The catalogue covers all 27 subjects: **1,410 records and 8,773 papers**. Every record says where its licence was read and what a lesson may do with the source.
- **Papers come only from [our paper lists](../sources/papers/README.md).** On 27 December 2026 the project owner replaced the first lists with an audited one, and the check refuses the record of any other paper. Textbooks and courses don't have to be listed.
- **59 ideas on merged maps name only papers outside these lists**, so they need another source. [What this means](#papers-outside-the-lists), idea by idea.
- **The six subjects that were added on 26 December have their sources, so their maps can start.** Read [what to know about them](#the-six-new-subjects) first.
- **Three owners were asked for permission.** Both co-authors of *Fundamentals of Biochemistry* have agreed. OpenStax replied that the request is under review, and 42 records still wait for it.
- **The licence of 554 open sources rests only on what the publisher registered.** That is nearly always right, but not always. Read the article itself before a lesson adapts it.
- The papers on the subjects' pages were picked by title, journal and number of citations, and those of the new subjects by their abstracts too, **not by reading them in full**. So read a paper before you build on it.
- The subjects' open pull requests hold 693 record files, and **422 of them are for papers outside the lists**. [What each of them has to change](#in-the-open-pull-requests).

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

- **177 records were deleted.** No map, lesson or animal's story in `main` named them. Git keeps them: `git log --diff-filter=D --name-only -- sources/records` shows their names.
- **172 records stay for now** as `still_used` in [`outside.json`](../sources/papers/README.md#papers-outside-the-lists), because something in `main` names them. Nothing new may name them.
- **4 records stay as `stricter_licence`.** The audited list has these papers as open ones, but the articles themselves are NonCommercial: `thanukos-adaptation-got-its-start`, `thompson-four-central-points-coevolution`, `stollar-protein-structure` and `santos-nanopore-16s-metabarcoding`.

### Ideas that need another source

151 of the 978 ideas on merged maps name a paper outside the lists. 92 of them name another source as well. **These 59 don't:**

| Subject | Ideas |
| --- | --- |
| Biology (16) | `reciprocity`, `family-conflict`, `multicellularity`, `loss-of-parts`, `phenotypic-plasticity`, `small-useful-steps`, `genome-reduction`, `hominins`, `bipedalism`, `natural-experiment`, `origin-of-multicellularity`, `life-history-theory`, `antagonistic-pleiotropy`, `disposable-soma`, `fitness-landscape`, `evolvability` |
| Cell biology (21) | `lineage-tracing`, `segmentation-clock`, `cell-sorting`, `collective-migration`, `tumour-evolution`, `tumour-microenvironment`, `cell-cortex`, `asgard-archaea`, `archaeal-cell-division`, `minimal-cell`, `synthetic-cell`, `cell-polarity`, `mitochondrial-dynamics`, `heat-shock-response`, `organ-size`, `stem-cell-niche`, `organoid`, `cell-cycle-switch`, `cell-fate-landscape`, `whole-cell-model`, `actin-network` |
| Ecology (3) | `alternative-stable-states`, `resilience`, `early-warning-signals` |
| Genetics (3) | `genetic-rescue`, `variant-effect-prediction`, `genetic-privacy` |
| Quantum computing (11) | `data-loading`, `dequantised-algorithms`, `logical-qubit-experiments`, `correctable-errors`, `classical-simulation`, `cluster-states`, `adiabatic-computing`, `quantum-annealing`, `classical-shadows`, `whole-machine-benchmarks`, `quantum-machine-learning` |
| Quantum mechanics (5) | `many-body-localisation`, `many-body-scars`, `lamb-shift`, `radical-pair-mechanism`, `hidden-symmetry` |

- **Replace them with a listed paper or a catalogued textbook that teaches the idea.** Compare the idea's summary with the text first. A change of `sources` needs no new reader.
- **An empty entry is better than a wrong one.** Where nothing teaches the idea, leave `sources` empty, and the check keeps showing the gap.

### Stories of animals, and finished lessons

- **91 of the 158 animal stories rest on a paper outside the lists**, nearly always the study in which the animal was seen doing it. A new source for a story means a new independent reader, because the story and its source are sealed.
- **Four finished lessons cite such papers** as evidence, all in quantum mechanics: `first-look-checkpoint`, `seeing-without-touching`, `the-cat-in-the-box` and `two-ways-that-cancel-out`. None of them adapts anything from these papers.

On 27 December 2026 the project owner decided to **replace all of them**: each of these stories gets another source, another story or another animal, and the four lessons are rewritten. Sources come from the lists or from a catalogued textbook. Until its turn comes, each story and lesson stays as it is.

### In the open pull requests

The check of the catalogue fails on a branch that brings a record for a paper outside the lists. So before a merge, such records go, and the map takes a listed paper or a textbook instead.

| Pull request | Records it adds, and how many are for papers outside the lists | Deleted records that its drafts name |
| --- | --- | --- |
| [8](https://github.com/onyxtide/nemwer/pull/8) physics | 58, 49 outside | |
| [9](https://github.com/onyxtide/nemwer/pull/9) mathematics | 116, 71 outside | `bailleul-regularity-structures`, `bartlett-deep-learning-statistical-viewpoint` |
| [12](https://github.com/onyxtide/nemwer/pull/12) biophysics | | `bowman-alphafold-protein-folding`, `henin-enhanced-sampling-molecular-dynamics`, `lerner-fret-structural-biology`, `lo-bacterial-electrophysiology`, `morris-protein-function`, `subramanya-molecular-crowding`, `tkacik-information-biochemical-networks` |
| [13](https://github.com/onyxtide/nemwer/pull/13) chemistry | 89, 73 outside | `capaldo-photocatalyzed-hydrogen-atom-transfer`, `henin-enhanced-sampling-molecular-dynamics`, `jonsson-essential-chemistry-biochemists`, `limmer-aerosol-interfaces`, `perez-botella-zeolites-adsorption-processes`, `vogt-catalyst-carbon-deposits` |
| [15](https://github.com/onyxtide/nemwer/pull/15) botany | | `nagel-plant-cryopreservation` |
| [16](https://github.com/onyxtide/nemwer/pull/16) bioinformatics | 119, 90 outside | `bowman-alphafold-protein-folding`, `rule-ten-simple-rules-jupyter` |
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
- **One record is an exact copy from an open pull request**, so that nothing clashes later: `zhang-dive-into-deep-learning` ([9](https://github.com/onyxtide/nemwer/pull/9)). That is why its `subjects` don't name the new subject yet. After that merge, add `ai-and-machine-learning`.

### Ideas that had no good source

These ideas are on merged maps. Nineteen had no source, or one that doesn't teach them, and `fungus-farming` had only a NonCommercial one. Each summary was compared with a new source, and the maps name it now. Where the last column says "abstract", nothing else could be read, so read the whole paper before the lesson.

**Eight of these papers aren't in our lists**, so nothing new can use them: `schimel-carbon-cycle-climate-feedbacks`, `nilsson-evolution-eyes-visually-guided`, `oconnor-temperature-metabolism-ecosystems`, `lopez-human-dispersal-out-of-africa`, `quandt-citrate-metabolic-innovation`, `servajean-population-size-rugged-landscapes`, `catalan-adaptive-multiscapes` and `branstetter-dry-habitats-agriculture-ants`. `biology/small-useful-steps` and `biology/fitness-landscape` have no other source.

| Idea | Source | Where it says so |
| --- | --- | --- |
| `ecology/climate-carbon-feedback` | `varney-soil-carbon-turnover-warming` | abstract and introduction |
| | `schimel-carbon-cycle-climate-feedbacks` | abstract |
| `ecology/neutral-biodiversity-theory` | `condit-thirty-years-forest-census`, for trees | sections "Theory" and "Discussion" |
| | `behrenfeld-neutral-theory-plankton-biodiversity`, for plankton | abstract |
| `ecology/ecological-network` | `gaiarsa-interaction-strength-cascading-effects` | introduction and discussion |
| | `bascompte-plant-pollinator-networks`, `bluthgen-critical-evaluation-network-approaches` | abstracts |
| `ecology/species-diversity` | `bynum-biodiversity` | the book's first page, on richness and evenness |
| `biology/cost-of-sex` | `roze-disentangling-benefits-sex` | Box 1 |
| `biology/exaptation` | `thanukos-adaptation-got-its-start`, NonCommercial | section "What is Exaptation?" |
| | `burkett-story-of-dinosaurs`, for the feathers | the week on feathers and flight |
| `biology/small-useful-steps` | `nilsson-evolution-eyes-visually-guided` (2009, CC BY) | section "Synthesis and outlook" |
| `biology/giant-virus` | `queiroz-amoebae-very-large-viruses` | abstract |
| `biology/metabolic-theory-of-ecology` | `oconnor-temperature-metabolism-ecosystems`, `vasseur-organism-size-ecosystem` | abstracts |
| `biology/scientific-theory` | `nelson-nature-of-science-evolution` | "Instructional example 1", topic 3, and "Instructional example 3", group 2 |
| | `bergtrom-cell-molecular-biology` | section 1.2 |
| `biology/origin-of-our-species` | `scerri-subdivided-populations-africa` | first paragraph |
| | `lopez-human-dispersal-out-of-africa`, for the way out of Africa | the whole review |
| `biology/ancient-mixing` | `wolf-archaic-hominin-admixture` | introduction, and the section on how much they mixed |
| `biology/allometric-growth` | `bogin-leg-length-body-proportion` | section 4, where it speaks of Figure 6 |
| | `klingenberg-size-shape-form-allometry` | section on the Huxley–Jolicoeur school |
| `biology/scaling-from-networks` | `savage-sizing-up-allometric-scaling` | introduction, "Assumption 5" and discussion |
| | `harrison-hypometric-metabolic-scaling` | section "Efficient rates of transport through circulatory systems decline" |
| `biology/geographic-mosaic` | `hanifin-phenotypic-mismatches-arms-race` | introduction, and section "Mismatches at the Phenotypic Interface of Coevolution" |
| | `thompson-four-central-points-coevolution` (NonCommercial) | pages 10 and 11 |
| `biology/major-transitions` | `okasha-major-transitions-evolution` | section 2.1 |
| | `bourke-conflict-major-transitions` | section 1(b) |
| | `szilagyi-origin-of-chromosomes`, for the chromosomes | introduction and discussion |
| `biology/historical-contingency` | `quandt-citrate-metabolic-innovation`, `leon-innovation-contingent-adaptive-potential` | introductions |
| | `card-historical-contingency-antibiotic-resistance` | discussion |
| `biology/fitness-landscape` | `servajean-population-size-rugged-landscapes` | introduction |
| | `catalan-adaptive-multiscapes` | section "Background" |
| `biology/long-branch-attraction` | `philippe-more-sequences-not-enough` | section "Hurdles to Phylogenomics" and Box 2 |
| | `philippe-heterotachy-long-branch-attraction` | first paragraph of "Background" |
| `microbiology-and-immunology/fungus-farming` | `batey-fungus-growing-ants-pathogens` | section "Introduction: farmers at war" |
| | `branstetter-dry-habitats-agriculture-ants` | introduction and discussion |

**Seventeen ideas of genetics still have none.** `uv run nemwer check genetics` lists them.

**Two ideas of quantum computing rest only on a work that a lesson may cite but not adapt**, `de-wolf-quantum-computing`: `bqp` and `query-lower-bounds`. An open source would help both.

**The leafcutter ants.** Their story rests on `leal-dutra-genomic-signatures-domestication`. It isn't in our lists, and the article itself confirms that it is CC BY-NC 4.0. How the ants farm is in `batey-fungus-growing-ants-pathogens`, which is open and listed.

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

Nemwer will have no adverts and no paid plans, only voluntary donations through Ko-fi and PayPal. 108 records are NonCommercial and stay usable only while a donation unlocks nothing, every lesson is free for everyone, and the donation button sits outside the lessons. The reasons are in [`sources/README.md`](../sources/README.md#four-kinds-of-source). Ask the owners again before that ever changes.

## What is unfinished

### The licence check of papers and books

The licence of 554 sources that lessons may adapt rests only on what the publisher registered, mostly at Crossref (`checked_how: publisher-deposit`). **207 of them are already named in a merged map or a lesson, so begin with those.** This is what is left:

| How many | Named already | What | Where to read the licence |
| --- | --- | --- | --- |
| 12 | 2 | PubMed Central only has the authors' manuscript, under terms for text mining: `aroca-crevillen-neutrophils-physiology-pathology`, `evrony-single-cell-dna-sequencing`, `haidar-pharmacogenomics-preemptive-testing`, `hemenway-plant-epigenetics`, `jaeschke-acetaminophen-hepatotoxicity`, `kim-mutational-signatures`, `kubar-qm-mm-biomolecular-machines`, `marand-cis-regulatory-elements-plants`, `marshall-flagellar-length`, `paggi-molecular-docking`, `roston-isotope-effects-enzyme-hydrogen-transfer`, `tan-genomic-analysis-admixed-populations` | the publisher's page |
| 3 | 0 | PubMed Central gave no licence: `hathaway-solar-cycle` (PMC4841188), `lyumkis-cryo-em-single-particle` (PMC6442032), `nolan-brassinosteroids` (PMC7008487) | the article's page |
| 59 | 54 | The entry in PubMed Central names the same kind of licence. Only the article's own words are missing | the article's page, a quick look |
| 57 | 3 | Explainers from *Frontiers for Young Minds*, a journal that is CC BY as a whole | the article's page, a quick look |
| 147 | 27 | Papers from *Annual Reviews* without a copy in PubMed Central | the publisher's page |
| 133 | 61 | Other papers from the lists without a copy in PubMed Central | the publisher's page, or arXiv |
| 94 | 11 | Books and handbooks | their own pages |
| 49 | 49 | Papers [outside the lists](#papers-outside-the-lists), which nothing new can use | |

In the lists themselves, `licence_check` says for every paper [where its licence was confirmed](../sources/papers/README.md#columns).

When you have read a licence, set `licence_page`, `checked_on` and `checked_how: "own-site"`. The script [`lic.py`](cell-biology/lic.py) shows what Crossref, Europe PMC and the article say about a record. In the open pull requests, another 393 of the 693 records are `publisher-deposit`.

### Five clashes with open pull requests

On 26 December 2026 the records of all 14 open pull requests were compared with the catalogue and with each other. These five don't fit, and three of them are about papers outside the lists. Nobody has changed them yet, because they belong to the subjects.

| Clash | Pull request | What to do |
| --- | --- | --- |
| `casalbuoni-florentine-physics` is in `main` with other notes, and isn't in the lists | [8](https://github.com/onyxtide/nemwer/pull/8) physics | Leave the file out, and take another source |
| `ahn-horst-whole-cell-model` is in `main` with other notes, and isn't in the lists | [16](https://github.com/onyxtide/nemwer/pull/16) bioinformatics | Leave the file out, and take another source |
| One paper, two ids: `kvon-snake-limb-enhancer`, and `kvon-progressive-loss-function-limb` in `main`. It isn't in the lists | [16](https://github.com/onyxtide/nemwer/pull/16) bioinformatics | Leave the file out, and take another source |
| `bradlyn-berry-phases-topology` is in `main` with other notes | [9](https://github.com/onyxtide/nemwer/pull/9) mathematics | Keep the file from `main`, and add `mathematics` |
| One paper, two ids: `lohmann-magnetic-maps-animal-navigation` and `lohmann-magnetic-maps` | [9](https://github.com/onyxtide/nemwer/pull/9) mathematics, [21](https://github.com/onyxtide/nemwer/pull/21) marine biology | Keep one id, and use it in both maps |

Settle the last one before the second of the two pull requests is merged, because an id in `main` never changes.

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

1. **Find sources for [the 59 ideas](#ideas-that-need-another-source)** that name only papers outside the lists.
2. **Give [91 animal stories and four lessons](#stories-of-animals-and-finished-lessons)** a source from the lists or a textbook. Each one needs a new independent reader.
3. **Start the maps of the new subjects** from their pages in `sources/subjects/`.
4. **Read the licences** of the sources that merged maps already name, always before a lesson adapts one. Then do the rest, subject by subject.
5. **When a subject's pull request is ready,** take out [what isn't in the lists](#in-the-open-pull-requests), settle its clash above, merge it, and run `python3 sources/build.py` once.
6. **Find a person who can check biochemistry lessons for accuracy**, before the first one from *Fundamentals of Biochemistry* is published.
7. **When OpenStax answers,** update its 42 records and the section [Older OpenStax copies](../sources/README.md#older-openstax-copies). After a yes, many introductory books open up. After a no, lessons built on that text have to be rewritten.
8. **Ask the authors of *Principles of Heliophysics*.**
9. **An idea for the tools:** let `nemwer online` compare each record's licence with the one in PubMed Central, so that a wrong label is found by itself.
