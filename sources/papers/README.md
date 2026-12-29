# Paper lists

One list per subject: 8,750 different papers in all. A paper that fits several subjects is in each of their lists. The files are plain CSV, so any spreadsheet program or a few lines of Python can filter them.

**Papers come only from these lists.** Since 27 December 2026 they hold the papers of one list, which the project owner had audited and cleaned. Maps and lessons take their papers from here, and `python3 sources/build.py check` refuses the record of any other paper. A few records are [an exception for now](#papers-outside-the-lists). Books, courses and databases don't have to be listed: the [subject pages](../README.md#subjects) name them.

**These are lists to search, not reading lists.** Every paper here is open, but that doesn't mean it teaches what a lesson needs. The subject pages hold a short selection to begin with.

| What they are | Papers |
| --- | --- |
| Review articles, which sum up what is known about a topic | 6,724 |
| Short explainers from *Frontiers for Young Minds*, written for children and teenagers | 1,509 |
| Preprints on arXiv that teach a topic, such as lecture notes | 155 |
| Tutorials and primers | 144 |
| Lecture notes from *SciPost Physics Lecture Notes*, which are peer reviewed | 111 |
| Research papers | 59 |
| Books | 47 |
| A comment on another paper | 1 |

## Columns

| Column | What it holds |
| --- | --- |
| `title`, `first_author`, `year`, `journal`, `doi` | The paper. Put `https://doi.org/` in front of the DOI to open it |
| `pmc` | Its number in PubMed Central, if there is a free copy. Put `https://pmc.ncbi.nlm.nih.gov/articles/` in front of it |
| `licence` | Always one that fits CC BY-SA lessons. 318 papers have `CC-BY` without a version. Take the version from the article itself when you write its record |
| `licence_check` | Where the licence was confirmed: in the `publisher deposit` (what the publisher registered with Crossref), the `full text at PMC` (the article's own licence line, in PubMed Central's copy), the `journal policy` (the journal's own page or its entry in the Directory of Open Access Journals), the `arXiv record` or the `article page`. `and PMC` means that the entry in PubMed Central names the same kind of licence |
| `notice` | `correction` if one had been published. Read it together with the paper |
| `audit` | What to watch out for, see [below](#what-the-audit-says). Empty for most papers |
| `kind` | `review`, `explainer for young readers`, `preprint`, `tutorial`, `lecture notes`, `research paper`, `book` or `comment` |
| `main_subject` | The one subject that the audit gave the paper. That it is in other lists too is our own choice |
| `branch`, `topic` | The field and the topic. OpenAlex assigns them automatically, and they are sometimes wrong |
| `tier` | `1` or `2`, see below |
| `cited_by` | How often it had been cited in December 2026. Newer papers have had less time |

## What the audit says

| `audit` | Papers | What to do |
| --- | --- | --- |
| `recent, few citations` | 967 | The paper is from 2024 or later, and fewer than five others had cited it. That alone is no fault, and 441 of them are explainers for young readers. Compare what it says with a textbook or an older review |
| `not peer reviewed` | 155 | These are the preprints. They can explain settled background knowledge, but they can't support a new empirical claim |
| `journal on a watch list` | 0 (removed) | Excluded from these lists on 29 December 2026 and refused by `sources/build.py`. Previously held 23 papers from *International Journal of Environmental Research and Public Health* (10), *Science of the Total Environment* (6), *Heliyon* (4), *Cureus* (2) and *Bioengineered* (1) |
| `licence still to be read on the article's page` | 7 | They are in the *Annual Reviews* of 2026, which announced [a stricter licence](../README.md#new-editions). Don't adapt one before its own page shows CC BY (one also carries `recent, few citations`) |
| `white paper` | 1 | It gives the view of a group of researchers |

## How a paper got in

1. **Search.** The papers come from [OpenAlex](https://openalex.org/), an open index of research. The search on 22 and 26 December 2026 covered journals that publish mostly reviews or teaching articles, the most cited open reviews in every field, and lecture notes on arXiv. The [filters](#repeating-the-search) are at the end of this page.
2. **Licence.** OpenAlex sometimes labels an article CC BY when it is only free to read. So every paper was looked up again, in the publisher's own record or in the full text at PubMed Central, and 829 papers whose licence couldn't be confirmed were left out.
3. **Clean-up.** Taken out: clinical guidelines, policy papers, memoirs, career advice, referee reports, papers that fit none of the subjects, and everything from Hindawi, a publisher that had to retract [more than 8,000 papers in 2023](https://media.nature.com/original/magazine-assets/d41586-023-03974-8/d41586-023-03974-8.pdf).
4. **Audit.** The project owner had the result audited. 2,295 papers of the earlier lists aren't in the audited one, so they are gone from here. It also brought 166 papers that weren't in the lists before, and 151 of those had a record already. On 29 December 2026 the 23 remaining papers marked `journal on a watch list` (27 rows across the subject CSVs) and the two records that cited them were removed; `sources/build.py` now rejects watchlisted journals.
5. **Licence, once more.** On 27 December, 3,463 papers of the audited list were compared with their entries in PubMed Central. Four papers of the list are left out, because [the articles themselves](../README.md#labels-that-are-wrong) have a stricter licence.
6. **Retractions and fraud lists.** `python3 sources/build.py retractions` compares every paper and record DOI against the Retraction Watch list (Crossref), Blacklight's seeded-RNG-data list (`seeded_in_paper.csv`), and PublicPaper's flagged papers list. None matched on 29 December 2026.

**Tier 2 is the second choice.** It holds 1,219 papers, all from MDPI and Frontiers journals (after removing the 23 watchlisted/delisted papers). There are good papers among them, but Finland's Publication Forum moved [271 journals of these two publishers](https://blogs.helsinki.fi/thinkopen/open-science-review-2024-main-topic) to its lowest level from 2025. It pointed to very short review times and to the many special issues run by outside editors. *Frontiers for Young Minds* is in tier 1. Of the five journals excluded as watchlisted, Web of Science has [suspended or removed](https://casrai.org/guides/why-journals-get-delisted-from-web-of-science) three since 2024: *Heliyon*, which has been back since May 2026, *Science of the Total Environment* and *Bioengineered*. On the subject pages, papers of tier 2 are 126 of 1,272.

## Before you use a paper

- **Read all of it**, and look at the licence in the article itself. It can be stricter than what its publisher registered. A single figure can have a different licence too, often because it comes from another paper.
- **Look at `audit` and `notice`.**
- **Check for a retraction, fraud flag or correction** with `python3 sources/build.py retractions` (which checks Retraction Watch, Blacklight and PublicPaper) and on the article's page.
- **Look for newer reviews.** A quarter of the papers are from before 2021.
- **Start its record** with `python3 sources/build.py record <doi>`.

Papers without an open licence are missing here, and most of the classic ones are among them. Take their ideas from a textbook or a listed review. If a lesson can't do without a paper that isn't listed, ask the project owner first.

## Papers outside the lists

[`outside.json`](outside.json) holds the ids of the records that are an exception to the rule. There are two groups:

- **`stricter_licence`** (4): papers from the audited list whose licence turned out to be stricter. Their records say what a lesson may do with them.
- **`still_used`**: papers that a map, a lesson or the story of an animal named before 27 December 2026, and that aren't in the audited list. Their records stay so that these credits still work. **Nothing new may name them.** The subject pages show them at the very end, under "Not for anything new".

When the last map or lesson that names one of these papers has another source, delete its record and its line in `outside.json`.

## Repeating the search

<details>
<summary>The OpenAlex filters, for whoever wants to look for more papers</summary>

A new search finds candidates only. The project owner decides what gets into the lists.

Every search used `is_retracted:false` and only the licences `cc-by`, `cc-by-sa` and `public-domain`, read from `primary_location.license`. The free OpenAlex plan is enough. Put the API key in an environment variable, never in a file.

**Most cited reviews by field.** One search for each OpenAlex subfield, or for each topic where a subject has no subfield of its own (quantum mechanics, quantum computing, bioinformatics, marine biology, astrophysics, space science). The 14 to 120 most cited of each were taken.

```
type:review, publication_year:2019-2026, language:en,
primary_location.source.type:journal, primary_location.source.is_core:true,
citation_normalized_percentile.is_in_top_10_percent:true
```

The six newest subjects were searched on 26 December 2026 with the same filter, topic by topic (`primary_topic.id`, or `primary_topic.subfield.id` for a field that belongs to one subject as a whole) and without MDPI (`primary_location.source.host_organization_lineage:!P4310310987`).

**Whole journals or series:** Annual Reviews (2021 to 2026), SciPost Physics Lecture Notes, EMS Surveys in Mathematical Sciences, Acta Numerica, Probability Surveys, Statistics Surveys, the Living Reviews journals, LiveCoMS, WormBook, Space Science Reviews, Frontiers for Young Minds, the Journal of Open Source Education, Essays in Biochemistry (from 2015).

**Only the reviews, tutorials or primers** in: Biochemical Society Transactions, Physics Reports, Reports on Progress in Physics, Quantum, PRX Quantum, npj Quantum Information, Journal of Cell Science ("at a glance"), Development, Open Biology, Genetics, eLife, PLOS Biology, PLOS Computational Biology, The Plant Cell, Biophysical Reviews, Frontiers in Marine Science, The Astronomy and Astrophysics Review, Journal of Space Weather and Space Climate, Progress in Earth and Planetary Science, npj Microgravity, Astrobiology.

**Lecture notes on arXiv**, in English, from 2012 on:

```
title.search:"lecture notes"|"lectures on"|"introduction to"|"a primer"|"primer on"|"pedagogical"|"tutorial"|"notes on"
```

The licences were then checked with these services, which need no key:

```
https://api.crossref.org/works?filter=doi:<doi>,doi:<doi>&select=DOI,license,updated-by,type
https://api.datacite.org/dois/<doi>            for arXiv, field rightsList
https://doaj.org/api/search/journals/issn:<issn>
https://pmc-oa-opendata.s3.amazonaws.com/<PMC id>.1/<PMC id>.1.xml    the full text of an article at PubMed Central
```

</details>

The data comes from OpenAlex, Crossref, DataCite, PubMed Central and the Directory of Open Access Journals, which all share it freely. Thank you.
