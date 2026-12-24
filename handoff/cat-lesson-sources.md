# The cat lesson: source and wording fixes

25 December 2026, for whoever takes over. Branch `onyxtide-fix-cat-lesson-sources`, started from `main` at `d5b82db`. There is no pull request yet.

## Where it stands

One thing is left: **the source review of all 15 evidence entries**. Until it is done, `uv run nemwer check quantum-mechanics/the-cat-in-the-box --require reviewed` fails, and so will CI. It was started twice and never wrote a form; the second time the model quota ran out. The questions and reading reviews of the changed parts are done by independent AI readers: all answers right, all parts ok.

## To finish

1. On Windows, run `git ls-files --eol -- lessons/quantum-mechanics/the-cat-in-the-box` first. `lesson.yaml` and the figures must say `w/lf`: review seals hash the raw bytes of the figures, so CRLF makes good reviews look old. If they say `w/crlf`, commit your work, delete that folder, and run `git -c core.autocrlf=false checkout -- lessons/quantum-mechanics/the-cat-in-the-box`.
2. Print the sheet: `uv run nemwer sheet quantum-mechanics/the-cat-in-the-box sources`. On Windows, set `$env:PYTHONUTF8=1` and redirect with `cmd /c "... > build\sources.md"`.
3. Give it to a fresh agent or a person who did not write the lesson. Don't fill it in yourself if you edit the lesson.
4. Record it: `uv run nemwer record quantum-mechanics/the-cat-in-the-box <form>.yaml --by ai` (or `person`).
5. Record every returned form, then fix what is `partly` or `not-supported`. An edit to a step's text makes its reviews old, so send those parts to new readers.
6. Run the [checks](#checks) and open the pull request.

## What changed

Sources, in [lesson.yaml](../lessons/quantum-mechanics/the-cat-in-the-box/lesson.yaml):

- Quantum Country (CC BY-NC) is gone. `amplitude` now cites Crowell's *Light and Matter*; `qubit` and `after-a-look` cite Watrous.
- Beceiro-Novo (`ai_terms: unclear`) is gone. `no-ageing` and `heat-light` cite Crowell.
- New entry `circuit` (Watrous) for "a qubit in a quantum computer".
- Summaries: the open-problem argument is attributed to its authors and says "50-50 classical mixture"; `one-result` adds that whether this is a real difficulty depends on interpretation; `gas-test` and `tests` are more exact.
- The [Hance record](../sources/records/hance-solve-measurement-problem.yaml) is now `own-site`: the IOP page states CC BY 4.0.

Wording:

- Terms: "where superpositions stop working"; after decoherence, "a test on the object no longer shows the superposition".
- `meet-the-cat`: the potion is our one change, and the question is "How is it before you look?"
- `square-rule`: amplitudes can be negative or complex, and size is distance from zero. The amplitude "has shrunk" after 39 minutes. Removed a wrong `mixes_up` on the answer 60.
- `waiting`: no more "if you look".
- `blurred-cat`: no more "Looking hides"; warm walls still send infrared light in a vacuum.
- `still-open`: the gas no longer seems to hide the molecules, "metal specks" are clumps of sodium atoms, "no size limit has shown up", and the caption matches the picture.
- The card `why-the-cat` stands on its own, the coin's alt text mentions the question mark and the hand, and it is now "no ordinary coin".

Also: `review.yaml` (written by `nemwer record`), and the cat lesson ideas in [lesson-format.md](lesson-format.md), which are done.

## Not changed

- **Interference.** The lesson still doesn't say why H twice gives heads again. The map branch (PR #14) plans "Two ways that cancel out" for that.
- No footnote on "ridiculous" (the German is *burlesk*), no second copy of Schrödinger's paper, no Stanford Encyclopedia reference, and no reason given for "39 minutes".
- Anything in `tools/`: the CRLF seal problem and the tests that fail on Windows.
- Out of scope: the OpenStax answer (follow up around 20 January and 22 February 2027), the unchecked catalogue records, the website and Android.
- No preview pictures, as Playwright isn't installed.

## Suggestions

- Fix the CRLF problem in its own pull request: a `.gitattributes` with `*.svg text eol=lf`, or normalised line endings in `_files` in [reviews.py](../tools/nemwer/reviews.py).
- Weakest points for the source review: does `circuit` support "quantum computer", and does `born-rule` carry "size means distance from zero"?
- Crowell's record says `CC-BY-SA` without a version. archive.org says 4.0, the PDF says 3.0.
- Optional remarks from readers:
  - "What is it like before you look?" may read better.
  - `blurred-cat` could say outright that the traces hide the superposition. Its text is at the 60-word soft limit.
  - "Size limit for superpositions" would be clearer in `still-open`.
  - "39 minutes" comes before the lesson says that amplitudes change.
  - 36% can be found as 100 − 64, without squaring.

## Checks

| Command | Result on 25 December |
|---|---|
| `uv run nemwer check` | passes, with the source review still to do |
| `uv run nemwer online --since origin/main` | passes |
| `python sources/build.py check` | passes; one page is older than the data and is rebuilt after merging |
| `uv run pytest` | on Windows with `PYTHONUTF8=1`, two tests fail: `test_preview_writes_a_page` and `test_seals_stay_the_same`. Both use a made-up lesson, not the cat lesson |
