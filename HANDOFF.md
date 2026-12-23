# Handoff: start here

This page is for whoever takes over Nemwer, whatever AI model or person that is. It says what exists, where it is, what waits, and what comes next. The state is that of 23 December 2026, when Mario, who owns the project, stopped the work here so that another model can go on. The same evening Mario merged everything except the subjects, so the lesson format, the source catalogue, the design and the website are all on `main`.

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
- [Tools you may not have](#tools-you-may-not-have)
- [Traps](#traps)
- [A prompt to start with](#a-prompt-to-start-with)

## Goal in short

A free, game-like learning platform for everyone, as a website and an Android app. It should feel as playful as brilliant.org and go as deep as a university course, in 21 subjects, from the first basics to highly advanced. Everything is built from textbooks and research with open licences, and every claim shows its source. No adverts, no advice, nothing dangerous.

What Mario wants and has decided, with dates, is in [handoff/decisions.md](handoff/decisions.md). Read it before you change direction on anything.

## First hour

1. Read [handoff/decisions.md](handoff/decisions.md), then [CLAUDE.md](CLAUDE.md) (the rules for every agent, whatever its name), then [CONTRIBUTING.md](CONTRIBUTING.md) (which sources can be used, and what never goes into a lesson). CONTRIBUTING wins over everything else.
2. Set up. You need [uv](https://docs.astral.sh/uv/), Node 20 or newer, and git.

   ```sh
   git clone https://github.com/onyxtide/nemwer.git && cd nemwer
   uv sync
   npm ci --prefix tools/runtime
   uv run nemwer check
   uv run nemwer preview quantum-mechanics/the-cat-in-the-box
   ```

   The last command writes the one finished lesson as a page that you can play in a browser.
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
| Source catalogue | **On `main`.** 740 checked sources and 9,849 open papers for 21 subjects | [handoff/sources.md](handoff/sources.md), [sources/README.md](sources/README.md) |
| Lesson format, checks, build | **On `main`**, and in use. Two false alarms are still to repair | [handoff/lesson-format.md](handoff/lesson-format.md), [docs/subject-guide.md](docs/subject-guide.md), [docs/format.md](docs/format.md) |
| Logo | **On `main`**, finished | [design/README.md](design/README.md), scripts in [design/logo/source/](design/logo/source/) |
| Design of app and website | **On `main`.** Chosen by Mario in the main lines. All 84 screens open in a browser | [handoff/design.md](handoff/design.md), and `design/screens/pages/index.html` in a browser |
| Website | **On `main`, but not online.** Works on your own computer: today, subjects with search, the map, the lesson player with its sources, and the reviews. The home page, the profile, the settings and the small pages are only headings. nemwer.web.app shows a page that says it is being built | [handoff/website.md](handoff/website.md), code in [web/](web/) |
| Android app | Not started. The plan is to wrap the website's code with Capacitor | [handoff/website.md](handoff/website.md#next-steps-in-order) |
| Curriculum maps | Drafts for most subjects. **None has passed an independent reader, and none is merged** | [The subjects](#the-subjects) |
| Lessons | One is finished: [the cat in the box](lessons/quantum-mechanics/the-cat-in-the-box/). One more is a first draft | [docs/subject-guide.md](docs/subject-guide.md) |
| 3D animals | The cat is finished, the rabbit exists in stone, and there is a recipe for the rest. Most units have chosen their animal. Lessons don't have to wait for the figures | [design/3d/](design/3d/), [handoff/animals.md](handoff/animals.md) |

## The subjects

Each subject has its own page `handoff/<subject>.md` on its branch, with what is done, what nobody has checked, what was agreed with other subjects, and the next steps in order. **Read that page before you touch the subject.** The pull request leads to the branch. Only the pages of pharmacology and agriculture are already here on `main`.

| Subject | What exists | Units | Concepts | Lessons planned | First thing to do | Pull request |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Mathematics | Map in its final format, two animals missing | 65 | 463 | 292 | Two animals, then a reader | [9](https://github.com/onyxtide/nemwer/pull/9) |
| Physics | Map as a draft in plain text | 58 | 372 | 245 | Turn it into YAML | [8](https://github.com/onyxtide/nemwer/pull/8) |
| Quantum mechanics | Map in its final format. Has the one finished lesson | 33 | 181 | 153 | A reader | [14](https://github.com/onyxtide/nemwer/pull/14) |
| Quantum computing | Map read by one independent reader, 9 repairs open. First lesson as a draft | 25 | 130 | 125 | The 9 repairs | [10](https://github.com/onyxtide/nemwer/pull/10) |
| Astrophysics | Map as a draft in plain text | 44 | 306 | 156 | About 80 source records, then YAML | [19](https://github.com/onyxtide/nemwer/pull/19) |
| Space science | Plan of the map, 188 source records | 56 |  |  | Write the map from the plan | [20](https://github.com/onyxtide/nemwer/pull/20) |
| Chemistry | Map in its final format | 63 | 327 | 229 | Compare the summaries with sources, then a reader | [13](https://github.com/onyxtide/nemwer/pull/13) |
| Biochemistry | Map in its final format, 82 source records missing | 38 | 249 | 124 | The 82 records | [18](https://github.com/onyxtide/nemwer/pull/18) |
| Biophysics | Map as a draft in plain text | 31 | 175 | 143 | Check the summaries, then YAML | [12](https://github.com/onyxtide/nemwer/pull/12) |
| Biology | Map in its final format | 45 | 249 | 138 | A reader | [11](https://github.com/onyxtide/nemwer/pull/11) |
| Cell biology | Map in its final format | 30 | 197 | 137 | A reader | [17](https://github.com/onyxtide/nemwer/pull/17) |
| Genetics | Map read by one independent reader and repaired. Plan and pictures for unit 1 | 25 | 188 | 119 | A second reader for 18 units | [7](https://github.com/onyxtide/nemwer/pull/7) |
| Neuroscience | Design of the map: order, levels and needs, without titles and summaries | 44 | 287 | 193 | Titles, summaries and goals, then YAML | [25](https://github.com/onyxtide/nemwer/pull/25) |
| Bioinformatics | Map as a plan in plain text, 119 source records | 32 | 221 | 147 | Confirm 19 sources, then YAML | [16](https://github.com/onyxtide/nemwer/pull/16) |
| Marine biology | Units 1 to 10 as a draft, 11 to 29 as a plan, 122 source records | 29 | about 160 |  | Finish units 11 to 29 | [21](https://github.com/onyxtide/nemwer/pull/21) |
| Botany | Map as a draft in plain text | 45 | 278 | 136 | 140 source records, then YAML | [15](https://github.com/onyxtide/nemwer/pull/15) |
| Zoology | Not started. A page with what the next author needs |  |  |  | The map | [23](https://github.com/onyxtide/nemwer/pull/23) |
| Medicine | Not started. A page with what the next author needs |  |  |  | The map, after biology and cell biology | [22](https://github.com/onyxtide/nemwer/pull/22) |
| Pharmacology | Not started. [A page](handoff/pharmacology.md) with what the next author needs |  |  |  | The map, after biochemistry and cell biology | none yet |
| Engineering | Units 1 to 27 as drafts in the final format, 28 to 66 as a plan. 6 of 66 animal stories | 66 |  |  | 60 animal stories, each with a source | [26](https://github.com/onyxtide/nemwer/pull/26) |
| Agriculture | Not started. [A page](handoff/agriculture.md) with what the next author needs |  |  |  | The map, after botany and genetics | none yet |

"In its final format" means that `nemwer check` reads it. "A reader" means an [independent reader](docs/subject-guide.md#independent-readers), without whom no map can be merged. Many summaries were written from general knowledge and still have to be compared with a source. Each page says how far that went.

## Open pull requests

Mario merged 6, 24, 27, 5, 28 and 29 on 23 December 2026. All checks on `main` are green. **What is still open are the 19 pull requests of the subjects.** They are all marked as drafts, and none is in conflict with `main`. The [table above](#the-subjects) names them.

1. **The maps in their final format** can be merged one by one, each only after an independent reader has passed it: [9](https://github.com/onyxtide/nemwer/pull/9) mathematics, [13](https://github.com/onyxtide/nemwer/pull/13) chemistry, [11](https://github.com/onyxtide/nemwer/pull/11) biology, [7](https://github.com/onyxtide/nemwer/pull/7) genetics and [17](https://github.com/onyxtide/nemwer/pull/17) cell biology first, because the others lean on them. Then [14](https://github.com/onyxtide/nemwer/pull/14) quantum mechanics, [10](https://github.com/onyxtide/nemwer/pull/10) quantum computing and [18](https://github.com/onyxtide/nemwer/pull/18) biochemistry. Until then their checks stay red, which is right.
2. **The drafts and plans** ([8](https://github.com/onyxtide/nemwer/pull/8), [12](https://github.com/onyxtide/nemwer/pull/12), [15](https://github.com/onyxtide/nemwer/pull/15), [16](https://github.com/onyxtide/nemwer/pull/16), [19](https://github.com/onyxtide/nemwer/pull/19), [20](https://github.com/onyxtide/nemwer/pull/20), [21](https://github.com/onyxtide/nemwer/pull/21), [25](https://github.com/onyxtide/nemwer/pull/25), [26](https://github.com/onyxtide/nemwer/pull/26)) have green checks, but that only means that there is no map to check yet. Turn them into the final format first.
3. **Medicine and zoology** ([22](https://github.com/onyxtide/nemwer/pull/22), [23](https://github.com/onyxtide/nemwer/pull/23)) hold nothing but one page of notes each. They can be merged at any time.

Leave the working files in `handoff/<subject>/` out of a merge, or delete them afterwards. Before the second of two maps goes in, look at [handoff/joining.md](handoff/joining.md). After a round of merges, run `python3 sources/build.py` on `main`, so that the pages of the catalogue match the data. For the merges so far that is done.

## What waits for Mario

1. **Look at the design** when there is time: open `design/screens/pages/index.html` in a browser. It is merged, but everything in it can still change.
2. **Connect nemwer.com.** In the Firebase console, open the project `nemwer`, then Hosting, then "Add custom domain". Copy the DNS records that it shows to Cloudflare, with the cloud symbol set to grey ("DNS only"), and press Verify. Do the same for `www.nemwer.com` as a redirect. Only Mario can do this, because it needs both accounts.
3. **Send the links for Ko-fi and PayPal**, and read the text of the Support page. The page stays off until then. Say as well which email address visitors can write to, for the privacy page.
4. **Say whether the bull figure stays outside the open licence**, like the name and the logo. The agents assumed so.
5. **Decide on a search for similar names and logos.** Nobody has made one. It would send the name to outside services, so it needs a yes.
6. **Find a qualified person** for the lessons of medicine and pharmacology, or change that rule.
7. **See the website before it goes online**, and say yes to it.

## What waits for others

- **OpenStax** was asked on 23 December 2026 whether AI may use its books for Nemwer. The answer may take eight weeks or longer. 41 records depend on it. Until there is a yes, leave the current OpenStax editions alone, use older copies only under the [four rules](sources/README.md#older-openstax-copies), and start from other books. Good days to ask again: 20 January and 22 February 2027.
- **Fundamentals of Biochemistry (Jakubowski and Flatt).** One of the two authors has agreed to noncommercial use under CC BY-NC-SA 4.0, and to AI drafting content and exercises **as long as somebody checks the work for accuracy**. The two wrote the book together, so it can't be split into chapters by author. **The other author hasn't answered yet**, so the book stays closed apart from nine pages. If a yes comes, each lesson built from it must be CC BY-NC-SA, and a person has to check it, not only an AI reader.
  - **The nine pages:** 1.1, 1.2, 1.3, 1.4, 2.1, 2.2, 17.2, 17.3 and 31.1. They are labelled CC BY 4.0 on the page itself. Use them in NonCommercial lessons only, because the author who answered agreed to that and to nothing wider.
  - **The record of these nine is [`jakubowski-fundamentals-biochemistry-open-pages`](sources/records/jakubowski-fundamentals-biochemistry-open-pages.yaml).** Some older notes speak of 14 pages. The other five (8.1, 8.3, 13.3, 23.1 and 23.3) are labelled CC BY-SA 4.0, which can't go into a NonCommercial lesson, so leave them alone until the second author has answered.
  - Two earlier books, one by each author, are already open for NonCommercial lessons: [`flatt-defining-life-molecular-level`](sources/records/flatt-defining-life-molecular-level.yaml) and [`jakubowski-biochemistry-online`](sources/records/jakubowski-biochemistry-online.yaml).
- Nobody has asked the authors of *Principles of Heliophysics* yet. They could help space science in the same way.

When an answer comes, change the records that it affects (licence, who agreed to what and when, what AI may do), run `python3 sources/build.py`, and open a pull request. Keep the letters themselves out of the repository.

## Next steps, in order

1. **Website: finish the first version.** The profile (Mario asked for it in particular), the home page and the small pages. They are designed, and the logic behind the profile is written and tested. Then tests on phone and computer sizes with accessibility checks, `web/firebase.json`, and a hidden first version for Mario. One finished lesson is enough for that. [handoff/website.md](handoff/website.md#next-steps-in-order) has all the steps.
2. **Two false alarms in the checks.** `nemwer online` calls some right papers wrong and gives up when one page refuses robots. [handoff/lesson-format.md](handoff/lesson-format.md#what-is-known-to-be-wrong) says how to repair both. It is a small job, and it takes false red marks away from three maps.
3. **Maps of the subjects that others lean on:** mathematics, chemistry, biology, genetics, cell biology. Repair what their pages name, give them to independent readers, and have them merged. Quantum mechanics, quantum computing and biochemistry are in the final format too and can follow at once.
4. **Turn the drafts into the final format:** physics, astrophysics, biophysics, botany, bioinformatics, neuroscience, engineering, space science, marine biology. Most drafts were written so that a short script can do it. Then readers, then merge.
5. **Start what hasn't been started:** medicine, zoology, pharmacology and agriculture. Medicine and pharmacology lean on biology, cell biology and biochemistry, so they go last.
6. **Lessons, unit by unit.** Quantum mechanics has the example to follow, and quantum computing and genetics have plans for their first units. Finish one whole unit in one subject before you go wide, so that Mario can play it and say what to change.
7. **3D animals**, in the order in which their units get lessons.
8. **Android app** around the website's code, once the website works well on a phone.

## How the work is done

The full way of working is in [docs/subject-guide.md](docs/subject-guide.md). In short:

1. **Map first.** Each subject has a map: units, the concepts in them, what each concept needs, and the lessons that teach it. An agent writes it, a fresh one that has never seen it reads it, and Mario merges it. After the merge, ids never change, because a learner's progress hangs on them.
2. **Then lessons, unit by unit.** Nothing is written from memory. The author opens the source, notes what it says and where, and then writes.
3. **Three independent readers** check every lesson: one answers the exercises, one opens every source, and one reads it as a learner. The author never fills in a review. The tool prints the sheets (`nemwer sheet`) and records the answers (`nemwer record`).
4. **The checks** (`uv run nemwer check`) compute every formula and answer again, and find broken links between maps, missing sources, licences that don't mix, long sentences and claims without evidence.
5. **Mario merges.** Agents open pull requests and don't merge them.

Two habits saved much time: hand out all review sheets at once, wait for all, and change everything in one go. And record all forms before you change anything, because a form for an older text is refused.

Which subject teaches what is in [handoff/who-teaches-what.md](handoff/who-teaches-what.md). Which animal belongs to which unit is in [handoff/animals.md](handoff/animals.md).

## Tools you may not have

The work was done with Claude Code and some connectors. None of them is necessary.

| Used until now | What it was for | Without it |
| --- | --- | --- |
| The skill `claude-science:citation-check`, named in the guide | Does each reference exist, is it the right work, has it been retracted? | `uv run nemwer online` looks up every DOI and retraction, `python3 sources/build.py retractions` compares the whole catalogue. Compare title and authors yourself at `https://api.crossref.org/works/<doi>` |
| Other science skills (pathways, genetics, chemistry, protein structure, single cells) | Mario wanted them used where they fit, to look facts up in databases | The same databases are open to all: Reactome, UniProt, PDB, PubChem, Ensembl, ChEBI and others. Cite the database, not the tool |
| Tavily, PubMed and bioRxiv connectors | Reading pages that refuse a plain download | `curl` opens LibreTexts, arXiv, Springer, Crossref, PubChem, Gutenberg and archive.org. Europe PMC and NCBI give full texts of open papers. If a site refuses, use another source and don't work around the refusal |
| Meshy | 3D models from a picture. Mario offered it | The recipe in [design/3d/](design/3d/) makes the stone animals with free tools |
| An OpenAlex key | Finding papers for the catalogue | It was only needed to build the catalogue, which is done. Mario has the key. It is written nowhere in this repository, and should stay that way |
| Many agents at once | One agent for each subject, and fresh ones as readers | One model can do it all in turn. A reader has to start without any memory of writing the text, so open a new conversation and give it only the sheet |
| Shared notes between agents | Who teaches what, which animals are taken | They are in [handoff/](handoff/) now. Keep these pages up to date instead |

A long guide on building such a platform, which Mario pasted early on, shaped some choices. What it says, what was checked and what was wrong is in [handoff/guide-notes.md](handoff/guide-notes.md).

## Traps

- **Licences don't mix.** Never put a CC BY-SA source and a NonCommercial one into the same lesson.
- **OpenStax's current editions are closed to us for now**, because they ask for permission before AI uses them. See [what waits for others](#what-waits-for-others).
- **Don't trust a licence label from an index.** OpenAlex, LibreTexts and even Crossref were wrong several times. Open the page of the work itself. A record says how its licence was checked.
- **New editions get stricter:** OpenStax, PhET (since 29 March 2026), Annual Reviews (volumes of 2026), Illustrative Mathematics v.360.
- **Generated pages** in `sources/` are rebuilt on `main` after merging, with `python3 sources/build.py`. A branch only adds record files.
- **The check "Maps, lessons and tools" is red until a reader has passed the map or lesson.** That is meant so. Never edit `review.yaml` by hand to make it green.
- **The check "Retracted papers and dead links" is red in 9, 11 and 13 because of two false alarms** in `nemwer online`, not because of those maps. [handoff/lesson-format.md](handoff/lesson-format.md#what-is-known-to-be-wrong) describes both and the repair. One finding in 9 is true: no registry knows the DOI 10.4404/hystrix-28.1-11504.
- **For 283 papers and books only the publisher's registration was checked, not the work itself** (`checked_how: publisher-deposit`). Of 105 that were compared, one had a stricter licence. Read the article's own licence before a lesson adapts it.
- **`map/waiting` warnings** are links to maps that aren't merged yet. They turn into errors when that map is merged without the id.
- **No two units of any subject may have the same animal.** The check only sees what is in the same checkout, so look in [handoff/animals.md](handoff/animals.md) first.
- **The repository is public.** No keys, email addresses, private letters, or files with an unknown licence.
- **Medicine and pharmacology** lessons need a qualified person before the app shows them. An agent can't sign for one.

## A prompt to start with

Paste this into the new model, together with access to the repository:

> You take over Nemwer, a free learning platform built from openly licensed sources: https://github.com/onyxtide/nemwer. Read HANDOFF.md first, then handoff/decisions.md, CLAUDE.md and CONTRIBUTING.md. Run `uv sync`, `npm ci --prefix tools/runtime` and `uv run nemwer check`, and then `sh handoff/join-branches.sh` to see the maps and drafts of the subjects, which aren't merged yet. Tell me in a few sentences what you found, what the first maps still need before I can merge them, and what you would do next. Then start with the first step under "Next steps, in order" that doesn't need me. Never write a claim from memory: open the source. Never merge, publish or write to anybody outside the project without asking me. Write to me in the language I last used, in short and simple sentences, and give me clear options when you need a decision.
