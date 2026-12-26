# Paper lists

One list per subject: 10,902 different papers in all. The lists of the first 21 subjects were compiled on 22 December 2026. On 26 December, 1,053 more papers were added for computer science, AI and machine learning, robotics, Earth science, ecology, and microbiology and immunology. A paper that fits several subjects is in each of their lists. The files are plain CSV, so any spreadsheet program or a few lines of Python can filter them.

**These are lists to search, not reading lists.** The papers were chosen by rules, and nobody has read them. The [subject pages](../README.md#subjects) hold a short selection to begin with.

| What they are | Papers |
| --- | --- |
| Review articles, which sum up what is known about a topic | 8,849 |
| Short explainers from *Frontiers for Young Minds*, written for children and teenagers | 1,569 |
| Tutorials and primers | 193 |
| Preprints that teach a topic, such as lecture notes on arXiv | 155 |
| Lecture notes from *SciPost Physics Lecture Notes*, which are peer reviewed | 136 |

## Columns

| Column | What it holds |
| --- | --- |
| `title`, `first_author`, `year`, `journal`, `doi` | The paper. Put `https://doi.org/` in front of the DOI to open it |
| `licence` | Always one that fits CC BY-SA lessons |
| `licence_check` | Where the licence was confirmed: in the `publisher deposit` (what the publisher registered with Crossref), the `full text at PMC` (the article's own licence line, in PubMed Central's copy), the `journal policy` (the journal's own page or its entry in the Directory of Open Access Journals), the `arXiv record` or the `article page` |
| `notice` | `correction` if one had been published. Read it together with the paper |
| `kind` | `review`, `explainer for young readers`, `tutorial`, `lecture notes` or `preprint` |
| `branch`, `topic` | The field and the topic. OpenAlex assigns them automatically, and they are sometimes wrong |
| `tier` | `1` or `2`, see below |
| `cited_by` | How often it had been cited when the list was compiled, on 22 or 26 December 2026. Newer papers have had less time |

## How a paper got in

1. **Search.** The papers come from [OpenAlex](https://openalex.org/), an open index of research. The search covered journals that publish mostly reviews or teaching articles, the most cited open reviews in every field, and lecture notes on arXiv. For the six newest subjects, papers were sorted by topic and then by title, because a topic says little about what a review teaches.
2. **Licence.** OpenAlex sometimes labels an article CC BY when it is only free to read. So every paper was looked up again, in the publisher's own record or in the full text at PubMed Central, and 829 papers whose licence couldn't be confirmed were left out.
3. **Retractions.** Every paper was compared with the Retraction Watch list, last on 26 December 2026. None was retracted.
4. **Clean-up.** Taken out: clinical guidelines, policy papers, memoirs, career advice, referee reports, papers that fit none of the subjects, and everything from Hindawi, a publisher that had to retract [more than 8,000 papers in 2023](https://media.nature.com/original/magazine-assets/d41586-023-03974-8/d41586-023-03974-8.pdf).

**Tier 2 is the second choice.** It holds 1,310 papers, and nearly all of them come from MDPI and Frontiers journals. There are good papers among them, but Finland's Publication Forum moved [271 journals of these two publishers](https://blogs.helsinki.fi/thinkopen/open-science-review-2024-main-topic) to its lowest level from 2025. It pointed to very short review times and to the many special issues run by outside editors. *Frontiers for Young Minds* is in tier 1. Twenty-two papers come from three journals that Web of Science has [suspended or removed](https://casrai.org/guides/why-journals-get-delisted-from-web-of-science) since 2024: *Heliyon*, which has been back since May 2026, *Science of the Total Environment* and *Bioengineered*. On the subject pages, papers of tier 2 are rare: 32 of 750.

## Before you use a paper

- **Read all of it**, and look at the licence in the article itself. Of 114 papers that were compared with their full text in December 2026, one had a stricter licence there than its publisher had registered. A single figure can have a different licence too, often because it comes from another paper.
- **Check for a retraction or correction** with `python3 sources/build.py retractions` and on the article's page.
- **Look for newer reviews.** Nearly a quarter of the papers are from before 2021.
- **Treat preprints with care.** Nobody has reviewed them, so they can explain settled knowledge but not prove a new claim.
- **Start its record** with `python3 sources/build.py record <doi>`.

Papers without an open licence are missing here, and many classic papers are among them. A lesson can still cite those for a fact.

## Repeating the search

<details>
<summary>The OpenAlex filters, for whoever wants to update the lists</summary>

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
