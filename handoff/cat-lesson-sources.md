# The cat lesson: source and wording fixes

25 December 2026, for whoever takes over.

## Where it stands

**The lesson is finished and reviewed.** The sources were replaced in pull request 37, which was merged before anybody had compared the new ones with the lesson. That made the lesson fall from `ready` to `checked`, and the website had no lesson. The follow-up changed the wording of a few steps and got the missing reviews: three independent AI readers passed all 15 evidence entries, 3 exercises and 5 parts of the text. `uv run nemwer check --require reviewed` now finds nothing.

On Windows, look at the line endings before you print a sheet: `git ls-files --eol -- lessons/quantum-mechanics/the-cat-in-the-box` must say `w/lf`. Review seals hash the raw bytes of the figures, so CRLF makes good reviews look old. If it says `w/crlf`, commit your work, delete that folder, and run `git -c core.autocrlf=false checkout -- lessons/quantum-mechanics/the-cat-in-the-box`.

## What changed in pull request 37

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

## What changed in the follow-up

- `meet-the-cat`: the poison is deadly and the potion only makes the cat nap, so the card about "dead and alive" no longer comes as a surprise.
- `square-rule`: "size means absolute value, the distance from zero". Complex numbers are gone, because the lesson never explained or used them.
- `only-hidden`: H twice from tails gives tails.
- `blurred-cat`: says outright that the traces hide the superposition of the cat. The caption speaks of things at room temperature, which is what Crowell says.
- Word list: "quantum theory" no longer uses "superpositions" before the lesson explains them.
- Evidence: `circuit` also names the lesson of Watrous on quantum computers, `gas-test` also names section 6.6, and `no-ageing` has a clear formula.
- The [Crowell record](../sources/records/crowell-light-matter.yaml) has the right year, both licence versions, and a warning about a wrong half-life in the book.

## Not changed

- **Interference.** The lesson still doesn't say why H twice gives heads again. The map branch (PR #14) plans "Two ways that cancel out" for that.
- No footnote on "ridiculous" (the German is *burlesk*), no second copy of Schrödinger's paper, no Stanford Encyclopedia reference, and no reason given for "39 minutes".
- Anything in `tools/`: the CRLF seal problem and the tests that fail on Windows.
- Out of scope: the OpenStax answer (follow up around 20 January and 22 February 2027), the unchecked catalogue records, the website and Android.

## Suggestions

- Fix the CRLF problem in its own pull request: a `.gitattributes` with `*.svg text eol=lf`, or normalised line endings in `_files` in [reviews.py](../tools/nemwer/reviews.py).
- Optional remarks from readers, for the next time somebody opens the lesson. Each edit needs a new review:
  - The recap says "It is not one of them in secret". "Not just one of them", as on the card `not-just-hidden`, would claim no more than the test shows.
  - The reply to "Heads every time" could finish the thought: so you would find heads only half of the time.
  - `square-rule`: "has shrunk to about 0.8" doesn't say from what. "From 1 at the start" would help.
  - "Infrared" appears in a reply of `blurred-cat` and is never explained.
  - `circuit`: "Circuits are models of computation" opens section 3.1 on page 63, just after the introduction that the place names.
  - 36% can be found as 100 − 64, without squaring.
- One reader doubts that the shortest times in table 1 of Schlosshauer are physical, because air doesn't hit a grain that often. The lesson only says "far less than a billionth of a second" and "longer", which holds either way. Don't quote the numbers of that table in another lesson before somebody has looked into it.

## Checks

| Command | Result on 25 December |
|---|---|
| `uv run nemwer check --require reviewed` | passes |
| `uv run nemwer online --since origin/main` | passes |
| `python sources/build.py check` | passes; two pages are older than the data and are rebuilt after merging |
| Browser tests of the website | pass, with the lesson back in the build |
| `uv run pytest` | on Windows with `PYTHONUTF8=1`, two tests fail: `test_preview_writes_a_page` and `test_seals_stay_the_same`. Both use a made-up lesson, not the cat lesson |
