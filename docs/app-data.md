# The data for the app and the website

`uv run nemwer build` turns the finished lessons into plain JSON. The Android app and the website read the same files, and never the YAML. Nothing is left for them to look up or to work out: texts are split into pieces, formulas are drawn and spelled out, sources are numbered.

```sh
uv run nemwer build                     # finished lessons only, into build/app
uv run nemwer build --drafts --out build/try   # also lessons that still wait for a review
```

| File | What it holds |
| --- | --- |
| `index.json` | every subject, unit, lesson, concept and 3D model, for all screens outside a lesson |
| `lessons/<subject>/<lesson>.json` | one lesson with everything in it |
| `lessons/<subject>/<lesson>/` | its drawings and photos |
| `models/<model>/` | the 3D library: `model.glb` and `poster.webp`, and for the animal of a unit often `stages.webp` |

Addresses of files inside the JSON start at the folder of `index.json`.

## The index

`format` is `nemwer-index/1`.

- `subjects`: each with `id`, `title`, `area`, `line` and its `units`. A unit has `id`, `title`, `question`, `summary`, its [`animal`](#the-animal-of-a-unit), `lessons`, and often a `checkpoint`. Some have `tools`: places in the [tools of other scientists](format.md#tools-of-other-scientists), each with `title`, `link`, `try`, `shows`, `large_screen` and a `tool` with the `title`, `made_by`, `code` and `licence` to credit.
- Each lesson and checkpoint has `id`, `title`, `short`, `goal`, `level`, `state`, `teaches` and `needs`, and `minutes` once it can be played. Only a lesson whose `state` is `ready` has a file, unless the build was made with `--drafts`. All others are still being written, and the app can show them as coming later.
- `concepts`: each with `title`, `summary`, `level`, `needs` and `related`. Together they are the map that connects all subjects. `aliases` holds the ids that a concept had before, which can be from another subject.
- `models`: each with `kind`, `title`, `alt`, `file`, `poster`, `parts`, `animations`, `made_by` and `licence`, and some with `not_to_scale` and a `view`, which is [the camera of the picture](#the-animal-of-a-unit).

Ids are `subject/lesson` and `subject/concept`. They never change, so progress can be stored under them.

### The animal of a unit

The `animal` of a unit has a `name`, a true `story`, the `source` of the story with `where` and often a `link`, and the id of its `model`. The model may not be in `models` yet. Then show the name and the story without a figure.

Such a model has the `kind` `animal` and up to two more fields:

- `polish`: the names of its parts inside the file, in the order in which they are polished, the eyes last.
- `stages`: small pictures for lists and maps, 400 × 500 each, six in a row on one sheet. The first is the raw stone, the next has one polished part, and the last has them all. It is missing when there is no such sheet.

The app paints the raw stone itself: dark blue `#1E2C49`, rough and without shine, with its lines in dull bronze `#4A4534`. Polish the same share of the parts as the share of the unit's lessons that somebody has learned, rounded down. Only the last part, the eyes, waits for the checkpoint. With 5 lessons and 9 parts, that is 1, 3, 5, 7 and 8 parts, and all 9 after the checkpoint. In a unit without a checkpoint the last lesson polishes them all.

The finished animal stays a figurine of blue glass and gold, and it never turns into a living one. This is the only one to show in 3D: start with `poster.webp` and let `model.glb` take its place when somebody wants to turn it. `view` holds the camera of the picture, so that nothing jumps: `orbit` with the degrees round it, the degrees from the top and the distance in metres, the `target` it looks at, and its `field` of view in degrees.

What counts as learned is up to the app. The index has everything it needs for that: each lesson names what it `teaches`, and each exercise says what it is `about`.

## A lesson

`format` is `nemwer-lesson/1`. Next to the facts from the index a lesson has:

| Field | What it holds |
| --- | --- |
| `licence`, `written_by`, `language` | to show at the end of the lesson and on its sources page |
| `outcomes`, `recap` | lists of texts |
| `terms` | by id, each with `term` and `means` |
| `steps` | each with `id`, `title`, `text`, `challenge` and `unsettled`, and often `visual`, `analogy` and `exercise`. A step with an exercise also has `about`, the concept that it practises |
| `cards` | for the reviews, each with `id`, `concept`, `ask` and `answer` |
| `sources` | in the order of their numbers, each with its facts, `adapted` (what was reworked, or `null`) and `evidence` (what it says, and where) |
| `credit_lines` | words that the owner of a source asks for. Show each one at the foot of every screen of this lesson, exactly as it is |

### Texts

A text is a list of blocks: `paragraph` with `content`, `list` with `items`, or `formula`. The content is a list of pieces:

| `type` | Fields |
| --- | --- |
| `text` | `text` |
| `strong`, `emphasis` | `content`, which holds more pieces |
| `maths`, and `formula` as a block | `tex`, `mathml` to draw it, and `say`, the words for a screen reader |
| `cite` | `source`, the number to show, and `evidence`, the entry to open |
| `term` | `text`, and `term`, the id of its meaning |
| `gap` | `index`, only in the text of a `fill` exercise |

Plain strings are `title`, `alt`, `label`, `name`, `find`, `not_to_scale` and everything in the index, because lists, drawings and screen readers show them as they are. Lists of blocks are all other words that a learner reads, even short ones such as `ask`, `right`, `hints` and `caption`. In a list like `hints` or `rows`, each entry is one text.

Show the number of a source once when the same one comes twice in a row. Put no space between a number and % or °.

### Visuals

`type` is `image`, `graph`, `table` or `model`, with the fields from [the format](format.md#a-step). Drawings use the colours of the app through the variables `--nw-ink`, `--nw-blue` and so on, so place an SVG in the page itself and not in an `<img>`. `tools/player/graph.js` draws a graph as SVG.

A picture from another source has a `credit` with the number of the `source`, the `changes` and sometimes a `credit_line`. Show it right below the picture.

### Exercises

The fields are those from [the exercises](exercises.md), without `check`, `given` and `from`, which are only there for the authors. The app needs a few more facts:

| Type | What is added |
| --- | --- |
| `number` | `tolerance` is always a number in the unit of the answer |
| `fill` | `gaps` holds the right tiles in order, and `tiles` all tiles to choose from |
| `order` | `items` are in the right order, each with `text`, and all but the first with `say` |
| `sort` | each item has a `key`, which names it in an answer |
| `explore` | `values` is a list of `name` and `formula`, to be worked out in this order, and `goal` is always a list |

Shuffle options, tiles, items and names before you show them, unless `keep_order` is set.

## Marking an answer

`tools/runtime/mark.js` decides whether an answer is right. It is plain JavaScript without dependencies and runs in the browser, in Node, and in an app with a JavaScript engine. The checks use the same rules, and `tools/tests/vectors/` holds the examples that both must pass. An app in another language can test itself against them too.

```js
import { mark } from "./mark.js";
mark(step.exercise, answer); // { right, say, at, parts, missing, mixes_up, test }
```

- `right`: whether the whole answer is right.
- `say`: the texts to show. For `predict` and `sort` there is one for each item, to be shown next to it. For `fill`, `order` and `label` there are at most two at a time, and the next try brings the others.
- `at`: for `choice` with several picks, `fill`, `order` and `label`, what each of these texts is about: the number of the option, gap, item or place, counted from 0. Show its name in front of the text.
- `parts`: which parts are right, for exercises that have several.
- `missing`: with `pick: many`, that nothing is wrong yet but something is still missing.
- `mixes_up`: a list of other concepts that this answer really belongs to, such as `["physics/weight"]`. It is empty when the answer is right or only a slip.
- `test`: for a wrong formula, a place where anybody can see that it fails, such as `{ at: { t: 1 }, yours: 2, right: 0.5 }`.

`others(step.exercise, answer)` from the same file returns the replies to all the other wrong answers of a `choice`, `spot`, `number` or `formula`, each with `what` and `say`. Offer them after the right answer, closed at first.

| Type | An answer looks like | |
| --- | --- | --- |
| `choice` | `[0, 2]` | the picked options, counted from 0 |
| `predict` | `["down", "up"]` | one word for each item |
| `number` | `36` | in the unit next to the field |
| `formula` | `"2^(-t)"` | as it was typed |
| `fill` | `["oxygen", "sugar"]` | one tile for each gap |
| `order` | `[2, 0, 1]` | the items in the order of the learner |
| `sort` | `[["Wind"], ["Coal", "Gas"]]` | the keys in each group |
| `label` | `["Root", "Leaf"]` | one name for each place |
| `spot` | `1` | the picked line or place, counted from 0 |
| `explore` | `{"t": 2}` | where the controls stand |

`tools/player/` plays a lesson with all of this in a few hundred lines, and is a good example to start from.

## What a profile can keep

Everything that a learner meets has an id that stays. So the app can store progress, saved things and notes without storing the lesson itself.

| What | Where it belongs |
| --- | --- |
| how far somebody got | the id of the lesson, and the ids of its `steps` |
| what somebody knows | the concept: `about` of an exercise, or `concept` of a card |
| which hints were opened | the lesson and the step |
| a saved lesson, concept or 3D model | its id in the index |
| a saved step, word or card | the lesson, the list (`steps`, `terms` or `cards`), and the id in it |
| two ideas that somebody mixes up | the concept of the exercise, and those that marking returns in `mixes_up` |

- When a stored concept isn't in the index any more, look for it in the `aliases` of the others.
- Store the words together with everything that is saved. Lessons are improved, and one can be taken back when a source turns out to be wrong.
