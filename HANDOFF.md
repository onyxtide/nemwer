# Handoff: start here

This page is for whoever takes over Nemwer, whatever AI model or person that is. It says what exists, where it is, what waits, and what comes next. The state is that of 29 December 2026. Eleven maps and 39 lessons (eight full units plus the first lesson of quantum computing) are on `main`, and the website is live at [nemwer.com](https://nemwer.com).

You need nothing but this repository. Where a page mentions something private, Mario has it in a separate file.

- [Goal in short](#goal-in-short)
- [First hour](#first-hour)
- [Where everything stands](#where-everything-stands)
- [The subjects](#the-subjects)
- [Open pull requests](#open-pull-requests)
- [What waits for Mario](#what-waits-for-mario)
- [What waits for others](#what-waits-for-others)
- [Next steps, in order](#next-steps-in-order)
- [How the work is done](#how-the-work-is-done)
- [Useful tools and open databases](#useful-tools-and-open-databases)
- [Traps](#traps)
- [A prompt to start with](#a-prompt-to-start-with)

## Goal in short

A free, game-like learning platform for everyone, as a website and an Android app. It should feel as playful as brilliant.org and go as deep as a university course, in 27 subjects, from the first basics to highly advanced. Everything is built from textbooks and research with open licences, and every claim shows its source. Code is source-available under the [MIT + No Capture License (MITNC-1.1)](LICENSE); lessons, curriculum maps and written content are [CC BY-SA 4.0](LICENSE-CONTENT) (or CC BY-NC-SA 4.0 when adapting a NonCommercial source). No adverts, no advice, nothing dangerous.

What Mario wants and has decided, with dates, is in [handoff/decisions.md](handoff/decisions.md). Read it before you change direction on anything.

## First hour

1. Read [handoff/decisions.md](handoff/decisions.md), then [AGENTS.md](AGENTS.md) (the rules for every agent, whatever model it runs on), then [CONTRIBUTING.md](CONTRIBUTING.md) (which sources can be used, and what never goes into a lesson). CONTRIBUTING wins over everything else.
2. Set up. You need [uv](https://docs.astral.sh/uv/), Node 20 or newer, and git.

   ```sh
   git clone https://github.com/onyxtide/nemwer.git && cd nemwer
   uv sync
   npm ci --prefix tools/runtime
   uv run nemwer check
   uv run nemwer preview quantum-mechanics/the-cat-in-the-box
   ```

   The last command writes a finished lesson as a page that you can play in a browser.
3. Start the website on your own computer. It needs Node 22.18 or newer:

   ```sh
   uv run nemwer build
   npm ci --prefix web && cd web && npm run dev     # http://localhost:5173
   ```
4. Look at the work that isn't on `main` yet: the maps, drafts and plans of the subjects. Each subject has its own branch. This makes a local branch `all-together` with all of them, and changes nothing on GitHub:

   ```sh
   sh handoff/join-branches.sh
   ```

   Git needs your name and email address for this (`git config user.name` and `user.email`).

   [handoff/joining.md](handoff/joining.md) says what the checks find when everything is together. If you build the website again on that branch, it shows the maps of all subjects that have one in the final format.
5. Open the page of the part you will work on. Each one has its own, named in the tables below.

## Where everything stands

| Part | State | Where to start |
| --- | --- | --- |
| Source catalogue | **On `main`**, for all 27 subjects. [sources/README.md](sources/README.md) always has the newest counts. *Fundamentals of Biochemistry* is now open under `adapt-nc` with `person_check: true` | [handoff/sources.md](handoff/sources.md), [sources/README.md](sources/README.md) |
| Lesson format, checks, build | **On `main`**, and in use. Since PR #43 every wrong answer needs a reply of its own, and the checks look after the variety of the exercises | [handoff/lesson-format.md](handoff/lesson-format.md), [docs/subject-guide.md](docs/subject-guide.md), [docs/format.md](docs/format.md) |
| Logo | **On `main`**, finished | [design/README.md](design/README.md), scripts in [design/logo/source/](design/logo/source/) |
| Design of app and website | **On `main`.** Chosen by Mario and cleaned up in PR #35 (`--nw-white`, donation links, lesson-data screens). All 84 screens open in a browser | [handoff/design.md](handoff/design.md), and `design/screens/pages/index.html` in a browser |
| Website | **Online at https://nemwer.com** since 25 December 2026, and open to search engines. Every merge into `main` publishes it | [handoff/website.md](handoff/website.md), code in [web/](web/) |
| Android app | Grows with the website, from the same code. `npm run app` builds its pages, and GitHub tests them. The shell around them is still missing | [One code base](handoff/website.md#one-code-base-for-the-website-and-the-app) |
| Curriculum maps | **Eleven are on `main`:** biology, cell biology, genetics, ecology, microbiology and immunology, quantum mechanics, quantum computing, computer science, AI and machine learning, robotics, and Earth science. Chemistry and mathematics are in their final format and come next | [The subjects](#the-subjects) |
| Lessons | **39 lessons are ready on `main`:** full opening units in quantum mechanics, ecology, microbiology and immunology, computer science, Earth science, robotics, and AI and machine learning (two units), plus the first lesson of quantum computing | [docs/subject-guide.md](docs/subject-guide.md) |
| 3D animals | The cat is finished, the rabbit exists in stone, and there is a recipe for the rest. They stay figurines of glass. Most units have chosen their animal. Lessons don't have to wait for the figures | [design/3d/](design/3d/), [handoff/animals.md](handoff/animals.md) |

## The subjects

Each subject has its own page `handoff/<subject>.md`, with what is done, what nobody has checked, what was agreed with other subjects, and the next steps in order. **Read that page before you touch the subject.** For the eleven merged maps, pharmacology and agriculture it is here on `main`. For the others it is on their branch, and the pull request leads there.

| Subject | What exists | Units | Concepts | Lessons planned | First thing to do | Pull request |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Mathematics | Map in its final format. 439 of 463 concepts have a source, but some of those sources don't teach the concept | 65 | 463 | 292 | Replace the unsuitable sources, then first independent reader (66 parts) | [9](https://github.com/onyxtide/nemwer/pull/9) |
| Physics | Map as a draft in plain text | 58 | 372 | 245 | Turn it into YAML | [8](https://github.com/onyxtide/nemwer/pull/8) |
| Quantum mechanics | **Map merged, first unit finished:** `first-look`, four lessons and a checkpoint | 33 | 184 | 154 | The unit `packets-of-light`, after the pattern of `first-look` | [14](https://github.com/onyxtide/nemwer/pull/14), merged |
| Quantum computing | **Map merged.** One finished lesson (`two-values-are-enough`) | 25 | 138 | 129 | Lessons 2 to 4 of unit 1, from the plans on its page | [10](https://github.com/onyxtide/nemwer/pull/10), merged |
| Astrophysics | Map as a draft in plain text | 44 | 306 | 156 | About 80 source records, then YAML | [19](https://github.com/onyxtide/nemwer/pull/19) |
| Space science | Plan of the map, 188 source records | 56 |  |  | Write the map from the plan | [20](https://github.com/onyxtide/nemwer/pull/20) |
| Chemistry | Map in its final format. A reader passed 45 of 64 parts | 63 | 327 | 229 | The 19 fixes in [this comment](https://github.com/onyxtide/nemwer/pull/13#issuecomment-8031228679), then a new reader for those parts | [13](https://github.com/onyxtide/nemwer/pull/13) |
| Biochemistry | Map in its final format, 82 source records missing | 38 | 249 | 124 | The 82 records | [18](https://github.com/onyxtide/nemwer/pull/18) |
| Biophysics | Map as a draft in plain text | 31 | 175 | 143 | Check the summaries, then YAML | [12](https://github.com/onyxtide/nemwer/pull/12) |
| Biology | **Map merged.** 19 of its units moved to ecology and to microbiology on 26 December | 26 | 144 | 81 | Lessons of the first unit, `what-is-alive` | [11](https://github.com/onyxtide/nemwer/pull/11), merged |
| Cell biology | **Map merged** | 30 | 204 | 140 | Lessons of unit 1 (`first-look-at-cells`) | [17](https://github.com/onyxtide/nemwer/pull/17), merged |
| Genetics | **Map merged.** Plan and pictures for unit 1; 18 animal stories moved to audited lists in #64 | 25 | 189 | 119 | Sources for the concepts without one, then lessons of unit 1 | [7](https://github.com/onyxtide/nemwer/pull/7), merged |
| Neuroscience | Design of the map: order, levels and needs, without titles and summaries | 44 | 287 | 193 | Titles, summaries and goals, then YAML | [25](https://github.com/onyxtide/nemwer/pull/25) |
| Bioinformatics | Map as a plan in plain text, 119 source records | 32 | 221 | 147 | Confirm 19 sources, then YAML (includes model-based / statistical phylogenetics) | [16](https://github.com/onyxtide/nemwer/pull/16) |
| Marine biology | Units 1 to 10 as a draft, 11 to 29 as a plan, 122 source records | 29 | about 160 |  | Finish units 11 to 29 | [21](https://github.com/onyxtide/nemwer/pull/21) |
| Botany | Map as a draft in plain text | 45 | 278 | 136 | 140 source records, then YAML | [15](https://github.com/onyxtide/nemwer/pull/15) |
| Zoology | Not started. A page with what the next author needs |  |  |  | The map | [23](https://github.com/onyxtide/nemwer/pull/23) |
| Medicine | Not started. A page with what the next author needs |  |  |  | The map, after biology and cell biology | [22](https://github.com/onyxtide/nemwer/pull/22) |
| Pharmacology | Not started. [A page](handoff/pharmacology.md) with what the next author needs |  |  |  | The map, after biochemistry and cell biology | none yet |
| Engineering | Units 1 to 27 as drafts in the final format, 28 to 66 as a plan. 6 of 66 animal stories | 66 |  |  | 60 animal stories, each with a source | [26](https://github.com/onyxtide/nemwer/pull/26) |
| Agriculture | Not started. [A page](handoff/agriculture.md) with what the next author needs |  |  |  | The map, after botany and genetics | none yet |
| Ecology | **Map merged, first unit finished:** `reading-nature`, three lessons and a checkpoint. 11 of its units came from biology | 42 | 242 | 135 | Lessons of the second unit, `who-eats-whom`. [Start here](handoff/ecology.md) | [52](https://github.com/onyxtide/nemwer/pull/52), merged |
| Microbiology and immunology | **Map merged, first unit finished:** `life-too-small-to-see`, three lessons and a checkpoint. 8 of its units came from biology | 39 | 289 | 130 | Lessons of the second unit, `finding-the-invisible`. [Start here](handoff/microbiology-and-immunology.md) | [55](https://github.com/onyxtide/nemwer/pull/55), merged |
| Computer science | **Map merged, first unit finished:** `everything-is-bits`, five lessons and a checkpoint | 53 | 348 | 240 | Lessons of the second unit, `logic-from-switches`. [Start here](handoff/computer-science.md) | [53](https://github.com/onyxtide/nemwer/pull/53), merged |
| AI and machine learning | **Map merged, first two units finished:** `machines-that-seem-clever` and `learning-from-examples` (10 lessons total) | 36 | 209 | 155 | Lessons of the third unit. [Start here](handoff/ai-and-machine-learning.md) | [54](https://github.com/onyxtide/nemwer/pull/54), merged |
| Earth science | **Map merged, first unit finished:** `getting-to-know-the-earth`, three lessons and a checkpoint | 64 | 429 | 264 | Lessons of the second unit. [Start here](handoff/earth-science.md) | [56](https://github.com/onyxtide/nemwer/pull/56), merged |
| Robotics | **Map merged, first unit finished:** `what-makes-a-robot`, four lessons and a checkpoint | 40 | 219 | 172 | Lessons of the second unit. [Start here](handoff/robotics.md) | [51](https://github.com/onyxtide/nemwer/pull/51), merged |

"In its final format" means that `nemwer check` reads it. "A reader" means an [independent reader](docs/subject-guide.md#independent-readers), without whom no map can be merged. Many summaries were written from general knowledge and still have to be compared with a source. Each page says how far that went.

## Open pull requests

Pull requests 6, 24, 27, 5, 28, 29 and 30 merged on 23 December 2026; 31 to 36 on 24 December; 37 to 44, 7, 17, 11, 10 and 14 on 25 December; 45 to 48 on 26 December; 49 to 62 on 27 December; and 63 to 67 on 29 December. **What is still open are the 14 draft pull requests of the other subjects.** The [table above](#the-subjects) names them.

1. **The maps in their final format:** [13](https://github.com/onyxtide/nemwer/pull/13) chemistry after its 19 fixes and a new reader for those parts, [9](https://github.com/onyxtide/nemwer/pull/9) mathematics after better sources and its first reader, and [18](https://github.com/onyxtide/nemwer/pull/18) biochemistry after its 82 missing source records.
2. **The drafts and plans** ([8](https://github.com/onyxtide/nemwer/pull/8), [12](https://github.com/onyxtide/nemwer/pull/12), [15](https://github.com/onyxtide/nemwer/pull/15), [16](https://github.com/onyxtide/nemwer/pull/16), [19](https://github.com/onyxtide/nemwer/pull/19), [20](https://github.com/onyxtide/nemwer/pull/20), [21](https://github.com/onyxtide/nemwer/pull/21), [25](https://github.com/onyxtide/nemwer/pull/25), [26](https://github.com/onyxtide/nemwer/pull/26)) have green checks, but that only means that there is no map to check yet. Turn them into the final format first.
3. **Medicine and zoology** ([22](https://github.com/onyxtide/nemwer/pull/22), [23](https://github.com/onyxtide/nemwer/pull/23)) hold nothing but one page of notes each. They can be merged at any time.

Leave working files in `handoff/<subject>/` out when a map merges, or delete them once nobody needs them. `handoff/genetics/` stays, because it holds the plan and the pictures of unit 1. Look at [handoff/joining.md](handoff/joining.md) before the next map goes in. After a round of merges, run `python3 sources/build.py` on `main`, so that the pages of the catalogue match the data.

## What waits for Mario

1. **Look at the design** when there is time: open `design/screens/pages/index.html` in a browser. It is merged, but everything in it can still change.
2. **Say whether the bull figure stays outside the licences**, like the name and the logo. The agents assumed so.
3. **Decide on a search for similar names and logos.** Nobody has made one. It would send the name to outside services, so it needs a yes.
4. **Find a qualified person** for medicine and pharmacology lessons, and (when ready) choose a human accuracy reviewer for lessons using *Fundamentals of Biochemistry* (`person_check: true`).
5. **Decide how to pay for downloads** of nemwer.com before many people come. [handoff/website.md](handoff/website.md#what-waits-for-mario) has the ways.
6. **Protect `main`** in the [rules of the repository](https://github.com/onyxtide/nemwer/settings/rules): require "Maps, lessons and tools" and "Retracted papers and dead links" before a merge. Leave "Website build and tests" out, because it doesn't start for every pull request, and a required check that never starts blocks the merge. Twice a lesson was merged before its reviews, and `main` failed afterwards.

## What waits for others

- **OpenStax** was asked on 23 December 2026 whether AI may use its books for Nemwer, and replied that the request is under review. The answer may take eight weeks or longer. 42 records depend on it: 9 are closed for now (`ask-first`), and 33 are older copies, open only under the [four rules](sources/README.md#older-openstax-copies). Until there is a yes, start from other books. Good days to ask again: 20 January and 22 February 2027.
- **Fundamentals of Biochemistry (Jakubowski and Flatt) — both authors agreed (23 December 2026).** Both Patricia Flatt and Henry Jakubowski have agreed to non-commercial use under CC BY-NC-SA 4.0 and to AI drafting lessons **as long as a person checks the work for accuracy**. The full book ([`jakubowski-fundamentals-biochemistry`](sources/records/jakubowski-fundamentals-biochemistry.yaml)) is now open under `adapt-nc` with `person_check: true`. Lessons built from *Fundamentals of Biochemistry* will wait for a human sign-off (`nemwer record ... --by person`) before publication, while other open biochemistry books (`flatt-defining-life-molecular-level`, `jakubowski-biochemistry-online`, etc.) can be used without waiting.
  - [`jakubowski-fundamentals-biochemistry-open-pages`](sources/records/jakubowski-fundamentals-biochemistry-open-pages.yaml) is kept under `adapt-nc` with `person_check: true` so existing links never break; prefer `jakubowski-fundamentals-biochemistry` for new work.
  - Two earlier books, one by each author, remain open for NonCommercial lessons as well: [`flatt-defining-life-molecular-level`](sources/records/flatt-defining-life-molecular-level.yaml) and [`jakubowski-biochemistry-online`](sources/records/jakubowski-biochemistry-online.yaml).
- Nobody has asked the authors of *Principles of Heliophysics* yet. They could help space science in the same way.

When an answer comes, change the records that it affects (licence, who agreed to what and when, what AI may do), run `python3 sources/build.py`, and open a pull request. Keep the letters themselves out of the repository.

## Next steps, in order

Mario has confirmed the first step. The others are what the review of 25 December 2026 suggests.

1. **Done:** the website is launched at nemwer.com.
2. **Chemistry (#13):** the 19 fixes, then a new reader for those parts.
3. **Mathematics (#9):** replace the sources that don't teach their concept, then the first independent reader. A source should be a textbook, a course or a review. An empty entry is better than a wrong one, because the check still shows the gap.
4. **Biochemistry (#18):** its 82 missing source records, then a reader.
5. **Plain language:** the summaries of the beginner units in quantum mechanics and quantum computing became exact but hard to read. Each changed unit needs one new reading.
6. **Turn the drafts into the final format:** physics, astrophysics, biophysics, botany, bioinformatics, neuroscience, engineering, space science, marine biology. Most drafts were written so that a short script can do it. Then readers, then merge.
7. **Start what hasn't been started:** the maps of medicine, zoology, pharmacology and agriculture. Medicine and pharmacology lean on biology, cell biology and biochemistry, so they go last.
8. **Lessons, unit by unit**, in the subjects whose map is merged, after the pattern of `first-look`. Quantum computing and genetics have plans for their first units.
9. **3D animals**, in the order in which their units get lessons.
10. **Android app**: the shell around the pages that the website and the app share.

## How the work is done

The full way of working is in [docs/subject-guide.md](docs/subject-guide.md). In short:

1. **Map first.** Each subject has a map: units, the concepts in them, what each concept needs, and the lessons that teach it. An agent writes it, a fresh one that has never seen it reads it, and Mario merges it. After the merge, ids never change, because a learner's progress hangs on them.
2. **Then lessons, unit by unit.** Nothing is written from memory. The author opens the source, notes what it says and where, and then writes.
3. **Three independent readers** check every lesson: one answers the exercises, one opens every source, and one reads it as a learner. The author never fills in a review. The tool prints the sheets (`nemwer sheet`) and records the answers (`nemwer record`).
4. **The checks** (`uv run nemwer check`) compute every formula and answer again, and find broken links between maps, missing sources, licences that don't mix, long sentences and claims without evidence.
5. **Mario merges.** Agents open pull requests and don't merge them unless asked.

Two habits saved much time: hand out all review sheets at once, wait for all, and change everything in one go. And record all forms before you change anything, because a form for an older text is refused.

Which subject teaches what is in [handoff/who-teaches-what.md](handoff/who-teaches-what.md). Which animal belongs to which unit is in [handoff/animals.md](handoff/animals.md).

## Useful tools and open databases

Any AI model or human contributor can work on Nemwer using standard open tools and APIs.

| Need | How to do it |
| --- | --- |
| Check DOIs, metadata and retractions | `uv run nemwer online` looks up every DOI and retraction; `python3 sources/build.py retractions` compares the whole catalogue. Compare title and authors directly at `https://api.crossref.org/works/<doi>` |
| Look up scientific databases | Query open public databases directly: Reactome, UniProt, PDB, PubChem, Ensembl, ChEBI, ClinVar, gnomAD and others. Cite the database, not the tool |
| Read open-access texts | `curl` opens LibreTexts, arXiv, Crossref, PubChem, Gutenberg and archive.org. Europe PMC and NCBI (PubMed Central) give full texts of open papers. If a site refuses access, use another source and don't work around the refusal |
| Make 3D models | The recipe in [design/3d/](design/3d/) makes the glass/stone animals with Python and Blender (or a 3D generator such as Meshy) |
| Paper lists | Papers come only from [our paper lists](sources/papers/README.md), so no OpenAlex key is needed. Any API keys stay in `.env` outside git |
| Independent readers | A reader must start without any memory of writing the text — open a fresh conversation or subagent and give it only the generated sheet |
| Shared notes across subjects | Kept in [handoff/](handoff/) (`who-teaches-what.md`, `animals.md`, etc.) — keep them up to date |

A long guide on building such a platform, which Mario pasted early on, shaped some choices. What it says, what was checked and what was wrong is in [handoff/guide-notes.md](handoff/guide-notes.md).

## Traps

- **Licences don't mix.** Never put a CC BY-SA source and a NonCommercial one into the same lesson.
- **OpenStax's current editions are closed to us for now**, because they ask for permission before AI uses them. See [what waits for others](#what-waits-for-others).
- **Don't trust a licence label from an index.** OpenAlex, LibreTexts and even Crossref were wrong several times. Open the page of the work itself. A record says how its licence was checked.
- **New editions get stricter:** OpenStax, PhET (since 29 March 2026), Annual Reviews (volumes of 2026), Illustrative Mathematics v.360.
- **Generated pages** in `sources/` are rebuilt on `main` after merging, with `python3 sources/build.py`. A branch only adds record files.
- **The check "Maps, lessons and tools" is red until a reader has passed the map or lesson.** That is meant so. Never edit `review.yaml` by hand to make it green. On your computer, `uv run nemwer check` ends without an error even when reviews are missing. Add `--require reviewed` to see what GitHub sees.
- **What was in `main` once can't be taken out again.** The checks refuse a lesson, unit or concept that disappears. Merge a lesson only when its three reviews are in.
- **`nemwer online` fails when too few sources could be looked up.** Then a registry didn't answer. Run it again later. One finding in PR #9 is true: no registry knows the DOI `10.4404/hystrix-28.1-11504`.
- **For 757 papers and books only the publisher's registration was checked, not the work itself** (`checked_how: publisher-deposit`). Read the article's own licence before a lesson adapts it. [What is left to check](handoff/sources.md#the-licence-check-of-papers-and-books).
- **Papers come only from [our paper lists](sources/papers/README.md)**, and the check of the catalogue refuses the record of any other paper. Most open pull requests bring some, so [look here](handoff/sources.md#in-the-open-pull-requests) before you merge one.
- **`map/waiting` warnings** are links to maps that aren't merged yet. They turn into errors when that map is merged without the id.
- **No two units of any subject may have the same animal.** The check only sees what is in the same checkout, so look in [handoff/animals.md](handoff/animals.md) first.
- **The repository is public.** No keys, email addresses (other than the public contact email), private letters, or files with an unknown licence.
- **Medicine, pharmacology, and `person_check: true` sources** need a human sign-off (`--by person`) before the app shows the lesson. An agent can't sign for one.

## A prompt to start with

Paste this into the new model, together with access to the repository:

> You take over Nemwer, a free learning platform built from openly licensed sources: https://github.com/onyxtide/nemwer. Read HANDOFF.md first, then handoff/decisions.md, AGENTS.md and CONTRIBUTING.md. Run `uv sync`, `npm ci --prefix tools/runtime` and `uv run nemwer check`, and then `sh handoff/join-branches.sh` to see the maps and drafts of the subjects that aren't merged yet. Tell me in a few sentences what you found, what chemistry and mathematics still need before I can merge their maps, and what you would do next. Then start with the first step under "Next steps, in order" that doesn't need me. Never write a claim from memory: open the source. Never merge, publish or write to anybody outside the project without asking me. Write to me in the language I last used, in short and simple sentences, and give me clear options when you need a decision.
