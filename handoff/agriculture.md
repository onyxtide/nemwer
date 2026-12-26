# Handoff: agriculture

State on 23 December 2026. **Agriculture was never started.** There is no curriculum map, no draft, no lesson, no new source record and no chosen animal, neither on a branch nor anywhere else. The agent for this subject never got its turn, so this page was written for it from the source catalogue and from the maps of the other subjects.

## What is ready

All of this was made for every subject at once and is in `main`.

| Where | What it holds |
| --- | --- |
| [`sources/subjects/agriculture.md`](../sources/subjects/agriculture.md) | 16 books, courses and databases for CC BY-SA lessons, 5 for NonCommercial lessons, the gaps, and nine work packages |
| [`sources/papers/agriculture.csv`](../sources/papers/agriculture.csv) | 414 papers with an open licence, 45 of them short explainers for young readers |
| [`curriculum/subjects.yaml`](../curriculum/subjects.yaml) | The entry: "The science of soils, crops, farm animals and food." |
| [`docs/subject-guide.md`](../docs/subject-guide.md) | How to get from here to finished lessons |

## Unfinished or unchecked

- **Everything of the subject itself**: the map, its independent reader, and all lessons.
- **Food science has no open textbook.** It rests on about 80 review papers, which you find in the list under the branch "Food Science".
- **General crop science is thin.** Breeding is well covered.
- **The papers were picked by title, journal and citations.** Nobody has read them in full.
- For `hawaii-human-nutrition` it isn't clear whether an AI may use it, because it holds older OpenStax text. Read the [rules for older OpenStax copies](../sources/README.md#older-openstax-copies) first.

## Agreements with other subjects

Agriculture has made none of its own.

**The others leave these to agriculture:** soil and farming (botany), the breeding of crops and farm animals (botany, biology, genetics), and farm animals (zoology).

**Agriculture leaves these to others:** how plants work (botany), animals in the wild (zoology), human diet and health (medicine), and genetics itself (genetics).

**Link to these ideas instead of teaching them again.** Each id was looked up on 23 December in the map or draft that its subject had pushed. None of them was merged, so look again before you use one. Botany's map is still plain text, so its ids can change most easily.

| Work package | Already taught by |
| --- | --- |
| 1 Soil and water | `botany/minerals-from-soil`, `botany/water-for-plants`, `botany/helpers-at-the-roots`, `botany/root-nodules`, `botany/arbuscular-mycorrhiza`, `ecology/nitrogen-cycle`, `ecology/carbon-cycle`, `ecology/decomposer`, `biochemistry/nitrogen-fixation`, `chemistry/ph-scale`, `chemistry/buffer`, `chemistry/silicates`, `cell-biology/osmosis` |
| 2 Crops and breeding | `botany/taming-plants`, `botany/drought-response`, `botany/leaf-to-yield`, `botany/carbon-pumps-for-crops`, `botany/nitrogen-fixing-cereals`, `biology/artificial-selection`, `biochemistry/photorespiration`, `biochemistry/feeding-rubisco`, `genetics/heritability`, `genetics/response-to-selection`, `genetics/polygenic-trait`, `genetics/polygenic-score`, `genetics/inbreeding`, `genetics/polyploidy`, `genetics/genetic-marker`, `genetics/crispr-cas9`, `genetics/transgenic-organism` |
| 3 Seeds | `botany/seed-parts`, `botany/germination`, `botany/seeds-that-wait`, `botany/gardens-and-seed-banks`, `biology/dormancy` |
| 4 Farm animals | `microbiology-and-immunology/methane-cycle`, `microbiology-and-immunology/microbiome`, `biochemistry/making-methane`, `microbiology-and-immunology/antibiotic-resistance` |
| 5 Pests and diseases | `botany/pattern-triggered-immunity`, `botany/effector-triggered-immunity`, `botany/durable-resistance`, `botany/soils-that-protect`, `microbiology-and-immunology/fungus`, `chemistry/persistence`, `ecology/biomagnification` |
| 6 Food science | `biochemistry/fermentation`, `biochemistry/starch-and-glycogen`, `biochemistry/denaturation`, `biochemistry/vitamins` |
| 7 Forests and land | `ecology/primary-production`, `ecology/ecological-restoration`, `ecology/climate-carbon-feedback` |
| 8 Farming, climate and people | `chemistry/haber-bosch-process`, `ecology/eutrophication`, `chemistry/water-treatment` |
| 9 Measuring and mapping | `biology/experimental-design`, `mathematics/randomised-experiments`, `mathematics/analysis-of-variance`, `mathematics/linear-regression`, `mathematics/sampling` |

**Animals.** Agriculture has chosen none, and many farm animals are gone: cow, sheep, pig, hen, goat, turkey, goose, duck, donkey, alpaca, llama, yak, water buffalo and merino sheep all belong to another subject. The table of first animals in [design/figures.md](../design/figures.md) gives the **honeybee** to agriculture, but mathematics uses it now. Compare with [animals.md](animals.md) before you choose, and correct that table when you do.

## Next steps, in order

1. Read [the subject guide](../docs/subject-guide.md), [the format](../docs/format.md) and [CONTRIBUTING.md](../CONTRIBUTING.md). They win over everything here.
2. Settle the border with botany. Its draft has one lesson-sized idea on how plants were tamed and several on yield, and expects everything else about crops to be here.
3. List the concepts for all four levels, starting from the contents of the books under "Start here" in the catalogue. Anderson (soil), Pawlisch (farm animals), Reynolds (wheat) and Dadlani (seeds) carry most of it.
4. Group them into units. Choose an animal for each that no other subject has, with a source for its story.
5. Write `curriculum/agriculture/map.yaml` with `complete: true` and one file for each unit. Run `uv run nemwer check agriculture`.
6. Give the map to an independent reader, record the form, repair, and open a pull request with the map alone.
7. Write the lessons unit by unit, with one pull request for each unit.

## Traps

- `fehr-plant-breeding-methods`, `suza-crop-genetics`, `csss-digging-into-canadian-soils` and `michaels-science-plants` are NonCommercial. A lesson can't adapt one of them together with a CC BY-SA source such as Lawson, Moore, Kane or Starling. The Open Textbook Library lists Fehr's book wrongly as CC BY-SA.
- Leave out pages 6.10 to 6.12 of Pawlisch, which show no licence, and the title, information, glossary and author pages of Lawson, which say NonCommercial.
- In the Canadian soil book, single items carry other licences. Check each one you use.
- Teach the science of food, not diet advice. For pesticides, explain how they work and what they do to the land, without instructions for use.
