# Contributing to Nemwer

These rules apply to everyone who adds to this repository, including AI agents.

Work on a branch and open a pull request against `main`. To report a mistake or suggest a source, [open an issue](https://github.com/onyxtide/nemwer/issues/new) instead.

To write a curriculum map or a lesson, follow [the guide](docs/subject-guide.md). It also explains the checks that every lesson has to pass.

## Which sources can be used

Every source that a lesson adapts has a record in the [catalogue](sources/README.md), which says what the lesson may do with it. If a source has no record yet, [add one](sources/README.md#adding-a-source) in the same pull request.

A source's licence decides whether a lesson can adapt it, and which licence that lesson then carries.

| Licence of the source | Can a lesson adapt it? | Licence of the lesson |
| --- | --- | --- |
| Public domain, CC0, CC BY, MIT | Yes | CC BY-SA 4.0 |
| CC BY-SA, version 2.0 or later | Yes | CC BY-SA 4.0 |
| CC BY-NC, CC BY-NC-SA | Yes, but never in the same lesson as a CC BY-SA source | CC BY-NC-SA 4.0 |
| CC BY-ND, CC BY-NC-ND | No | |
| GNU Free Documentation License | No, because it can't be combined with CC BY-SA | |
| No open licence, including pages that are only free to read | No | |

- **Why the two kinds don't mix:** CC BY-SA requires the result to allow commercial use, and the NonCommercial licences forbid it. Creative Commons explains this in its [FAQ](https://creativecommons.org/faq/).
- **Citing is different from adapting.** A reliable source can be cited to back up a fact, whatever its licence. The table is about copying or adapting its text, figures or exercises.
- **Check the licence on the source's own site, for the exact edition and the exact page.** One site can hold works under different licences, a new edition can change the licence of a book, and the label in a library can be wrong. Figures inside an open book sometimes have a separate licence too. [How to check a licence](sources/libraries.md#how-to-check-a-licence) shows where to look.
- **AI terms come on top of the licence.** Some owners want to be asked first, as OpenStax does, and some forbid AI use, as CK-12 does. The record of a source holds this in `ai_terms`.

## How to credit a source

Each lesson lists every source it adapts, with the title, the authors, a link, the licence and what was changed:

> Adapted from [*Title*](https://example.org) by Author One and Author Two (2025), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Shortened and rewritten as interactive questions.

Use a DOI for the link when there is one. Some owners ask for a set credit line, for their logo to stay visible, or for certain words to be avoided. The notes in the source's record say so.

## What a lesson may contain

- **Settled knowledge.** Teach what textbooks, reviews and repeated results agree on. A preprint or a single new study can be mentioned as an open question, but not taught as fact.
- **A source for every claim.** If no source backs it up, it doesn't go in. Papers come only from our [paper lists](sources/papers/README.md). Before a lesson is published, `python3 sources/build.py retractions` shows whether a paper has been retracted.
- **Explanations, not instructions.** Explain how a drug, an operation or an experiment works. Leave out doses, treatment plans and step-by-step procedures, and never give medical, legal or financial advice.
- **An expert check for medicine.** Medicine and pharmacology lessons are reviewed by someone qualified in the field before they are published.
- **A human check when a source asks for it.** Lessons that cite or adapt a source marked `person_check: true` in its catalogue record (such as *Fundamentals of Biochemistry*) require a human accuracy review (`nemwer record ... --by person`) before publication.

## What stays out of this repository

The repository is public, and its history keeps everything that was ever committed.

- **Keys, tokens and passwords.** Scripts read them from environment variables, such as `OPENALEX_API_KEY`. Keep yours in a `.env` file, which git ignores here. If a key is ever committed, replace it straight away, because deleting the file does not remove it from the history.
- **Personal data** about anyone.
- **Images, fonts and other files with an unknown licence**, including reference images.
