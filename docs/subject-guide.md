# Guide for a subject thread

You look after one subject of Nemwer. This page leads from an empty folder to lessons that are ready for the app. Two more pages are there to look things up: [the format](format.md) and [the exercises](exercises.md). Read [the example lesson](../lessons/quantum-mechanics/the-cat-in-the-box/lesson.yaml) before you write your first one.

## What is yours

- You write in `curriculum/<subject>/` and `lessons/<subject>/`.
- You can add new files to `sources/records/` and `assets/models/`. Files that are already there belong to everybody, so leave them as they are. There is one exception: when you have read the licence of a source again on its own page, you can bring its record up to date.
- Leave the other files in `sources/` alone. They are rebuilt after merging.
- Everything else is shared. If a check is wrong or the format can't do what you need, don't work around it. Say so in your pull request, so that it is fixed once for all subjects.
- Work on a branch of your own, and start each new branch from the latest `main`. Other subjects are merged all the time.

## Set up

You need [uv](https://docs.astral.sh/uv/) and Node 20 or newer.

```sh
uv sync
npm ci --prefix tools/runtime
uv run nemwer status <subject>
```

## First the map

The map comes before any lesson, because other subjects link to it.

1. Read the page of your subject in [`sources/subjects/`](../sources/subjects/). It lists the books, courses and papers you can use, says which topics belong to other subjects, and splits the subject into work packages that several agents can take at the same time. Papers come only from the [paper lists](../sources/papers/README.md), and the check refuses the record of any other paper.
2. List the concepts, from the first thing a beginner needs to what specialists still argue about. The tables of contents of two or three good textbooks are a safe start. A concept is one idea that can be explained, practised and repeated on its own.
3. Search before you add one, with `uv run nemwer find entropy`. If another subject teaches it, link to it with `needs` or `related`.
4. Group the concepts into units. Each unit answers one question that makes somebody curious, and builds on the units before it.
5. Choose an animal for each unit. It starts as raw stone, each concept polishes a part of it, and at the end it is a figurine of blue glass and gold. Take the real animal from the history of the idea, like Schrödinger's cat, or one that shows the idea with a true fact, like the water strider that is held up by surface tension. The story needs a source. If you find none, take another animal. You only choose it, because all animals are made with one recipe.
6. Write the list of units in `curriculum/<subject>/map.yaml`, and each unit in a file of its own beside it. [The format](format.md#the-map) shows both. Set `complete: true` when the map covers all four levels.
7. Run `uv run nemwer check <subject>`, and give the map to [an independent reader](#independent-readers).
8. Open a pull request with the map alone.

## Then the lessons

Go unit by unit, with one pull request for each. The lessons of a unit can be written at the same time by several agents, because each lesson has its own folder.

1. **Collect.** Start from a source for CC BY-SA lessons, and take a NonCommercial one only when nothing else covers the topic. Read the record of each source first. Its `notes` and `licence_note` say what the owner asks for, such as a credit in set words. NASA, PhET, CK-12 and older OpenStax text have [rules of their own](../sources/README.md#sources-that-need-care). Then open the source and write down under `evidence` what it says and where, before you write anything else. What you remember is not a source.
2. **Start** the file with `uv run nemwer new <subject>/<lesson>`.
3. **Write** the steps. The next section says what makes them good.
4. **Check** with `uv run nemwer check <subject>/<lesson>`, and repair until it only asks for reviews.
5. **Play** it with `uv run nemwer preview <subject>/<lesson> --pictures`. Look at every picture, in light and in dark. Without a browser, leave out `--pictures`. The page is one file that works on its own, so you can also show it to somebody who doesn't have this repository.
6. **Hand it to [three independent readers](#independent-readers)**, and repair what they find.
7. **Check the references** with the skill `claude-science:citation-check`: does each one exist, is it the work you mean, and has it been retracted?
8. **Finish** when `uv run nemwer check <subject>/<lesson> --require reviewed` finds nothing.

## What makes a lesson good

- **It opens with a question, not with a definition.** Let the learner guess or try something before you explain it.
- **Each step holds one idea**, and at least every third step asks for something.
- **It starts from everyday life.** Compare new ideas with kitchens, queues, bicycles or the weather, in a way that works anywhere in the world. Always say where the comparison stops working.
- **It is as deep as its level.** Foundations need no training. Advanced and expert lessons have real derivations, real data and open questions, in the same friendly voice.
- **It can be touched.** For each idea, first look for something that a learner can move, try out or turn: an `explore`, a 3D model, a puzzle. Take a drawing, a graph or a photo when that isn't possible or would take too long, or when a still picture explains it better. The checks remind you when nothing in a lesson moves.
- **It uses characters where they help** somebody to see or remember, like the cat for Schrödinger. Look for a model with `nemwer find` before you make one.
- **It varies.** Spread the [types of exercise](exercises.md) evenly, so that nobody can guess what comes next. The last step can be a harder challenge.
- **It explains every wrong answer.** Each one gets [a reply of its own](exercises.md#replies-to-wrong-answers), which starts from the idea behind it, says why it doesn't fit, and leads on. This is where most people read theory, so put it there. When a learner takes one idea for another, name that idea with [`mixes_up`](exercises.md#hints-and-mix-ups), so that the app can bring back both.
- **It works for everybody.** Describe every picture, never rely on colour, and explain each new word.
- **It helps before it tells.** Hints lead towards the answer without giving it away.
- **It respects the learner.** Speak to "you" in short sentences and British spelling. Leave out empty praise, pressure and words like "simply". Points and rewards come from the app.

## What stays out

Nemwer explains how things work and never tells anybody what to do.

- **Medicine and pharmacology:** explain what happens in the body. No doses, no treatment plans, no "you should".
- **Experiments and operations:** explain what they show and why they work, not how to repeat them.
- **Dangerous knowledge:** nothing about making weapons, poisons, explosives or illegal drugs, even when a source describes it. The same goes for making a germ spread more easily, cause worse disease or resist treatment, and for breaking into computers. A lesson can explain why a defence works.
- **Money and law:** no advice.
- **Unsettled claims:** a preprint or a single new study can only appear as an open question, in a step with `unsettled: true`.

The checks mark sentences that look like this. They read words and not meaning, so what they miss is still yours to find.

## Independent readers

Somebody who knows the answers can't tell whether a lesson teaches them. So each sheet goes to a fresh agent that has never seen the lesson or the map.

| Sheet | What the reader does |
| --- | --- |
| `<subject>/<lesson> questions` | answers every exercise without seeing the answers |
| `<subject>/<lesson> sources` | opens every source and compares it with the claims that cite it |
| `<subject>/<lesson> reading` | reads every step as a learner, looks for mistakes, and for anything that should stay out |
| `<subject> map` | reads the map: is it true and in a good order, does the story of each animal hold, and is anything missing? |

```sh
mkdir -p build/sheets/<lesson>
uv run nemwer sheet <subject>/<lesson> questions > build/sheets/<lesson>/questions.md
```

Give the agent this and nothing more:

> Follow the instructions in `build/sheets/<lesson>/questions.md`. Don't open any other file of this repository, except pictures that the sheet names. Write the filled form to `build/sheets/<lesson>/questions.yaml`, and tell me what was unclear.

Then record what comes back:

```sh
uv run nemwer record <subject>/<lesson> build/sheets/<lesson>/questions.yaml --by ai
```

For the map, write `<subject>` in place of `<subject>/<lesson>` and of `<lesson>`, and `map` in place of `questions`.

Hand out all sheets at the same time, and wait for every reader before you change anything, because each change needs another look. A wrong answer is a finding about the lesson. Improve the exercise, not the reader. Then change what is marked `fix` or `partly`, and follow other remarks only where they clearly help. A new sheet asks only for the parts that changed, and it goes to a new reader.

Medicine and pharmacology also need a person who is qualified in the field. `uv run nemwer sheet <subject>/<lesson> expert` prints what they need, and an agent can't sign it. Until then the lesson can be merged, but the app leaves it out.

## Skills for each subject

For every subject:

| Skill | Use it to |
| --- | --- |
| `claude-science:sci-core-lit-review` | find the papers and reviews on a question |
| `claude-science:citation-check` | check every reference of a lesson, up to 40 at a time |
| `claude-science:sci-core-figure-style` | check a drawing of data |
| `meshy-3d-agent:meshy-3d-generation` | make a 3D model |
| `bio-research:scientific-problem-selection` | choose the open questions for an expert unit |

For some subjects:

| Subject | Skill | Use it to |
| --- | --- | --- |
| Mathematics | `math-olympiad` | test a proof before it goes into a lesson |
| Physics, quantum mechanics, quantum computing, astrophysics, space science, earth science, engineering, robotics | `claude-science:sci-core-data-animation` | simulate motion, waves and fields, and see what a drawing should show |
| Computer science, AI and machine learning | `math-olympiad`, `claude-science:sci-core-data-animation` | test a proof, and watch a small algorithm or network at work before you draw it |
| Chemistry | `sci-chem-small-molecules` | look up molecules, their properties and reactions |
| Biochemistry | `sci-biochem-protein-structure`, `sci-chem-small-molecules`, `sci-bio-pathways`, `sci-biochem-protein-design` | look up proteins, enzymes and pathways, and explain how proteins are designed |
| Biophysics | `sci-biochem-protein-structure`, `claude-science:sci-core-data-animation` | look up the shapes of proteins, and simulate motion |
| Biology, ecology, botany, zoology, agriculture | `sci-bio-literature`, `sci-bio-gene-protein-lookup` | find papers, and look up genes and proteins of any species |
| Cell biology | `sci-bio-literature`, `sci-bio-pathways`, `sci-bio-single-cell` | look up signals, partners of a protein, and types of cells |
| Genetics | `sci-bio-human-genetics`, `sci-bio-gene-regulation`, `sci-bio-gene-protein-lookup` | look up variants, switches and genes |
| Neuroscience | `sci-bio-literature`, `sci-bio-single-cell` | find papers, and look up types of nerve cells |
| Bioinformatics | `sci-bio-omics-datasets`, `sci-bio-single-cell`, `sci-bio-gene-regulation` | find real data for examples |
| Marine biology | `sci-bio-literature`, `sci-bio-omics-datasets` | find papers and studies of life in the sea |
| Microbiology and immunology | `sci-bio-literature`, `sci-bio-gene-protein-lookup`, `sci-bio-pathways` | find reviews, and look up genes, proteins and signals of microbes and of the immune system |
| Medicine | `sci-bio-literature`, `sci-bio-human-genetics`, `sci-bio-cancer-genomics` | find reviews, and explain how a disease works |
| Pharmacology | `sci-chem-drug-research`, `sci-chem-small-molecules`, `sci-bio-pathways` | explain what a medicine does in the body, never how much to take |

What a database says is a claim like any other. The database needs a record in `sources/records/` with its licence.

The skills ask public databases, and many cloud machines block those. Then read pages through a connector such as PubMed, bioRxiv, ChEMBL or Tavily, or ask the owner of the project for wider network access. `claude-science:doctor` tells you what works. Never guess what a blocked page says.

## Before you open the pull request

- `uv run nemwer check <subject> --require reviewed` finds nothing, and neither does `python3 sources/build.py check`.
- You looked at the pictures of every new lesson.
- It holds only your subject, new source records and new models, and no keys or personal data.
- The description names what is new, and anything you weren't sure about.

GitHub then runs all checks again, and also asks the DOI registries about retracted papers.
