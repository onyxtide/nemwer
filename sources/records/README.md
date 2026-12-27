# Source records

One file per source. The file name is the record's `id`, and a lesson uses that id to credit the source. The subject pages and the table on the [main page](../README.md) are built from these files, so this is the only place to correct a fact about a source.

## An example

```yaml
id: "konijnenberg-bsc-optics"
title: "BSc Optics"
edition: "2nd ed."
authors: ["Sander Konijnenberg", "Aurèle J.L. Adam", "H. Paul Urbach"]
institution: "TU Delft"
year: 2024
kind: "textbook"
subjects: ["physics", "engineering"]
level: "core"
link: "https://doi.org/10.59490/tb.91"
doi: "10.59490/tb.91"
licence: "CC-BY-4.0"
licence_page: "https://doi.org/10.59490/tb.91"
checked_on: "2026-12-22"
checked_how: "own-site"
ai_terms: "none-seen"
use: "adapt"
notes: "Use this second edition. The first (2021), which LibreTexts hosts, is CC BY-NC-SA 4.0."
```

- Write one field per line, with text in "double quotes", lists in [square brackets] and plain numbers. Leave out a field that has nothing to say.
- Keep the order of the fields as above, and write no comments.
- Never change an `id` that is in `main`, because lessons point to it. It is normally the first author's surname and a short title.
- An edition or volume with a different licence gets a record of its own.
- A paper only gets a record if it is in the [paper lists](../papers/README.md). The few exceptions are in [`papers/outside.json`](../papers/README.md#papers-outside-the-lists). Books, courses and databases don't have to be listed.

`python3 sources/build.py check` tells you what is missing or doesn't fit.

## Fields that are always there

| Field | What it holds |
| --- | --- |
| `id` | Lower-case letters, digits and hyphens, the same as the file name |
| `title` | The title on its own, without the edition |
| `authors` | Names in the order the source gives them. For a database or a society, its name |
| `kind` | `textbook`, `monograph`, `course`, `lecture-notes`, `handbook`, `reference`, `review`, `paper`, `preprint`, `database`, `dataset`, `image`, `video` or `exercises` |
| `subjects` | Subject ids, the main one first. They are the file names in [`subjects/`](../subjects) |
| `level` | `foundations` (needs no background), `core` (first years of university) or `advanced` (later years, graduate level and research) |
| `link` | The page to send a reader to: the DOI link or the arXiv page if there is one |
| `licence` | See below |
| `licence_page` | The page or record where the licence was read |
| `checked_on` | The day it was read, such as `2026-12-22` |
| `checked_how` | `own-site` (the source's own page, or the article's own words in its PDF or in its full text in PubMed Central), `publisher-deposit` (only what the publisher registered with Crossref, or the record it supplied to PubMed Central, so read the article before you adapt it) or `index-only` (only a library catalogue says so, so read the source's own page before you use it) |
| `ai_terms` | See below |
| `use` | See below |

## Fields for some sources

`edition`, `institution`, `journal`, `volume`, `issue`, `pages`, `year`, `doi`, `licence_note` (exceptions and special terms), `notes` (what the source is good for, what to leave out, and any set credit line), `et_al: true` when the list of authors is cut short, and `editors: true` when `authors` holds editors.

## `use`: what a lesson may do

| Value | Meaning |
| --- | --- |
| `adapt` | Adapt the text and pictures in a CC BY-SA 4.0 lesson |
| `adapt-nc` | Adapt them only in a lesson marked CC BY-NC-SA 4.0, and never together with a CC BY-SA source |
| `ask-first` | Nothing until the owner has said yes or the licence is clear |
| `cite-only` | State the facts in our own words and cite the source, but reuse no text or pictures |

## `ai_terms`: what the source says about AI

| Value | Meaning | What to do |
| --- | --- | --- |
| `none-seen` | The licence page and terms say nothing about AI | Go ahead |
| `allowed-noncommercial` | AI use is allowed for non-commercial work | Go ahead in a NonCommercial lesson |
| `not-checked` | Nobody has looked at the source's own page yet, which is normal for papers | Look, and update the record |
| `unclear` | There are terms, but it isn't clear whether they apply | Read `notes`, and prefer another source |
| `ask-first` | The owner wants to be asked | Don't use it yet |
| `forbidden` | The owner forbids it | Don't use it |

When an owner has said yes, change these fields and write in `licence_note` who agreed, to what, and when.

## `licence`: how to write it

Use the [SPDX](https://spdx.org/licenses/) name, such as `CC-BY-4.0`, `CC-BY-SA-4.0`, `CC0-1.0` or `MIT`. Leave out the number, as in `CC-BY-SA`, when the page doesn't give one. If there is no SPDX name, use one of these:

| Value | Meaning |
| --- | --- |
| `LicenseRef-public-domain` | In the public domain, for example because the United States government wrote it |
| `LicenseRef-own-terms` | The site has terms of its own. Sum them up in `licence_note` |
| `LicenseRef-unclear` | Its pages contradict each other. Say how in `licence_note` |
| `LicenseRef-none-shown` | Free to read, but no open licence is shown |
| `LicenseRef-arXiv-default` | arXiv's default licence, which lets people read the paper but not reuse it |
| `LicenseRef-all-rights-reserved` | The page says so |
