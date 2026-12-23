# Handoff: the source catalogue

State on 23 December 2026. This page is for whoever looks after [`sources/`](../sources/README.md) next: what is done, who has given permission for what, what is unfinished, and what to do first.

## In short

- The catalogue is finished as a first version and in use: **740 records and 9,849 papers in 21 subjects**. Every record says where its licence was read and what a lesson may do with the source.
- **Three owners were asked for permission. One has agreed, two haven't answered yet.** 41 records wait for OpenStax, and the deepest biochemistry book waits for the second of its two authors.
- **The licence of 283 papers and books rests only on what the publisher registered.** That is nearly always right, but not always. Read the article itself before a lesson adapts it.
- The papers were picked by title, journal and number of citations, **not by reading them**. So read a paper before you build on it.
- The subjects' open pull requests add 896 more records. Nearly all of them fit together. [Three don't](#three-clashes-between-open-pull-requests).

## Where things are

| Place | What it holds | Written |
| --- | --- | --- |
| [`sources/README.md`](../sources/README.md) | The way in: table of subjects, the four kinds of source, sources that need care | by hand, except the table |
| [`sources/records/`](../sources/records/README.md) | One file per source, with its licence. The only place to correct a fact about a source | by hand |
| `sources/subjects/<subject>.json` | Gaps, where to start, work packages | by hand |
| `sources/subjects/<subject>.md` | The page of each subject | by `build.py` |
| [`sources/papers/`](../sources/papers/README.md) | Lists of open papers to search, one per subject | by hand, from OpenAlex |
| [`sources/libraries.md`](../sources/libraries.md) | Libraries of books, pictures and data, how to check a licence on each, and [sites nobody has checked yet](../sources/libraries.md#not-checked-yet) | by hand |

## Permissions

The letters and the replies are private, so they aren't in this repository. The project owner has them.

| Source | Owner | State | What it means for lessons |
| --- | --- | --- | --- |
| *Fundamentals of Biochemistry*, [`jakubowski-fundamentals-biochemistry`](../sources/records/jakubowski-fundamentals-biochemistry.yaml) | Patricia Flatt, co-author | **Agreed** on 23 December 2026, on three conditions: non-commercial, CC BY-NC-SA 4.0, and someone has checked the lesson for accuracy. AI may draft lessons and activities | Not enough on its own. Both authors worked on most chapters, so their parts can't be told apart |
| The same book | Henry Jakubowski, co-author | **Awaited.** Asked on 23 December 2026 | The book stays `ask-first`. Don't adapt it yet |
| 41 records with text from OpenStax: 9 current books or books built on them (`ask-first`), and 32 older copies and adaptations (`ai_terms: unclear`) | OpenStax | **Awaited.** Asked on 23 December 2026 whether AI may draft lessons from its text. The review can take eight weeks or longer. OpenStax also knows about the donations | Leave the current editions alone. Older copies only under the [four rules](../sources/README.md#older-openstax-copies), and only when nothing else covers the topic |
| *Principles of Heliophysics*, [`schrijver-principles-heliophysics`](../sources/records/schrijver-principles-heliophysics.yaml) | its authors | **Not asked yet** | It could help space science, which is thin on the Sun |

Look for answers around 20 January 2027 (biochemistry) and 22 February 2027 (OpenStax), and ask again if there are none.

### What biochemistry can use today

- **For CC BY-SA lessons:** the "Understanding Biochemistry" articles and the other open sources on the [subject's page](../sources/subjects/biochemistry.md). There is no complete textbook among them.
- **For NonCommercial lessons:** *Biochemistry: Free For All* (`ahern-biochemistry`) and two earlier books, one by each of the same authors, which are new in the catalogue: `flatt-defining-life-molecular-level` and `jakubowski-biochemistry-online`. Their own pages show the licence, so they don't depend on the open answer. Their records say what to leave out.
- **From *Fundamentals of Biochemistry* itself:** only the nine pages labelled CC BY 4.0, and only in NonCommercial lessons (`jakubowski-fundamentals-biochemistry-open-pages`). Five pages that this record used to allow are labelled CC BY-SA 4.0. That label and a non-commercial condition can't both be met in one lesson, so those pages wait too.
- **The accuracy check.** Patricia Flatt's agreement doesn't say who has to check. The safe reading is a person who knows biochemistry. The reviews by independent AI readers in `docs/subject-guide.md` don't replace that.

### Money

Nemwer will have no adverts and no paid plans, only voluntary donations through Ko-fi and PayPal. 71 records are NonCommercial and stay usable only while a donation unlocks nothing, every lesson is free for everyone, and the donation button sits outside the lessons. The reasons are in [`sources/README.md`](../sources/README.md#four-kinds-of-source). Ask the owners again before that ever changes.

## What came with this page

- The answer of Patricia Flatt is in the records, and the two earlier books are added.
- `stollar-protein-structure` was wrong: Crossref says CC BY, but the article says CC BY-NC-ND. It is now `cite-only`, and out of the paper lists and work packages.
- 104 records now rest on the licence in the article itself. It was read in PubMed Central and matched each time.

## What is unfinished

### The licence check of the papers

The catalogue began with 388 records that rest only on what the publisher registered, mostly at Crossref (`checked_how: publisher-deposit`). 105 could be compared with the article itself: 104 matched and one was wrong. These 283 are left:

| How many | What | Where to read the licence |
| --- | --- | --- |
| 14 | PubMed Central only has the authors' manuscript, under terms for text mining: `aroca-crevillen-neutrophils-physiology-pathology`, `bowman-alphafold-protein-folding`, `evrony-single-cell-dna-sequencing`, `haidar-pharmacogenomics-preemptive-testing`, `hemenway-plant-epigenetics`, `jaeschke-acetaminophen-hepatotoxicity`, `kelly-phosphodiesterases`, `kim-mutational-signatures`, `kubar-qm-mm-biomolecular-machines`, `liu-chromatin-organization`, `marand-cis-regulatory-elements-plants`, `paggi-molecular-docking`, `tan-genomic-analysis-admixed-populations`, `watanabe-synaptic-vesicle-recycling` | the publisher's page |
| 2 | PubMed Central gave no licence: `lyumkis-cryo-em-single-particle` (PMC6442032), `nolan-brassinosteroids` (PMC7008487) | the article's page |
| 267 | Not compared yet. 107 of them were searched for in PubMed Central and aren't there. The rest are mostly physics, mathematics, engineering, earth science and books | the publisher's page, or arXiv |

When you have read a licence, set `licence_page`, `checked_on` and `checked_how: "own-site"`. The script `lic.py` in pull request [17](https://github.com/onyxtide/nemwer/pull/17) (`handoff/cell-biology/`) shows what Crossref, Europe PMC and the article say about a record. In the open pull requests, another 573 of the 896 new records are `publisher-deposit`.

### Three clashes between open pull requests

Put together on 23 December 2026, 21:05 UTC, the records of all open pull requests passed the check except for these. Nobody has changed them yet, because they belong to the subjects.

| Clash | Pull requests | What to do |
| --- | --- | --- |
| Both add `ahn-horst-whole-cell-model.yaml`, with different `subjects` and `notes` | [16](https://github.com/onyxtide/nemwer/pull/16) bioinformatics, [17](https://github.com/onyxtide/nemwer/pull/17) cell biology | Keep one file and name both subjects in it |
| One paper, two ids: `kvon-snake-limb-enhancer` and `kvon-progressive-loss-function-limb` | [16](https://github.com/onyxtide/nemwer/pull/16) bioinformatics, [11](https://github.com/onyxtide/nemwer/pull/11) biology | Keep one id, and use it in both maps |
| One paper, two ids: `lohmann-magnetic-maps-animal-navigation` and `lohmann-magnetic-maps` | [9](https://github.com/onyxtide/nemwer/pull/9) mathematics, [21](https://github.com/onyxtide/nemwer/pull/21) marine biology | Keep one id, and use it in both maps |

Settle them before the second pull request of each pair is merged, because an id in `main` never changes. Biochemistry ([18](https://github.com/onyxtide/nemwer/pull/18)) still has 82 records to write, and botany ([15](https://github.com/onyxtide/nemwer/pull/15)) and astrophysics ([19](https://github.com/onyxtide/nemwer/pull/19)) have some too.

### Gaps

The column "Thin on" in the [table of subjects](../sources/README.md#subjects) names what each subject lacks. The widest gaps: a biochemistry textbook that isn't NonCommercial, a general biophysics textbook, invertebrates, topology and measure theory, a textbook on how drugs work, and introductory astronomy without OpenStax text.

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
- **New editions get stricter:** OpenStax, PhET (from 29 March 2026), Annual Reviews (2026 volumes) and Illustrative Mathematics v.360.
- **CK-12 forbids all AI use,** also for its pages inside LibreTexts books.
- **Pictures often have their own licence.** Look at each caption.
- **PubMed Central** is quickest to read from its open storage: `https://pmc-oa-opendata.s3.amazonaws.com/PMC<number>.1/PMC<number>.1.json` has the licence as `license_code`. "TDM" means text mining only, so that copy isn't open.
- **An OpenAlex key** is only needed to repeat the search for papers. The project owner has one. Keep it in an environment variable, never in a file. The free plan was enough.

## Next steps, in order

1. Merge the pull request that adds this page. It changes no `id`, and no other open pull request touches the same files.
2. Settle the three clashes above, then merge the subjects' pull requests as they become ready. After that, run `python3 sources/build.py` once.
3. Ask Henry Jakubowski for the same agreement, with four points: non-commercial lessons under CC BY-NC-SA 4.0, AI drafting with an accuracy check, which figures come from elsewhere, and the voluntary donations, which the first letter didn't mention. The project owner sends all letters personally.
4. Find a person who can check biochemistry lessons for accuracy, before the first one from these books is published.
5. Read the licences of the 14 manuscripts and the 2 unclear papers at their publishers. Then do the rest subject by subject, always before a lesson adapts the paper.
6. When OpenStax answers, update its 41 records and the section [Older OpenStax copies](../sources/README.md#older-openstax-copies). After a yes, many introductory books open up. After a no, lessons built on that text have to be rewritten.
7. Ask the authors of *Principles of Heliophysics*.
8. An idea for the tools: let `nemwer online` compare each record's licence with the one in PubMed Central, so that a wrong label is found by itself.
