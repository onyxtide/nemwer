# Lesson format, checks and build

State on 25 December 2026. This page is about the shape of maps and lessons, the `nemwer` command that checks them, the sheets for independent readers, the page where a lesson can be played, and the build for the app and the website. All of it is in `docs/`, `tools/` and `.github/`. The way of working is in [docs/subject-guide.md](../docs/subject-guide.md), and nothing here replaces it.

The start page of the whole handoff is [HANDOFF.md](../HANDOFF.md).

## Where it stands

There are the format, all checks, the sheets for readers, the player, the build, the guide, and six finished lessons that independent readers have passed. Five of them make up the unit [`first-look`](../lessons/quantum-mechanics/), which Mario has chosen as the pattern for all others.

**All of it is on `main`**, merged with pull requests 3, 6, 27 and 31. PR #27 brought two small additions that other parts had asked for:

- **`stages.webp` of an animal.** An optional picture with small views of the animal from raw stone to polished, so that lists and maps don't have to load the 3D model. [docs/format.md](../docs/format.md) has the size and the order. The build copies it and names it `stages` in the index, see [docs/app-data.md](../docs/app-data.md). The one of the cat is in the library.
- **The colour role `white` for drawings** (`--nw-white`), for things that are really white, such as a polar bear or a white mouse. Lines on it and its outline use `on-gold`, which stays dark in both modes.

PR #31 fixed the two `nemwer online` false alarms described below. This follow-up PR hardens `nemwer online`, enforces `person_check: true` sources (`--by person`), and adds the `map/no-source` warning.

**Pull request 43 (25 December) changed the format**, after Mario had played the first unit:

- **Every wrong answer has a reply of its own.** Each kind of exercise has fields for it, listed in [docs/exercises.md](../docs/exercises.md), and `nemwer check` refuses a lesson where one is missing. Every reply in a `fill` names its `gap`, because readers found replies that turned up in gaps where they made no sense. A learner sees at most two replies at a time. Which ones, `tools/player/replies.js` decides for the website, the app and the test page.
- **Variety.** At most a quarter of the exercises of a lesson may be multiple choice, and the same kind doesn't come twice in a row. The checks warn about it, and also when nothing in a lesson can be moved or tried.
- **What cancels is exactly zero.** Both formula languages treat a sum as zero when it is only the rounding error of its parts.
- **Glass figurines.** No living animal takes the place of the finished one, so `alive.webp` and `alive-turn.webp` are gone from the format.
- **Names of curves** stand above a graph and no longer on it.

## What is known to be wrong

Both `nemwer online` false alarms were repaired in PR #31 (`f6f253b`) and hardened here:

1. **Short-title matching (`source/another-paper`).** PR #31 accepted a shorter title anywhere inside a longer one. Follow-up hardening requires BOTH matching first author and matching year (within 1 year when both exist) whenever a substring match has `<= 3` words, preventing false matches such as `"Genetics"` vs `"Population genetics of Drosophila"`.
   - True finding in PR #9: no registry knows `10.4404/hystrix-28.1-11504`.
2. **All-DOI failure vs plain-link refusal.** PR #31 allowed plain website refusals (403/405) to stay warnings, and follow-up hardening counts real DOI registry responses (`200` or `404` from Crossref/DataCite) separately: if `dois_total > 0` and `dois_checked == 0`, `nemwer online` exits `2`, and any partial unchecked DOI count is printed. `fetch()` also retries `429` responses while honoring numeric `Retry-After` headers (clamped to 60 s).
3. **Too few answers (PR #43).** When fewer than nine of ten DOIs could be checked, `nemwer online` now exits `2`. Before, it ended green when only a few had been looked up. A line that breaks is tried again, and no longer silences a registry for the rest of the run.

**Red for a good reason:** the check "Maps, lessons and tools" fails for every map or lesson that no independent reader has passed, because GitHub runs `nemwer check --require reviewed`. Never edit `review.yaml` by hand to make it green.

**Small things:**

- `--nw-white` is now in `design/tokens/nemwer.css` (PR #35).
- The ideas noted here for the cat lesson (the picture and "hide them" in `still-open`, the coin sentence and the card `why-the-cat`) are done; see [cat-lesson-sources.md](cat-lesson-sources.md).

## Run the checks and the build

You need [uv](https://docs.astral.sh/uv/), Node 20 or newer, and git. No keys are needed, and after the first line only `online` uses the network.

```sh
uv sync && npm ci --prefix tools/runtime             # once
uv run nemwer check                                  # every map, lesson, source record and 3D model
uv run nemwer check <subject>/<lesson>               # one lesson
uv run nemwer check <subject> --require reviewed     # also fail when a reader is missing, as GitHub does
uv run nemwer status                                 # how far the lessons are
uv run nemwer online --since origin/main             # DOIs, retractions and links of what has changed
uv run nemwer preview <subject>/<lesson>             # writes a page where the lesson can be played
uv run nemwer build --out build/data                 # the data for the app and the website
uv run nemwer build --drafts --out build/data        # also lessons that still wait for a reader
uv run pytest                                        # the tools
python3 sources/build.py check                       # the source catalogue
```

`preview --pictures` also plays the lesson in a browser and takes a picture of every step. It needs Playwright with Chromium.

GitHub runs the tests, `check`, `online` and the check of the catalogue for each pull request, on `main` and every Monday ([check.yml](../.github/workflows/check.yml)). In a pull request `online` looks up only what has changed. The Monday run looks up every source in use, because a paper can be retracted long after a lesson was written.

To change the tools, write the test first. These parts belong together, and tests compare them, so change them together:

| What | Where |
| --- | --- |
| The shape of the files | `tools/nemwer/schema.py`, explained in `docs/format.md` and `docs/exercises.md` |
| The formula language | `tools/nemwer/expr.py` and `tools/runtime/expr.js` |
| Marking answers | `tools/nemwer/marking.py` and `tools/runtime/mark.js`. The app and the website use the second one |
| Colour roles | `tools/nemwer/checks/figures.py`, `tools/player/player.css`, `docs/format.md` |
| What the app gets | `tools/nemwer/build.py` and `docs/app-data.md` |

## How a map or a lesson gets approved

The guide has [the steps](../docs/subject-guide.md#independent-readers). In short: the checks find nothing, and then fresh readers who have never seen the text fill in the sheets. A lesson needs three (questions, sources, reading), a map needs one. Medicine, pharmacology, and lessons citing or adapting a `person_check: true` source also need a person (`--by person`) before `nemwer build` includes them. Then Mario merges.

What we learned while doing it:

- The author never fills in a sheet. With a single model, open a new conversation for each reader, and give it only the brief from the guide and the sheet.
- Hand out all sheets at once, wait for all of them, **record all forms, and only then change the text**. A form is refused as a whole when one part of the text has changed since the sheet was printed.
- Every change in the `text` of a step makes the source checks of everything cited there old. Changes to captions, to the questions on cards, and to analogies without sources don't.
- Follow `fix`, `partly` and wrong answers. Follow small remarks only where they clearly help, because each change costs another round.
- "Not opened" is a good answer from a reader who couldn't open a source. Don't give hints about ways around a page that refuses robots.
- Several readers can share the sheet of a long map, because a form may cover only some units.
- The names (ids) of concepts, lessons, steps, terms, cards and 3D models never change after a merge, because a learner's progress hangs on them. The check compares them with `main`.

## What other parts count on

- **Design:** `stages.webp` is accepted as they make it. `--nw-white` is now in `design/tokens/nemwer.css`.
- **Genetics and zoology:** the role `white` is on `main` now. Draw a white animal with `var(--nw-white, #FFFFFF)`, and keep the word "white" beside it.
- **Website:** the format of the data stays as it is, and `stages` is a new field that may be missing. Run `nemwer build` again after a merge.
- **Sources:** the pull request of a lesson only adds source records. `matuschak-quantum-country` may be cited, but nothing may be adapted from it. Sources with `person_check: true` require human accuracy review (`--by person`).
- **All subjects:** they don't change `tools/` or `docs/`. What is missing there is collected and changed in a pull request of its own.

## Order of merging

The format, the sources, the design and the website are merged. The maps are left, one by one, each after a reader has passed it, as [HANDOFF.md](../HANDOFF.md#open-pull-requests) lists them. [joining.md](joining.md) says what the checks find when everything comes together.

After a round of merges, run `python3 sources/build.py` on `main`, so that the pages of the catalogue match the data.

## Next steps

1. Write one whole unit of lessons in one subject before going wide. The format has been proved with one lesson and no checkpoint yet, so expect to find a few gaps, and close them in `tools/` and `docs/` before many authors meet them.
2. Add missing `sources` on concepts flagged by `map/no-source` (especially mathematics #9 and chemistry #13 before their first independent review).
