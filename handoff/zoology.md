# Handoff: zoology

State on 23 December 2026. **Zoology was never started.** There is no map, no lesson, no new source record and no chosen animal, neither on a branch nor in a draft. The subject was still waiting for its turn when the project was wrapped up. This page is all that its pull request holds. It collects what the next author needs to begin.

## What is there

On `main`, from the time when the sources of all subjects were catalogued:

- [`sources/subjects/zoology.md`](../sources/subjects/zoology.md): 19 books, courses and databases, 23 papers to begin with, the known gaps, and seven suggested work packages.
- [`sources/papers/zoology.csv`](../sources/papers/zoology.csv): 450 papers with a confirmed open licence. 95 of them are short explainers for young readers.

On the branches of other subjects, not merged when this was written:

- 152 new source records, counted on 23 December, that name `zoology` among their subjects. Many of them belong to stories about animals. After merging, `grep -l zoology sources/records/*.yaml` lists them.
- 23 papers that [botany](https://github.com/onyxtide/nemwer/pull/15) tagged with `zoology` in its list, `handoff/botany/sources-to-record.csv`. They have no records yet.

## Not done, and not checked

- The whole map and every lesson.
- The 23 papers to begin with were picked by title, journal and number of citations. Nobody has read them in full.
- The seven work packages are older than the maps of the other subjects. Several overlap with them now, as the next section shows.
- **Invertebrates are the biggest gap.** They have no open textbook of their own. The fullest open account is chapter 28 of `openstax-general-biology-older`, and it isn't clear whether OpenStax's condition on AI reaches that copy. The [rules for older OpenStax copies](../sources/README.md#older-openstax-copies) apply to it and to four more books of this subject. Kimball and the reviews of insects, spiders and echinoderms are the way round it.

## Agreements with other subjects

Nobody agreed anything with zoology itself, because it had no author. These points come from the pages of the others.

**The border.** [Biology](https://github.com/onyxtide/nemwer/pull/11) and [marine biology](https://github.com/onyxtide/nemwer/pull/21) both leave the animals on land to zoology. The catalogue gives animals of the sea to marine biology, the human body to medicine, farm animals to agriculture, and evolution in general to biology.

**Biology already has these concepts.** Link to them instead of teaching them again.

| Work package of zoology | Concepts in the map of biology |
| --- | --- |
| 1. How animals began | `multicellularity`, `origin-of-multicellularity`, `cambrian-explosion`, `life-on-land` |
| 4. How animal bodies work | `homeostasis`, `exchange-surfaces`, `body-temperature`, `allometric-growth`, `metabolic-scaling` |
| 5. Behaviour and communication | `honest-signal`, `sexual-selection`, `kin-selection`, `reciprocity`, `eusociality`, `family-conflict`, `mimicry`, `hawk-dove-game` |
| 6. Comparing species | The core of it: `phylogenetic-non-independence`, `independent-contrasts`, `brownian-trait-evolution`, `ancestral-state-reconstruction`, `birth-death-model`, `tempo-of-evolution` |
| 7. Tracking and protecting animals | `threats-to-species`, `extinction-rate-today`, `small-population-trap`, `habitat-fragmentation`, `protected-areas`, `ecological-restoration` |

**Marine biology plans** `sponges`, `stinging-animals`, `molluscs`, `crustaceans`, `echinoderms`, `kinds-of-fish`, `gills`, `seabirds`, `echolocation`, `magnetic-navigation`, `tracking-animals`, `counting-animals` and `environmental-dna`. Its map is a draft, so these ids can still change.

**Others.** Neuroscience plans nerve cells, the senses, body clocks, sleep and learning. [Biophysics](https://github.com/onyxtide/nemwer/pull/12) has `muscle-contraction` and `flapping-flight` in its draft, and [genetics](https://github.com/onyxtide/nemwer/pull/7) has `hox-genes` in its map.

**Animals.** No two units of any subject may share an animal, and the check only sees merged maps. Seventeen subjects have already picked about 700 between them, so compare with their maps and handoff pages first. Zoology has picked none.

**The platypus is promised twice.** Biology uses it in the unit `who-is-related-to-whom`, with a story and a source. The table of first animals in the [design](https://github.com/onyxtide/nemwer/pull/5), `design/figures.md`, gives it to zoology. The easiest way out is another animal for zoology and a correction of that table.

## What seems to be left for zoology

This is one reading of the lists above, and nobody has agreed to it:

- the groups of animals on land and in fresh water, and how they are related
- how animal bodies are built and how they work, compared side by side
- growth and metamorphosis
- behaviour, beyond the points in the table
- parasites as animals

## Next steps, in order

1. Read [the subject guide](../docs/subject-guide.md) and [the format](../docs/format.md). They win over everything here.
2. Settle the border with biology and marine biology, best after their maps are merged, because ids never change from then on.
3. List the concepts, starting from the contents of two or three books. Hilliard, Lawson and Kimball come first in the catalogue.
4. Group them into units. Choose an animal for each unit that no other subject has, with a source for its story.
5. Write `curriculum/zoology/map.yaml` with `complete: true` and one file for each unit, then run `uv run nemwer check zoology`.
6. Give the map to an independent reader, record the form, repair what it finds, and open a pull request with the map alone.
7. Write the lessons unit by unit, with one pull request for each unit.

## Traps

- `lawson-anatomy-physiology-animals` is CC BY-SA. `gardner-concepts-animal-parasitology`, the most complete open text on parasites, and `faucci-concepts-zoology` are NonCommercial. A lesson can't adapt both kinds.
- Pictures often have another licence than the text around them. That holds for Hilliard's book and for the World Register of Marine Species.
- A colour for drawings of white animals, such as a polar bear, is written but not in `main`. Until it is, `nemwer check` refuses it. Draw an outline and put the word beside it.
