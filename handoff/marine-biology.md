# Handoff: marine biology

State on 2026-12-23. Work stopped here on request, in the middle of writing the curriculum map.
**There is no map and no lesson in `curriculum/` or `lessons/` yet.** What exists is the sources, a plan for all 29 units and a draft of the first ten.

## Done

- **122 new source records** in `sources/records/`, each with its licence. Every one of them is meant for the map: 31 back the 29 animal stories, the rest the concepts.
  `python3 sources/build.py check` finds nothing wrong. `python3 sources/build.py retractions` found none of the papers retracted or in doubt.
- **The plan**: 29 units, about 160 concepts, from "What would you pass on the way down to the deepest sea floor?" to "What do marine biologists still argue about?". All four levels are covered.
- **An animal for each unit**, with the source of its story and the place in it. The stories of the sea otter and the killer whale still need their final wording.
- **Units 1 to 10 as a draft**: summaries, concepts, lessons, goals and checkpoints.

| File | What it holds |
|---|---|
| [marine-biology/map-units-01-10.txt](marine-biology/map-units-01-10.txt) | Draft of units 1 to 10, in a short notation explained at its top |
| [marine-biology/map-units-11-29.md](marine-biology/map-units-11-29.md) | Plan of units 11 to 29: animals, concepts, needs, lessons, sources, and the summaries written so far |
| [marine-biology/facts.md](marine-biology/facts.md) | Facts read at their source, and explainers worth opening for each unit |
| [marine-biology/links-to-other-subjects.md](marine-biology/links-to-other-subjects.md) | Concepts of other subjects to link to |
| [marine-biology/check_draft.py](marine-biology/check_draft.py) | Checks the draft against the word limits and the source records |

## Unfinished or unchecked

- Units 11 to 17 lack unit summaries, lesson goals and checkpoints. Units 18 to 29 also lack most concept summaries.
- No independent reader has seen any of it. No `nemwer check marine-biology` has run, because there is no map file.
- Most papers were read as abstracts only. The stories rest on the place named beside them. Before a lesson leans on a paper, open the paper.
- In the draft of units 1 to 10:
  - four summaries are over 25 words: `ocean-zones`, `phytoplankton`, `marine-food-web`, `salt-and-water-balance`
  - `blue-carbon` says that it cannot do much to slow climate change. That comes from a review without a record yet, "Coastal Wetlands in the Anthropocene" (10.1146/annurev-environ-121922-041109, CC BY 4.0, listed in `sources/papers/marine-biology.csv`). Add the record and look up the passage, or drop the claim.
  - the goal of `a-city-built-by-animals` says that reefs can be seen from space and that polyps are as small as a fingernail. Neither has a source yet.
  - the hammerhead story says it "can turn sharply on the spot". The abstract says only that it turns more sharply than the other shark.
  - the Weddell seal story says "in the 1960s". The paper is from 1966, but check when the dives were observed.
- Still without a source: the number of microbes in a drop of sea water, numbers on what viruses do at sea, seaweeds taking up food over their whole surface, and myoglobin in divers.
- Some claims are contested, and the text has to say so: medium disturbance and diversity, fish that lose their sense of smell in acid water, the cause of sea star wasting (2025), killer whales as two species (a proposal of 2024), and warm fish swimming faster.

## Agreed with other subjects

- Biology links to `marine-biology/keystone-species` and `marine-biology/trophic-cascade`. **Keep exactly these ids, both at level core.**
- Marine biology teaches the animal groups of the sea, how a fish's body works, diving mammals, life at vents, coral partners, the microbial loop, the biological pump, acidification, sustainable yield, tracking and environmental DNA, and currents, tides and waves as living things meet them.
- Biology keeps general ecology, such as niches, succession, logistic growth and the energy pyramid. Zoology has the animals on land. Physics leaves the tides to space science.
- No two units of the platform may share an animal. Ours are the 29 named in the plan. Biochemistry has the sperm whale, chemistry gave us the cleaner wrasse. The clownfish and the leafy seadragon are free again.

## Next steps, in order

1. Read [docs/subject-guide.md](../docs/subject-guide.md) and [docs/format.md](../docs/format.md). They win over everything here.
2. Settle the open points of units 1 to 10 listed above.
3. Write the missing summaries, goals and checkpoints of units 11 to 29.
4. Turn both files into `curriculum/marine-biology/map.yaml` and one file for each unit, with `complete: true`. `curriculum/quantum-mechanics/first-look.yaml` shows the style. A small script saves typing, because the notation of the draft has every field.
5. Run `uv run nemwer check marine-biology`. Compare the links to other subjects with the maps merged by then.
6. Make the review sheet with `uv run nemwer sheet marine-biology map`, give it to readers who have not seen the work, fix what they find and record it. The writer never fills in a sheet.
7. Open the map as a pull request of its own. Ids never change once it is merged.
8. Then write the lessons, one unit for each pull request, starting with `a-world-of-water`.

## Traps

- `LicenseRef-none-shown` and `cite-only` records may be cited but not adapted: write in your own words and copy nothing. Five sources are non-commercial: the records whose ids begin with `zanga`, `corbett`, `stewart`, `katija` and `amemiya`. A lesson that adapts one becomes CC BY-NC-SA, and it can't also adapt a CC BY-SA source such as Dormann's notes.
- `goldbogen-blue-whale-lunge-feeding` and `hussey-rescaling-trophic-structure` each have a published correction.
- The sardine paper is in a whole volume of CalCOFI Reports, so the record links to the volume and names the pages.
- Crossref answers with error 429 when it is asked too fast. Wait a few seconds between requests.
- When PubMed doesn't show the licence of a paper, Europe PMC often does.
- `python3 sources/build.py check` reports pages that are older than the data. They are rebuilt after merging, so leave them.
- The downloaded texts of the sources were not kept. The records link to all of them.
