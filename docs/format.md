# The format

Every field of every file, to look up while you write. [The guide](subject-guide.md) explains how to work, [the exercises](exercises.md) have their own page, and [the example lesson](../lessons/quantum-mechanics/the-cat-in-the-box/lesson.yaml) shows it all in use.

You don't have to learn this by heart. `uv run nemwer check` names the line, says what is wrong, and suggests what you may have meant.

## Where things are

| Path | What it holds | Who changes it |
| --- | --- | --- |
| `curriculum/subjects.yaml` | [the list of subjects](#subjects) | nobody without asking |
| `curriculum/<subject>/map.yaml` | [the units of a subject](#the-map), in order | the thread of that subject |
| `curriculum/<subject>/<unit>.yaml` | [one unit](#a-unit): its animal, its concepts and its lessons | the thread of that subject |
| `curriculum/<subject>/review.yaml` | what the readers of the map found | `nemwer record`, never by hand |
| `curriculum/tools.yaml` | [tools of other scientists](#tools-of-other-scientists) that a chapter leads to | anybody adds |
| `lessons/<subject>/<lesson>/lesson.yaml` | [one lesson](#a-lesson) | the thread of that subject |
| `lessons/<subject>/<lesson>/figures/` | [its drawings](#drawings) | the thread of that subject |
| `lessons/<subject>/<lesson>/review.yaml` | what the reviewers found | `nemwer record`, never by hand |
| `assets/models/<model>/` | [the 3D library](#3d-models), shared by all subjects | anybody adds, nobody changes another's |
| `sources/records/<source>.yaml` | one source with its licence, explained in [`sources/`](../sources/) | anybody adds |

Ids use lower case letters, digits and hyphens, such as `the-cat-in-the-box`. Once an id is in `main` it stays, even when you rewrite everything behind it, because learners keep their progress, their saved things and their notes under it. This goes for concepts, lessons, steps, terms, cards and 3D models. A concept that needs a better id, or that moves to another subject, keeps the old one in its `aliases`. The checks compare each branch with `main` and tell you what is gone.

## Writing YAML

- Indent with two spaces.
- Put longer texts under `>-` and start on the next line. A line break inside is a space, and an empty line starts a new paragraph. Use `|` in place of `>-` for a text with a list.
- Put a text in quotes when it contains a colon followed by a space, or ` #`, or starts with a sign such as `"`, `*`, `[`, `{`, `%`, `&` or `@`.

## Texts

| You write | The learner sees |
| --- | --- |
| `**strong**` and `*emphasis*` | **strong** and *emphasis* |
| `$E = mc^2$` | a formula in the line, in the LaTeX that [KaTeX](https://katex.org/docs/supported) can draw. `\ce{H2O}` writes chemistry |
| `$$E = mc^2$$` on a line of its own | a formula in the middle of the page |
| `- ` at the start of a line | a list |
| `[@evidence-id]` | a small number that opens the source |
| `[atoms](#atom)` | a word to tap, which shows its meaning from `terms` |
| `[[word]]` | a gap, only in the `text` of a `fill` exercise |
| `\$`, `\*`, `\[` | the sign itself |

Titles, labels, names, `alt`, `find` and everything in a map are plain words without any of these, because lists, drawings and screen readers show them as they are.

A citation covers the words in front of it, back to the citation before it or to the start of the text. Put each one right after the part it supports, so that nobody has to guess which source says what. Two next to each other share the same words.

A phone shows little text at once, so aim for these lengths. A text can go over by about half, and then the check fails.

| Text | Words |
| --- | --- |
| `text` of a step | 60 |
| `ask` and `change` | 35 |
| `say`, `right`, `otherwise`, `stops_working` | 40 |
| a hint, a point of the recap | 25 |
| the answer on a card, the meaning of a term | 30 |
| an option or an item | 14 |
| a label | 8 |

## Subjects

`curriculum/subjects.yaml` lists the `subjects`, each with `id`, `title`, `area`, a `line` about it, and `expert_review: true` when a qualified person has to read its lessons before they are published.

## The map

`curriculum/<subject>/map.yaml`:

```yaml
format: map/1
subject: botany
# true when the whole subject is mapped, from the basics to the highest level
complete: false
units: [what-plants-need, inside-a-leaf]
```

### A unit

A unit answers one question with three to eight concepts and two to six lessons, and ends with a checkpoint.

```yaml
format: unit/1
id: what-plants-need
title: What plants need
question: Where does a tree get its wood from?
summary: Water, light and air, and how a plant turns them into itself.

animal:
  model: mouse
  name: Mouse
  story: >-
    Joseph Priestley grew a sprig of mint in a jar for months. He expected it to spoil the air, as
    animals do, but a mouse that he put in there was quite at ease.
  source: priestley-kinds-of-air
  where: Section 2, first paragraph
  link: https://www.gutenberg.org/files/29734/29734-h/29734-h.htm

concepts:
  - id: water-in-plants
    title: Water in plants
    summary: Water enters at the roots, rises through the stem and leaves through the leaves.
    level: foundations
    needs: []
    related: [physics/pressure]
    aliases: [transpiration]
    sources: []

lessons:
  - id: how-water-climbs
    title: How water climbs a tree
    short: How water climbs
    goal: Why water rises a hundred metres without a pump.
    teaches: [water-in-plants]

checkpoint:
  id: what-plants-need-checkpoint
  title: Keep it alive
  short: Checkpoint
  goal: Use water, light and air together.
```

Every unit has an animal. It stands on the page of the unit as raw stone, each concept that is learned polishes a part of it, and in the end a figurine of blue glass and gold stands there.

| Field of the `animal` | What it means |
| --- | --- |
| `model` | the id of its [3D model](#the-animal-of-a-unit). It can wait until somebody makes it. No two units have the same animal |
| `name` | what it is |
| `story` | why it belongs to this unit, in at most 40 words. The story is true |
| `source`, `where`, `link` | where somebody can check it, as in [the evidence of a lesson](#sources-of-a-lesson). `link` is optional |

| Field of a concept | What it means |
| --- | --- |
| `level` | `foundations` (for somebody without training in the subject), `core` (first years of university), `advanced` (later years), `expert` (graduate level and specialists) |
| `needs` | what a learner must know first: concepts of this subject by their id, or `mathematics/powers` for another subject. Name only the direct ones |
| `related` | worth a look, but not needed |
| `aliases` | other names, so that a search finds it. An id that had to be renamed goes here too, and `biology/food-web` when the concept came from another subject |
| `sources` | records of sources that cover the concept |

| Field of a lesson | What it means |
| --- | --- |
| `title`, `short` | its name, and a version of at most 28 characters for the path in the app |
| `goal` | what the learner gets out of it, shown before the lesson starts |
| `teaches` | one to three concepts of this unit. Each concept is taught by exactly one lesson |

The level of a lesson is that of its hardest concept. The checks follow `needs` through all subjects. They refuse circles, a concept that needs something harder than itself, and a lesson that comes before what it needs. A concept that another map doesn't have yet is only a warning until that map is complete.

### Tools of other scientists

Some scientists have made free tools that show an idea better than a picture could. `curriculum/tools.yaml` lists them, and the page of each chapter shows those that fit its ideas under “Try it yourself”. We link to a tool and credit it. Its code and pictures stay where they are, unless its licence and its author allow more.

```yaml
format: tools/1
tools:
  - id: topological-space
    title: Topological Space
    made_by: Sam Whittington
    link: https://samwhittington.github.io/topological-space/
    code: https://github.com/samwhittington/topological-space
    licence: AGPL-3.0
    checked_on: "2027-01-02"
    views:
      - title: Minimal surfaces
        link: https://samwhittington.github.io/topological-space/#/minimal
        try: Bend one soap-film shape into another, and watch what stays the same.
        shows: [mathematics/minimal-surfaces]
```

| Field of a tool | What it means |
| --- | --- |
| `tools` | the list, one entry for each tool or family of tools |
| `id`, `title`, `made_by` | a name for the list, and the names that the learner sees |
| `link`, `code` | its start page, and where its code is |
| `licence` | the licence of its code, as its author states it |
| `checked_on` | the day when somebody last opened every view and read the licence |
| `views` | the places in the tool that we lead to |

| Field of a view | What it means |
| --- | --- |
| `title`, `link` | what it is called with us, and the address that opens it |
| `try` | what to do there and what to look for, in at most 25 words |
| `shows` | one to three concepts, each written as `subject/concept`. The view appears in the chapters of these concepts |
| `large_screen` | `true` when it is hard to use on a phone. The learner is told |

A view shows settled knowledge, like a lesson. Leave out a page that rests on a preprint. `nemwer online` finds links that no longer work.

## A lesson

| Field | What it holds |
| --- | --- |
| `format`, `id`, `title` | `lesson/1`, the name of the folder, and the same title as on the map |
| `kind` | leave it out, or `checkpoint` |
| `language` | `en` |
| `licence` | `CC-BY-SA-4.0`, or `CC-BY-NC-SA-4.0` when it adapts a source that forbids commercial use |
| `written_by` | `ai`, `person` or `both`. The app shows it |
| `outcomes` | what the learner can do afterwards, two to four points |
| `terms` | new words, each with `id`, `term` and `means`. Link each at least once |
| `steps` | six to twelve [steps](#a-step) |
| `recap` | three to six sentences to take home, each with a citation |
| `cards` | three to eight [recall cards](exercises.md#recall-cards) with `id`, `concept`, `ask` and `answer` |
| `adapted_from` | [sources whose words or ideas were reworked](#sources-of-a-lesson) |
| `evidence` | [what each source says](#sources-of-a-lesson) |

### A step

| Field | What it holds |
| --- | --- |
| `id`, `title`, `text` | one idea |
| `about` | the concept that its exercise practises. Every exercise needs it, unless the lesson teaches only one concept |
| `visual` | an [image](#an-image), a [graph](#a-graph), a [table](#a-table) or a [3D model](#a-3d-model-in-a-step) |
| `analogy` | [a comparison with everyday life](#an-analogy) |
| `exercise` | [one of ten types](exercises.md) |
| `challenge` | `true` on the last step only, for a harder exercise that nobody has to solve |
| `unsettled` | `true` when the step is about an open question. Only such a step can cite a preprint |
| `uncited` | why a step needs no source. Each step has a citation or this |

A lesson needs at least four exercises of three types besides the challenge, and at least one for each concept it teaches. [How to spread the types](exercises.md) has its own rules, which the checks count: at most a quarter of one type, never the same twice in a row, and five types with a word puzzle from eight exercises on. A lesson at the levels foundations and core needs an analogy.

### An analogy

```yaml
analogy:
  picture: A queue at a bakery
  stands_for:
    - {here: the queue, means: the water in the stem}
    - {here: somebody leaving with bread, means: water evaporating from a leaf}
  stops_working: People move up because they want to. Water moves because its molecules pull on each other.
```

### An image

```yaml
visual:
  type: image
  file: figures/leaf.svg
  alt: A leaf cut open. Water comes in from the stem on the left and leaves through small openings below.
  caption: Inside a leaf.
```

A drawing or photo from an open source also needs `credit: {source: <source id>, changes: <what was changed>}`. The checks then treat that source as [adapted](#sources-of-a-lesson).

### A graph

```yaml
visual:
  type: graph
  alt: A curve that rises steeply at first and then levels off.
  x: {label: Light, from: 0, to: 10}
  y: {label: Sugar made, from: 0, to: 1, as: percent}
  curves:
    - {label: One leaf, y: x/(x + 2), colour: leaf}
  points:
    - {x: 2, y: 0.5, label: Half speed}
  caption: More light helps less and less.
```

`curves` are formulas in `x`. An axis can have `scale: log`. The colours are `ink`, `blue`, `gold`, `ember`, `leaf` and `violet`, and every curve also gets its own dashes and its label.

### A table

```yaml
visual:
  type: table
  columns: [Part, What it does]
  rows:
    - [Root, Takes in water]
    - [Leaf, Makes sugar]
  caption: Two parts of a plant.
```

Two or three columns and up to six rows fit on a phone.

### A 3D model in a step

```yaml
visual:
  type: model
  model: schrodinger-cat
  highlight: [lid]
  animation: fall-asleep
  caption: The cat and its box.
```

`highlight` names parts and `animation` a movement from the [description of the model](#3d-models). `uv run nemwer find 3D cat` searches the models that exist.

Some learners never open the model and see only its still picture. When something moves, let the caption say what happens.

### Sources of a lesson

`evidence` holds what a source says, in your own words, at a place that somebody else can find. A text cites it with `[@water-rises]`.

```yaml
evidence:
  - id: water-rises
    source: open-plant-book
    where: Chapter 3, section 2, page 41
    link: https://example.org/open-plant-book/3-2
    says: >-
      Water evaporating from the leaves pulls more water up from the roots. This works without a pump.
    quote: evaporation at the leaf surface pulls water upwards
```

- `where` is exact enough to check: a page, a section, a figure or a table.
- `says` is what the source really says, also when that is less than you hoped for.
- `quote` and `link` are optional. Quote only sources with an open licence, and only a sentence or two.

When a lesson reworks the wording, the examples or the structure of an open source, credit it here as well:

```yaml
adapted_from:
  - source: open-plant-book
    parts: the example with the paper towel in chapter 3
    changes: Shortened, rewritten as an exercise, and moved into a kitchen.
    credit_line: Download for free at https://example.org/open-plant-book
```

- `credit_line` is for sources whose owner asks for a credit in set words. The `notes` and the `licence_note` of the record say so. Copy the words exactly. The app shows them at the foot of every screen of the lesson.
- A picture from such a source has its own `credit_line` under `credit`, which the app shows right below the picture.
- A source with `checked_how: index-only` can be cited but not adapted, because nobody has read its licence on its own pages yet.

## A checkpoint

A checkpoint is a lesson with `kind: checkpoint` in a folder of its own. It has 8 to 20 steps with at least eight exercises, no analogy, recap or cards, and it asks about every concept of its unit. Use new situations, and mix the concepts as real problems do.

## Formulas

Formulas in exercises and graphs are written on one line: `2*x`, `x^2`, `sqrt(x)`, `sin(2*pi*t)`, `3*10^8`, `1.5e-9`. Always write the `*`. Angles are in radians, `ln` is the natural logarithm, and `log10` and `log2` are the others. Compare with `==`, `!=`, `<`, `>`, `<=` and `>=`. [This list](exercises.md#formula) has every function.

A `check` can go further than what learners type:

| Write | It means |
| --- | --- |
| `diff(x^3, x)` and `diff(x^3, x, 2)` | the first and the second derivative |
| `integrate(x^2, x)` and `integrate(x^2, x, 0, 1)` | an integral without and with limits |
| `limit(sin(x)/x, x, 0)` | a limit |
| `sum(1/n^2, n, 1, 10)` and `product(n, n, 1, 5)` | a sum and a product |
| `root(cos(x) - x, x, 0, 1)` | where something is zero between two values |
| `det([[1, 2], [3, 4]])`, `trace(…)`, `rank(…)` | properties of a matrix |
| `erf(x)`, `gamma(x)` | special functions |

Units in `given` are written like `9.8 m/s^2`, `0.5 mol/L` or `310 K`. Give temperatures in kelvin.

## Drawings

Draw your own in SVG. They are small, sharp on every screen, and their parts can be used in exercises.

- `viewBox="0 0 350 280"`, no text below 13 px, and at most six labels.
- Give each part that an exercise points to an `id`.
- No scripts, animations, embedded pictures or links to other files, and at most 60 kB.
- Colours come from these roles, so that a drawing works in light and dark mode. Write `var(--nw-blue, #2F7FD6)`, with the light colour as the second value.

| Role | Light | Dark | Use |
| --- | --- | --- | --- |
| `ink` | `#0B1730` | `#F3EBDD` | outlines and labels |
| `ink-soft` | `#4A5872` | `#A9B6CC` | less important lines and labels |
| `line` | `#C3D0E0` | `#2F4470` | grids and borders |
| `ground` | `#FFFFFF` | `#0B1730` | the background |
| `wash` | `#E3EEFA` | `#14264A` | soft areas |
| `blue` | `#2F7FD6` | `#4F9AE8` | the main thing |
| `gold` | `#E0A02C` | `#E9B44C` | the second thing, light, energy |
| `white` | `#FFFFFF` | `#F7F3EA` | only what is really white, such as snow, bone or a white mouse |
| `on-gold` | `#0B1730` | `#0B1730` | text and lines on gold and on white |
| `ember` | `#C2452D` | `#E0664C` | heat, danger, the thing to notice |
| `leaf` | `#0F8A73` | `#2BA58C` | living things |
| `violet` | `#7656C9` | `#9C80E6` | anything else |

`white` stays light in both modes, and `on-gold` stays dark. So give a white thing an outline in `on-gold`. In light mode the line shows it, and in dark mode the filling does.

Never let a colour carry the meaning alone. Add a label, a pattern or a shape.

Photos can be used as `.webp`, `.png` or `.jpg` up to 300 kB when their licence is known and allows it.

## 3D models

A model belongs to everybody. Search before you make one, with `uv run nemwer find 3D cat`. Its folder `assets/models/<model>/` holds three files:

- `model.glb`: everything in one file, at most 2 MB, 50,000 triangles and textures of 1024 pixels. Export it without Draco or other compression, because not every phone can unpack that.
- `poster.webp`: a picture of it, 1400 × 1120 with a transparent background, at most 300 kB. The app shows it until the model is loaded, and to anybody who doesn't open it. Look at it on `#14264A` first, because Nemwer opens dark, and then on `#E3EEFA`.
- `model.yaml`: its description.

```yaml
format: model/1
id: water-strider
title: A water strider
kind: character
alt: A small insect with six long legs, standing on water without breaking the surface.
parts:
  leg: One of the six legs
animations:
  walk: It takes a few steps
licence: CC-BY-SA-4.0
made_by: Nemwer
made_with: Blender
```

- `kind` is `character` for figures that tell a story, `everyday` for things from an analogy, `scientific` for true structures, and `animal` for [the animal of a unit](#the-animal-of-a-unit). A scientific model names the `sources` it was built from, such as the entry of a protein in a database.
- `parts` and `animations` use the names of the nodes and animations inside `model.glb`.
- `licence` is `CC0-1.0`, `CC-BY-4.0` or `CC-BY-SA-4.0`, `made_by` is the credit, `made_with` names the tool, and `link` leads to the original when it comes from elsewhere.
- `not_to_scale` says what is wrong about the proportions. Nearly every picture of an atom or a cell needs it.

Characters are friendly and drawn with care, never silly. They may be sleepy, curious or surprised, but they are not hurt and don't suffer.

### The animal of a unit

It starts as raw stone and ends as a figurine of blue glass and gold. It stays a figurine: there is no version with fur, feathers or skin. All these animals are made with one recipe, so that they look like a family. Subject threads choose the animals and don't make them.

```yaml
format: model/1
id: mouse
title: A mouse
kind: animal
alt: A small mouse sitting up, with its front paws together.
polish: [tail, left-foot, right-foot, belly, back, paws, head, ears, eyes]
licence: CC-BY-SA-4.0
made_by: Nemwer
made_with: Blender
```

- `polish` names at least 9 parts of `model.glb`, in the order in which they are polished. The eyes come last, because they light up when the unit is finished. Each part has a name of its own, and none lies inside another. `model.glb` shows the polished animal, and the app itself makes a part look like raw stone.
- `poster.webp` is upright here, 1000 × 1250, and shows the polished animal. The model starts at the same camera, so that the 3D figurine can take the place of the picture without a jump.
- `stages.webp` is optional and shows how far the stone is polished, so that a list or a map needs no 3D file. It holds small pictures of 400 × 500 on one transparent sheet, six in a row, at most 500 kB. The first is the raw stone, and each of the others has one part more polished, in the order of `polish`.
