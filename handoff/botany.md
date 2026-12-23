# Handoff: botany

State on 2026-12-23. The curriculum of botany is planned in full, but it is still a plan in text files. Nothing is in
`curriculum/botany/` yet, no source record was added, and no lesson was written.

| What | Where | State |
|---|---|---|
| Curriculum plan: 45 units, 278 concepts, 136 lessons, 45 checkpoints | [botany/1-foundations.txt](botany/1-foundations.txt) (units 1 to 9), [2-core.txt](botany/2-core.txt) (10 to 23), [3-advanced.txt](botany/3-advanced.txt) (24 to 37), [4-expert.txt](botany/4-expert.txt) (38 to 45) | Written, not reviewed |
| Table of 130 papers that need a source record | [botany/sources-to-record.csv](botany/sources-to-record.csv) | Details and licences looked up, records not made |
| Ten web pages and books that need a record | below | Read, records not made |
| Structure check of the plan | [botany/check_plan.py](botany/check_plan.py) | Passes: `python3 handoff/botany/check_plan.py handoff/botany` |

## The format of the plan

One line for each thing, fields split at `|`. A script can turn it into `map.yaml` and the 45 unit files
([docs/format.md](../docs/format.md) has the fields, `curriculum/quantum-mechanics/first-look.yaml` is the pattern).

```
U unit id | title | level of all its concepts
Q question of the unit
S summary of the unit
A animal model | name | source record | where in the source | link
T story of the animal
C concept id | title | summary | n: needs | r: related | a: aliases | s: source records
L lesson id | title | short title, empty when it is the same as the title | concepts it teaches | goal
K title of the checkpoint | goal          (id: <unit>-checkpoint, short: Checkpoint)
```

## What was checked, and what was not

- Checked by script: every concept is taught by exactly one lesson, every `needs` inside botany exists and comes
  earlier, ids and aliases don't clash, short titles have at most 28 characters, units have 3 to 8 concepts.
- Checked by reading: each of the 45 animal stories was compared with its source, some of them only with the abstract.
  The line `A` says where to look.
- Compared with the contents of four openly licensed botany and biology textbooks (Briggs, Shipunov, Bellairs, Kimball).
- **Not checked:** the concept summaries against their sources, claim by claim. The sources behind `s:` say where to
  look, not that the sentence was found there. In the table, `text_saved_and_read_in_part` tells how far each paper was
  opened: `full` (46), `abstract` (33) or `no` (51, chosen from search results, title and journal).
- **Not run:** `nemwer check botany` (there are no YAML files yet), the retraction check of the new papers, the map
  review by an independent reader, and the word limits of the format apart from the concept summaries (at most 40 words).

Look at these first, because the wording or the source is weakest there:

- `c4-evolution` ("more than sixty groups"), `rise-of-flowers` and `fossils-and-clocks` ("about 135 million years"),
  `height-limits` ("120 to 130 metres"), `plant-extinction` ("two in five"), `haustorium` ("about a dozen times").
  Compare the numbers with the source.
- `floral-symmetry`: the source is about sunflowers, the example is a snapdragon. A better source is needed.
- `counting-plants`: the source by Franco and Silvertown is closed and was not opened.
- `plant-strategies`, `plant-life-forms`, `forest-types`, `root-stem-cells`: they rest on one introductory textbook.
- `fungal-networks`, `plant-learning-claims`, `sound-and-vibration`, `allelopathy`, `defence-priming`: open questions.
  Keep both sides.

## Sources

- The table has the licence, where it was read, and the `use` that follows from it (104 `adapt`, 3 `adapt-nc`, 23
  `cite-only`). Authors, volume, issue and pages can be read again from
  `https://api.crossref.org/works/<doi>`. Crossref allows only a few requests at once (it answered 429 to six at a time).
- `crossref_updates` names four papers with a correction or a new version. Read what changed.
- `python3 sources/build.py record <doi>` works only for papers in `sources/papers/`, and left out authors, volume and
  pages when it couldn't reach Crossref.
- The other source ids in the plan already have a record in `sources/records/`.

Ten sources that are not papers with a DOI, or have a better link:

| Record id | What it is | Licence as read | Suggested use |
|---|---|---|---|
| `gosse-aquarium` | Philip Henry Gosse, The Aquarium, 1854, on Wikisource | public domain | adapt |
| `hershey-dodo-tambalacoque` | David Hershey, on the dodo and the tambalacoque, Plant Science Bulletin 50(4), 2004, page 105. https://www.botany.org/psbarchive/issue/2004-v50-no-4.html | the site's footer says CC BY-NC-SA 4.0 for items posted by their authors | cite only until it is clear that this covers the old issue |
| `aphis-japanese-beetle` | USDA APHIS, Japanese Beetle, last modified 2025-09-26 | a work of the US government, no statement on the page | adapt |
| `nps-saguaro-birds` | US National Park Service, Birds, Saguaro National Park | a work of the US government, no statement seen | adapt |
| `usu-porcupine-damage` | Utah State University Extension, Utah Forest Facts 038, October 2019 | none seen | cite-only |
| `linnean-society-zoology-staircase` | The Linnean Society of London, Zoology, on the raccoon Sjupp | none seen | cite-only |
| `junco-project-chapter-1` | Ordinary Extraordinary Junco, Indiana University, chapter 1, on William Rowan | copyright, no open licence seen | cite-only |
| `yale-scientific-plant-animal-hybrids` | Yale Scientific Magazine, November 2023. The author's name was not found. It reports on 10.1126/science.abn4116 | none seen | cite-only |
| `wsnwcb-cordgrass` | Washington State Noxious Weed Control Board, draft written findings on Spartina anglica, 1997 (PDF) | none seen | cite-only |
| `whittaker-krakatau` | R. J. Whittaker and S. H. Jones, Journal of Biogeography 21(3), 245-258, 1994, abstract on gov.uk | none shown for the article | cite-only |

`sujii-brazil-nut-genetics` has a DOI, but the open copy is the PDF at Embrapa that the plan links to.

## Agreements with other subjects

- Each subject has its own animals, one for each unit, and no animal may appear twice. The 45 of botany are in the lines
  `A`. Given back, free for others: woolly mammoth, cassowary, woolly bat, blue-banded bee, great pond snail, mole-rat,
  flying fox, arctic ground squirrel, hoverfly. The potoroo went to cell biology.
- Subject threads choose the animals but don't make the 3D models. None of botany's 45 models exists yet, so the check
  will warn about each of them.
- Left to others: plant breeding, soil and farming (agriculture); algae, fungi and microbes in themselves, biomes and
  succession (biology, marine biology); the reactions of photosynthesis and respiration (biochemistry); inheritance
  (genetics).
- The plan links to these concepts of other subjects. The ids come from the lists that those threads shared. Compare them
  with the maps once these are merged. An unknown id is only a warning until that map is complete.

- biology: `adaptive-radiation` `age-structured-model` `allometry` `ancestral-state-reconstruction` `artificial-selection` `asexual-reproduction` `biodiversity` `biomes` `birth-death-model` `carbon-cycle` `clade` `coevolution` `common-ancestry` `competition` `convergent-evolution` `disturbance` `dormancy` `experimental-design` `fungal-body` `hybrid-zone` `incomplete-lineage-sorting` `invasive-species` `life-on-land` `microbiome` `molecular-clock` `mutualism` `natural-selection` `niche-partitioning` `nitrogen-cycle` `parasitism` `pattern-recognition` `phenological-mismatch` `phenotypic-plasticity` `producers-and-consumers` `range-shift` `scientific-names` `sexual-reproduction` `species-concepts` `succession` `trade-offs` `tree-of-life`
- biophysics: `diffusion` `flow-through-a-tube` `light-absorption` `osmotic-pressure` `power-amplification` `structural-colour`
- cell-biology: `apoptosis` `calcium-signal` `cell` `cell-memory` `chloroplast` `coupled-transport` `endosymbiosis` `microtubule` `mitochondrion` `mitosis` `organelle` `osmosis` `regeneration` `signal-receptor` `stem-cell` `ubiquitin-proteasome-system`
- chemistry: `hydrogen-bond` `isotope` `isotopic-fingerprint`
- genetics: `chromosome` `dna-methylation` `enhancer` `horizontal-gene-transfer` `hox-genes` `meiosis` `rna-interference` `transposable-element`
- neuroscience: `action-potential`

- No other subject has been told botany's own concept ids yet. Agriculture, biology and genetics will need them.

## Next steps, in order

1. Read [docs/subject-guide.md](../docs/subject-guide.md) and [CONTRIBUTING.md](../CONTRIBUTING.md). They win over this page.
2. Make the 140 source records from the table and the list above. Run `python3 sources/build.py check`.
3. Write a small script that turns the plan into `curriculum/botany/map.yaml` (`complete: true`) and 45 unit files. Run
   `uv run nemwer check botany` and mend what it finds.
4. Give the sheet `uv run nemwer sheet botany map` to a reader who hasn't seen the plan. Record the answers, change
   everything in one go.
5. Open the map as its own pull request, with the records. Ids can't change once it is merged.
6. Write the lessons unit by unit, starting with `what-plants-need`. Open the source of every claim first. Each lesson
   needs three independent readers and a citation check.
7. Delete `handoff/botany/` when the map is merged.

## Traps

- Some sites refuse plain downloads: Oxford Academic, Annual Reviews, Royal Society, Science, APHIS, NPS and Yale
  Scientific. The open copies at PubMed Central, Europe PMC and Crossref can be read.
- Don't use the current OpenStax editions, nor CK-12. The Annual Reviews volumes of 2026 may only be cited.
- Never mix a CC BY-SA source with a NonCommercial one in a lesson.
- Thirteen pages of the Bellairs book show no licence, and some pictures in Briggs are NonCommercial.
- Lessons explain how things work. They give no doses, no advice and no step-by-step experiments, also in the units on
  plant poisons and diseases.
