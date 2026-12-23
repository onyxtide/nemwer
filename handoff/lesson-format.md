# Lesson format, checks and build

State on 23 December 2026. This page is about the shape of maps and lessons, the `nemwer` command that checks them, the sheets for independent readers, the page where a lesson can be played, and the build for the app and the website. All of it is in `docs/`, `tools/` and `.github/`. The way of working is in [docs/subject-guide.md](../docs/subject-guide.md), and nothing here replaces it.

The start page of the whole handoff is `HANDOFF.md` ([pull request 24](https://github.com/onyxtide/nemwer/pull/24)).

## Where it stands

| Where | What | State |
| --- | --- | --- |
| `main` | The format, all checks, the sheets for readers, the player, the build, the guide, and one finished lesson, [the cat in the box](../lessons/quantum-mechanics/the-cat-in-the-box/) | Merged as pull request 3 |
| [Pull request 6](https://github.com/onyxtide/nemwer/pull/6) | Only the website and Android are named. The cat lesson explains the detector, and independent readers passed that. The sheets are clearer about what a reader has to answer | Ready to merge, all checks green |
| [Pull request 27](https://github.com/onyxtide/nemwer/pull/27), branch `handoff/lesson-format` | Everything in 6, this page, and two small additions that other parts asked for, see below | Draft. Merge it after 6 |

The two additions:

- **`stages.webp` of an animal.** An optional picture with small views of the animal from raw stone to polished, so that lists and maps don't have to load the 3D model. [docs/format.md](../docs/format.md) has the size and the order. The build copies it and names it `stages` in the index, see [docs/app-data.md](../docs/app-data.md). The real one of the cat, in pull request 5, passes the check.
- **The colour role `white` for drawings** (`--nw-white`), for things that are really white, such as a polar bear or a white mouse. Lines on it and its outline use `on-gold`, which stays dark in both modes.

## What is known to be wrong

Nobody has started on these two. Both make the GitHub check "Retracted papers and dead links" fail for the wrong reason.

1. **The right paper is called another one** (`source/another-paper`). `_same_title` in `tools/nemwer/online.py` lets one title be longer than the other only at its end. Three sources of mathematics ([pull request 9](https://github.com/onyxtide/nemwer/pull/9)) have more words in front:
   - 10.37236/27, "Graph Labeling" and "A Dynamic Survey of Graph Labeling"
   - 10.1111/j.2164-0947.1963.tb01464.x, "SECTION OF PLANETARY SCIENCES: THE PREDICTABILITY OF HYDRODYNAMIC FLOW"
   - 10.21933/j.edsc.2016.09.164, a Spanish title followed by the English one

   To repair it, accept a title when the shorter one stands as a whole anywhere in the longer one. Tried on these three, that rule accepts all of them and still finds a DOI of another paper. It matters for more than the red mark: a source that is taken for another paper isn't looked up for a retraction.

   The same run has one true finding: no registry knows 10.4404/hystrix-28.1-11504.
2. **"Nothing could be checked, because no registry can be reached from here"**, although everything else was checked. `_online` in `tools/nemwer/cli.py` stops with this as soon as every finding is `source/not-checked`. Some sites refuse every robot with 403 or 405, so one such page is enough when all else is fine. It happens in biology ([11](https://github.com/onyxtide/nemwer/pull/11), one page) and chemistry ([13](https://github.com/onyxtide/nemwer/pull/13), three pages). A refusal is an answer, so the network works. Stop only when nobody answered at all, and let a refused page be the warning that it already is.

Add the cases to `tools/tests/test_online.py` and `tools/tests/test_cli.py` first, see them fail, and then change the code.

**Red for a good reason:** the check "Maps, lessons and tools" fails for every map or lesson that no independent reader has passed, because GitHub runs `nemwer check --require reviewed`. Never edit `review.yaml` by hand to make it green.

**Small things:**

- `--nw-white` is missing among the colours of the design (`design/tokens` in pull request 5). Until it is there, a drawing falls back to the light value, so nothing breaks.
- Ideas for the cat lesson, for when it changes anyway. In the step `still-open` the still picture shows the cat awake, while the caption says that an atom decayed. In the same step, "watched a gas hide them" can be read as if the gas hid the molecules. In `spinning-coin`, "something that no coin can do" is plainer than "something that a coin with a secret side can't do". The card `why-the-cat` is hard to understand weeks later without the lesson.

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

The guide has [the steps](../docs/subject-guide.md#independent-readers). In short: the checks find nothing, and then fresh readers who have never seen the text fill in the sheets. A lesson needs three (questions, sources, reading), a map needs one. Medicine and pharmacology also need a qualified person. Then Mario merges.

What we learned while doing it:

- The author never fills in a sheet. With a single model, open a new conversation for each reader, and give it only the brief from the guide and the sheet.
- Hand out all sheets at once, wait for all of them, **record all forms, and only then change the text**. A form is refused as a whole when one part of the text has changed since the sheet was printed.
- Every change in the `text` of a step makes the source checks of everything cited there old. Changes to captions, to the questions on cards, and to analogies without sources don't.
- Follow `fix`, `partly` and wrong answers. Follow small remarks only where they clearly help, because each change costs another round.
- "Not opened" is a good answer from a reader who couldn't open a source. Don't give hints about ways around a page that refuses robots.
- Several readers can share the sheet of a long map, because a form may cover only some units.
- The names (ids) of concepts, lessons, steps, terms, cards and 3D models never change after a merge, because a learner's progress hangs on them. The check compares them with `main`.

## What other parts count on

- **Design:** `stages.webp` is accepted as they make it. They were asked to add `--nw-white` to the colours.
- **Genetics and zoology:** the role `white` comes to `main` with pull request 27. Until then, draw a white animal as an outline with the word "white" beside it. Afterwards use `var(--nw-white, #FFFFFF)`, and keep the word.
- **Website:** the format of the data stays as it is, and `stages` is a new field that may be missing. Run `nemwer build` again after a merge.
- **Sources:** the pull request of a lesson only adds source records. `matuschak-quantum-country` may be cited, but nothing may be adapted from it.
- **All subjects:** they don't change `tools/` or `docs/`. What is missing there is collected and changed in a pull request of its own.

## Order of merging

1. [Pull request 6](https://github.com/onyxtide/nemwer/pull/6).
2. The start page of the handoff, [24](https://github.com/onyxtide/nemwer/pull/24).
3. [Pull request 27](https://github.com/onyxtide/nemwer/pull/27). It contains 6, so after 6 only the two additions and this page are left. It merges cleanly, also when 6 is squashed.
4. The design, [5](https://github.com/onyxtide/nemwer/pull/5), once Mario has looked at it. It was tried together with 6: all checks pass, and the cat lesson works with the new cat.
5. The rest as `HANDOFF.md` lists it: the source corrections, the website, and then the maps one by one, each after a reader has passed it. `handoff/joining.md` in 24 says what the checks find when everything comes together.

After a round of merges, run `python3 sources/build.py` on `main`, so that the pages of the catalogue match the data.

## Next steps

1. Merge 6, and then 27.
2. Repair the two false alarms above. Then run the checks of pull requests 9, 11 and 13 again.
3. Add `--nw-white` to the colours of the design.
4. Write one whole unit of lessons in one subject before going wide. The format has been proved with one lesson and no checkpoint yet, so expect to find a few gaps, and close them in `tools/` and `docs/` before many authors meet them.
