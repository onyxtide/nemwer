# The lesson screens, taken from the lesson itself

**Unfinished.** Nothing in this folder is in use yet.

The screens show an older wording of [The cat in the box](../../../lessons/quantum-mechanics/the-cat-in-the-box/), typed into the scripts by hand. Since then the lesson has changed and grown to ten minutes, and the box got a better 3D model. This change reads the lesson from the data that the app gets, so that the screens can never fall behind again.

Before you start, [pull request 6](https://github.com/onyxtide/nemwer/pull/6) has to be merged. It holds the final wording.

```sh
uv run nemwer build --drafts --out build/app     # in the root of the repository: the data that lesson_data.py reads
```

## What is here

| File | State |
| --- | --- |
| `lesson_data.py` | Done and tried. It reads all 11 steps, their exercises, the words with a meaning, and the sources, and stops when something in the lesson doesn't fit |
| `scene.py` | Written, never tried. The box: turn it with a finger, watch it shut and open, and the one to play with on the home page |
| `exkit.py` | Done. The markup of the exercises for texts with formulas and numbers of sources in them, and a reason next to each item of `sort` and `predict` |
| `engine.js` | **Half done.** It has the new function `rich`, but `draw`, `grade` and `foot` still return what the old markup needed |
| `pictures/` | Done. `box-turn.webp` is the open box from 13 sides, six degrees apart, five in a row. `box-film.webp` has 32 pictures, eight in a row: in the first 16 the lid comes down over the cat awake, in the rest it rises over the cat asleep |
| `film_box.py` | Done. Makes these two sheets with [the recipe](../../3d/README.md) |

## What is missing in `engine.js`

A text from the lesson can hold `⟦3⟧`, the number of a source that opens a card, and `⟨λ⟩`, a formula. `rich(text, open)` cuts it into pieces, and `exkit.py` draws them. In every place below, `open` is `(i) => set({ card: … })`.

| Where | What it has to return |
| --- | --- |
| `draw` | `x.ask` is `rich(E.ask, open)`. Every option and line gets `parts: rich(o.text)` |
| `draw`, formula | `x.note = (E.note \|\| []).map((n) => rich(n))`, the meaning of each letter |
| `draw`, sort | `asking: !S.res`, `told: !!S.res`. A group gets `some`, true when something is in it. An item gets `good`, `bad`, the colours `r`, `mb`, `mc` of its mark, and `say: rich(it.say, open)` |
| `draw`, predict | `changed` and `change: rich(E.change)`. An item gets `told` and `say` |
| `grade` | For sort and predict it says "2 of 3 are right. Read why next to each one." `otherwise` can be a text or a function |
| `foot` | `say: rich(S.say, open)`, `said` and `mute` for with and without a text, `hint: rich(hint)` |

Each page needs a list `CITES` before the engine. `Book.js()` in `lesson_data.py` writes it, and the gallery of exercises gets an empty one.

## The other steps, in order

1. **Move the four files** over those in `../screens/`, and the pictures to `design/screens/pages/img/`.
2. **`p_lesson.py`: build the steps from the data.** On a phone the order is: scene and caption for a step with a 3D model, label, title, text, drawing with its caption, analogy, exercise. Phone and website then share one script. Today `p_web.py` cuts the markup of the phone apart to get the wide one.
3. **Use the mixes that were chosen**, so that no right answer stands first: order `[2, 4, 0, 3, 1]`, choice `[1, 0, 2]`, sort `[2, 0, 3, 1]`, tiles for the gaps `number, both, one, hides, combines`. The graph goes from 0 to 5 hours in steps of 0.25, starts at 1, and the goal is 75%.
4. **After "Check", scroll the exercise to the top** (`[data-ask]`), because the reasons now stand next to the items.
5. **The card of a source** shows authors and year, the title, what the work says, the exact place, and a link to all sources of the lesson.
6. **The four drawings of the lesson** take the place of the coin, the squares and the dust that were drawn for the screens. `drawing()` in `lesson_data.py` gives them the colours of the look.
7. **Two scenes.** In `meet-the-cat` the box can be turned. In `still-open` the film plays by itself, with "Play again" below it. With less motion only its last picture shows. On the home page the three buttons are "Shut the box for an hour", "Open the box" and "Try it again".
8. **Small words that follow from it:** ten minutes in place of eight, "seven works" in place of six, a sleeping potion in place of a sleeping gas, "Decoherence" as the third idea that was learned, "What is in the box?" as the checkpoint. The review cards and both pages of sources come from the data too.
9. **Compare.** Write a small script that looks for every paragraph of the data in the built pages. Then run the checks from [the page above](../README.md#change-a-screen), and take the pictures again.
10. **[`screens.md`](../../screens.md):** "eight minutes" becomes ten, and the box can be turned.

These pages change: `Main`, `Map`, `MapIdea`, `Lesson`, `LessonCoin`, `LessonGraph`, `LessonRight`, `LessonWrong`, `LessonDone`, `ReviewCard`, `ReviewAnswer`, `Sources`, `ExPredict`, `ExSort`, `ExLabel`, `WebHome`, `WebToday`, `WebMap`, `WebLesson`, `WebDone`, `WebReview`, `WebSources`, and their light versions.
