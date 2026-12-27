# Handoff: the source catalogue

State on 26 December 2026. This page is for whoever looks after [`sources/`](../sources/README.md) next: what is done, who has given permission for what, what is unfinished, and what to do first.

## In short

- The catalogue covers all 27 subjects: **1,586 records and 10,902 papers**. Every record says where its licence was read and what a lesson may do with the source.
- **The six subjects that were added on 26 December have their sources, so their maps can start.** Read [what to know about them](#the-six-new-subjects) first.
- **Three owners were asked for permission.** Both co-authors of *Fundamentals of Biochemistry* have agreed. OpenStax replied that the request is under review, and 42 records still wait for it.
- **The licence of 639 open sources rests only on what the publisher registered.** That is nearly always right, but not always. Read the article itself before a lesson adapts it.
- The papers were picked by title, journal and number of citations, and those on the pages of the new subjects by their abstracts too, **not by reading them in full**. So read a paper before you build on it.
- The subjects' open pull requests add 687 more records. Nearly all of them fit together. [Five don't](#five-clashes-with-open-pull-requests).

## Where things are

| Place | What it holds | Written |
| --- | --- | --- |
| [`sources/README.md`](../sources/README.md) | The way in: table of subjects, the four kinds of source, sources that need care | by hand, except the table |
| [`sources/records/`](../sources/records/README.md) | One file per source, with its licence. The only place to correct a fact about a source | by hand |
| `sources/subjects/<subject>.json` | Gaps, where to start, work packages | by hand |
| `sources/subjects/<subject>.md` | The page of each subject | by `build.py` |
| [`sources/papers/`](../sources/papers/README.md) | Lists of open papers to search, one per subject | by hand, from OpenAlex |
| [`sources/libraries.md`](../sources/libraries.md) | Libraries of books, pictures and data, how to check a licence on each, and [sites nobody has checked yet](../sources/libraries.md#not-checked-yet) | by hand |

## The six new subjects

Computer science, AI and machine learning, robotics, Earth science, ecology, and microbiology and immunology. They brought 526 new records and 1,053 new papers. 133 older records now name one of them, among them all those of the chapters that moved from biology.

- **Start at the subject's own page**, for example [ecology](../sources/subjects/ecology.md). It names books and courses to begin with, work packages, the gaps, and what to watch out for.
- **Many founding papers can only be cited**, such as those of Turing, Shannon, Hutchinson and Kalman. The textbooks teach the same ideas.
- **Several of the best-known textbooks aren't open either.** `watch_out` on each page says which ones, and what to use instead.
- **Three records are exact copies from open pull requests**, so that nothing clashes later: `zhang-dive-into-deep-learning` ([9](https://github.com/onyxtide/nemwer/pull/9)), `kacar-early-microbial-life` ([20](https://github.com/onyxtide/nemwer/pull/20)) and `connell-diversity-rain-forests-coral-reefs` ([21](https://github.com/onyxtide/nemwer/pull/21)). That is why their `subjects` don't name the new subjects yet. After those merges, add `ai-and-machine-learning`, `microbiology-and-immunology` and `ecology`, in this order.

### Ideas that had no good source

These ideas are on merged maps. Nineteen had no source, or one that doesn't teach them, and `fungus-farming` had only a NonCommercial one. Each summary was compared with a new source, and the maps name it now. Where the last column says "abstract", nothing else could be read, so read the whole paper before the lesson.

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

**Fifteen ideas rest only on works that a lesson may cite but not adapt.** An open review would help each of them:

- **Biology:** `reciprocity`, `family-conflict`, `loss-of-parts`, `genome-reduction`, `life-history-theory`, `antagonistic-pleiotropy` and `disposable-soma`
- **Cell biology:** `tumour-evolution`, `minimal-cell` and `heat-shock-response`
- **Ecology:** `alternative-stable-states`, `resilience` and `early-warning-signals`
- **Quantum computing:** `bqp` and `query-lower-bounds`

**The leafcutter ants.** Their story rests on `leal-dutra-genomic-signatures-domestication`, and the article itself confirms that it is CC BY-NC 4.0. A CC BY-SA lesson can cite it for a fact, but not adapt it. The two open papers in the table tell how the ants farm, and when and where they began.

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

Nemwer will have no adverts and no paid plans, only voluntary donations through Ko-fi and PayPal. 109 records are NonCommercial and stay usable only while a donation unlocks nothing, every lesson is free for everyone, and the donation button sits outside the lessons. The reasons are in [`sources/README.md`](../sources/README.md#four-kinds-of-source). Ask the owners again before that ever changes.

## What is unfinished

### The licence check of papers and books

The licence of 639 sources that lessons may adapt rests only on what the publisher registered, mostly at Crossref (`checked_how: publisher-deposit`). 114 others were compared with the article itself: 113 matched and one was wrong. **207 of the 639 are already named in a merged map, so begin with those.** This is what is left:

| How many | What | Where to read the licence |
| --- | --- | --- |
| 17 | PubMed Central only has the authors' manuscript, under terms for text mining: `aroca-crevillen-neutrophils-physiology-pathology`, `bowman-alphafold-protein-folding`, `debray-ecology-evolution-social-microbiome`, `evrony-single-cell-dna-sequencing`, `haidar-pharmacogenomics-preemptive-testing`, `hemenway-plant-epigenetics`, `jaeschke-acetaminophen-hepatotoxicity`, `kelly-phosphodiesterases`, `kim-mutational-signatures`, `kubar-qm-mm-biomolecular-machines`, `liu-chromatin-organization`, `marand-cis-regulatory-elements-plants`, `paggi-molecular-docking`, `park-sporulate-not-sporulate`, `souque-antibiotic-resistance-scales`, `tan-genomic-analysis-admixed-populations`, `watanabe-synaptic-vesicle-recycling` | the publisher's page |
| 2 | PubMed Central gave no licence: `lyumkis-cryo-em-single-particle` (PMC6442032), `nolan-brassinosteroids` (PMC7008487) | the article's page |
| 3 | Named in PubMed Central's record, but the article's own words couldn't be opened: `card-historical-contingency-antibiotic-resistance`, `catalan-adaptive-multiscapes`, `servajean-population-size-rugged-landscapes` | the publisher's page |
| 57 | Explainers from *Frontiers for Young Minds*, a journal that is CC BY as a whole | the article's page, a quick look |
| 109 | Papers of the six new subjects that aren't in PubMed Central. Two thirds of them are from Annual Reviews | the publisher's page |
| 451 | Not compared yet: 401 sources of the first 21 subjects, and 50 books of the new ones | the publisher's page, PubMed Central, or arXiv |

When you have read a licence, set `licence_page`, `checked_on` and `checked_how: "own-site"`. The script [`lic.py`](cell-biology/lic.py) shows what Crossref, Europe PMC and the article say about a record. In the open pull requests, another 390 of the 687 new records are `publisher-deposit`.

### Five clashes with open pull requests

On 26 December 2026 the records of all 14 open pull requests were compared with the catalogue and with each other. These five don't fit. Nobody has changed them yet, because they belong to the subjects.

| Clash | Pull request | What to do |
| --- | --- | --- |
| `casalbuoni-florentine-physics` is in `main` with other notes | [8](https://github.com/onyxtide/nemwer/pull/8) physics | Keep the file from `main`, and add `physics` to its `subjects` |
| `bradlyn-berry-phases-topology` is in `main` with other notes | [9](https://github.com/onyxtide/nemwer/pull/9) mathematics | Keep the file from `main`, and add `mathematics` |
| `ahn-horst-whole-cell-model` is in `main` with other notes | [16](https://github.com/onyxtide/nemwer/pull/16) bioinformatics | Keep the file from `main`, and add `biophysics` |
| One paper, two ids: `kvon-snake-limb-enhancer`, and `kvon-progressive-loss-function-limb` in `main` | [16](https://github.com/onyxtide/nemwer/pull/16) bioinformatics | Use the id from `main` in the map, leave the other file out, and add `bioinformatics` and `genetics` |
| One paper, two ids: `lohmann-magnetic-maps-animal-navigation` and `lohmann-magnetic-maps` | [9](https://github.com/onyxtide/nemwer/pull/9) mathematics, [21](https://github.com/onyxtide/nemwer/pull/21) marine biology | Keep one id, and use it in both maps |

Settle the last one before the second of the two pull requests is merged, because an id in `main` never changes.

### Records that nobody has written yet

- **Biochemistry** ([18](https://github.com/onyxtide/nemwer/pull/18)): all 82 in `handoff/biochemistry-sources.csv` of that branch.
- **Botany** ([15](https://github.com/onyxtide/nemwer/pull/15)): 129 of the 130 in `handoff/botany/sources-to-record.csv`, and ten web pages and books. `bogdziewicz-mast-seeding` is there already.
- **Astrophysics** ([19](https://github.com/onyxtide/nemwer/pull/19)): about 80 papers, and nearly all sources of the animal stories.

### Gaps

The column "Thin on" in the [table of subjects](../sources/README.md#subjects) names what each subject lacks. The widest gaps:

- **First 21 subjects:** a biochemistry textbook that isn't NonCommercial, a general biophysics textbook, invertebrates, topology and measure theory, a textbook on how drugs work, and introductory astronomy without OpenStax text.
- **Six new subjects:** a full university textbook of ecology, minerals and weather at university level, compilers and computer graphics, the older kind of AI (search, logic and planning), walking robots, and fungi and protists for beginners.

## How to update the catalogue

```sh
python3 sources/build.py check          # after every change
python3 sources/build.py                # rebuild the generated pages
python3 sources/build.py record <doi>   # start a record for a paper from the lists
python3 sources/build.py retractions    # every few weeks, and before lessons are published
```

- **Add a source:** follow [Adding a source](../sources/README.md#adding-a-source). [`records/README.md`](../sources/records/README.md) explains every field.
- **In a subject's pull request,** add record files only. Rebuild the generated pages in one go after merging, so that pull requests don't touch the same files.
- **When an owner answers,** change `licence`, `ai_terms` and `use`. Write in `licence_note` who agreed, to what, and when. Don't copy the letter or any address. Then look at the subject's `watch_out`, `start_here` and `work_packages`: the last two only take `adapt` sources.
- **When a licence turns out to be stricter,** change the record, take the paper out of `sources/papers/*.csv`, and look for lessons that already use it.
- **Never** change an `id` that is in `main`, edit a generated page by hand, or put a CC BY-SA source and a NonCommercial one into the same lesson.

## Traps

- **Labels can be wrong.** Crossref, OpenAlex, LibreTexts and the Open Textbook Library have all been wrong at least once. The strictest label counts. Examples are in [`sources/README.md`](../sources/README.md#labels-that-are-wrong).
- **The web page and the PDF of one article can disagree.** `thompson-four-central-points-coevolution` and `thanukos-adaptation-got-its-start`, from *Evolution: Education and Outreach*, are CC BY on their web pages and NonCommercial in their PDFs. So read the PDF of every older article in this journal, and don't trust the web page alone.
- **New editions get stricter:** OpenStax, PhET (from 29 March 2026), Illustrative Mathematics v.360, and Annual Reviews, which announced CC BY-NC-ND for its volumes of 2026. Some of its articles of 2026 still show CC BY, so look at the article itself.
- **CK-12 forbids all AI use,** also for its pages inside LibreTexts books.
- **Pictures often have their own licence.** Look at each caption.
- **PubMed Central** is quickest to read from its open storage: `https://pmc-oa-opendata.s3.amazonaws.com/PMC<number>.1/PMC<number>.1.json` has the licence as `license_code`. "TDM" means text mining only, so that copy isn't open.
- **An OpenAlex key** is only needed to repeat the search for papers. The project owner has one. Keep it in an environment variable, never in a file. The free plan was enough.

## Next steps, in order

1. **Start the maps of the new subjects** from their pages in `sources/subjects/`.
2. **Read the licences** of the sources that merged maps already name, always before a lesson adapts one. Then do the rest, subject by subject.
3. **When a subject's pull request is ready,** settle its clash above, merge it, and run `python3 sources/build.py` once.
4. **Find a person who can check biochemistry lessons for accuracy**, before the first one from *Fundamentals of Biochemistry* is published.
5. **When OpenStax answers,** update its 42 records and the section [Older OpenStax copies](../sources/README.md#older-openstax-copies). After a yes, many introductory books open up. After a no, lessons built on that text have to be rewritten.
6. **Ask the authors of *Principles of Heliophysics*.**
7. **An idea for the tools:** let `nemwer online` compare each record's licence with the one in PubMed Central, so that a wrong label is found by itself.
