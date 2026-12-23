# Handoff: biology

State on 2026-12-23. The branch is `claude/project-thread-w0egbj`. It adds the whole map of biology and its source records. No lesson has been written yet, and no independent reader has judged the map.

How maps and lessons are made is in [docs/subject-guide.md](../docs/subject-guide.md). This page says only what is particular to biology.

## Done

- **The map**, in `curriculum/biology/`: 45 units (9 foundations, 18 core, 12 advanced, 6 expert) with 249 concepts, 138 lessons and 45 checkpoints. `map.yaml` holds the order and says `complete: true`.
- **An animal with a true story for each unit.** While writing, I compared each story with its source.
- **46 new source records** in `sources/records/`, all for those stories.
- **Checks on the committed state:** `uv run nemwer check biology` finds no errors. It gives 120 `map/waiting` warnings, all for concepts of other subjects whose maps are not merged, and one review to do. `python3 sources/build.py check` finds nothing wrong.

## Not done, or not checked

- **The independent reading of the map.** On 2026-12-23 seven readers were started, and a usage limit stopped all of them before they filled in a form. There are no verdicts, so there is no `curriculum/biology/review.yaml`. Until there is one, the check of the pull request fails, because it runs with `--require reviewed`.
- **All 138 lessons and 45 checkpoints.** There are no drafts of them.
- **The 3D animals.** The map only names them.
- **Not run on this branch:** `uv run pytest` (no tool was changed) and `uv run nemwer online` (links and retractions).
- **Points a reader should look at closely:**
  - `lystrosaurus`: “Few of them lived long, so it helped that they could probably breed young” rests on the abstract of the paper.
  - `tardigrade`, `komodo-dragon`, `hippopotamus`, `vampire-bat`, `pied-flycatcher` and `cicada`: my notes name the abstract as what I read.
  - `griffin-history-human-land-use`: the pages are from the PDF, but I could not confirm the year 2004 anywhere else.
  - `born-stop-fooling-yourself-diagnosing`: publisher and PubMed Central name different licences. The record has the stricter one, CC BY-NC-SA.

## Next steps, in order

1. **Have the map read.** Make the sheet, and give it to a fresh reader who sees nothing else, above all not this folder:

   ```sh
   mkdir -p build/sheets/biology
   uv run nemwer sheet biology map > build/sheets/biology/map.md
   python3 handoff/biology/tools/split_map.py build/sheets/biology/map.md build/sheets/biology 6
   ```

   The last line is optional, because the sheet is long. It makes six parts with seven or eight units each, and `map-whole.md` for the map as a whole. Each part has its own form.
2. **Record every form before you change the map**, because a form with an old seal is refused: `uv run nemwer record biology build/sheets/biology/map-1.yaml --by ai`, and so on. Parts can be recorded one after the other.
3. **Change what is marked `fix`, all at once.** Then make a new sheet, which asks only for what changed, and give it to a new reader. Go on until `uv run nemwer check biology --require reviewed` finds nothing.
4. **Merge the map.** Concept, lesson and unit ids can't change after that. Then run `python3 sources/build.py` on main, because it reports two generated pages that are older than the data.
5. **Write the lessons, one unit for each pull request.** The first unit is `what-is-alive`, with the lessons `is-it-alive`, `from-cell-to-forest`, `what-keeps-life-going` and `life-on-pause`, and then `what-is-alive-checkpoint`. The pattern to follow is `lessons/quantum-mechanics/the-cat-in-the-box`.

## Agreements with other subjects

These were made between the authors of the maps. They hold as long as nobody changes them.

- **Biology teaches** what is alive, natural selection, speciation, family trees of species, the history and origin of life, microbes, viruses and fungi in themselves, the embryo as a whole, immunity, general ecology, conservation, population models and evolutionary games.
- **Others teach**, and biology links to them:
  - genetics: genes, mutation, meiosis, drift, gene flow, Hardy-Weinberg, the coalescent, Hox genes, horizontal gene transfer, CRISPR
  - cell biology: the cell and its parts, endosymbiosis, mitosis, phagocytosis, morphogens, telomeres, senescence, the minimal cell
  - marine biology: `keystone-species`, `chemosynthesis` at vents, `coral-partners`, `biological-pump`, `environmental-dna`
  - mathematics: all statistics as such, and the equations behind the models. Biology teaches how to design a study.
  - biophysics: `diffusion`. Physics: `radiometric-dating`. Chemistry: redox, free energy, surfactants.
  - neuroscience: body clocks and sleep. Zoology: animals on land. Agriculture: breeding of crops and farm animals. Medicine: diseases in people.
- **Needs that point to other maps** are only `chemistry/oxidation-and-reduction` and, in mathematics, `differential-equation`, `eigenvalues`, `logarithmic-scales` and `matrices`. All other links are `related`.
- **Ids that changed after the other authors saw the first list:** `allometry` is now `allometric-growth`, and `lotka-volterra-model` is now `predator-prey-model`. `statistical-power` is taught by mathematics, and biology has `sample-size` instead. The genetics map in pull request 7 uses 15 ids of biology, and all of them exist.
- **No two units of any subject may share an animal.** The check sees only merged maps. The 45 animals of biology are the `model` in each unit file. The beaver was given to mathematics.

## Working files

They are in [handoff/biology/](biology/). None of them is needed to go on, and the folder can go once the map is merged.

- `map-generator/`: the scripts that wrote the map. `python3 run.py` in that folder writes the committed files again, exactly. It overwrites everything in `curriculum/biology/` but `review.yaml`, so stop using it as soon as you edit a unit file by hand.
- `notes/animal-stories.md`: what each source says about its animal, with some candidates that were not used. The licences in the records count, not those in the notes.
- `tools/split_map.py`: splits the sheet of a map among several readers.
- `tools/`, the rest: small scripts to find and read sources (`epmc.py`, `pmc.py`, `web.py`, `cr.py`, `crshow.py`, `toc.py`, `show.py`) and the one that wrote the records (`records.py`, needs the Crossref answers that `cr.py` fetches). Downloads go to `build/`, which is not committed.

## Traps

- Europe PMC's full text answered with error 500. `pmc.py` therefore reads PubMed Central directly.
- PeerJ, Oxford University Press, eNeuro, PNAS, the Royal Society, JSTOR and the US Fish and Wildlife Service refused `curl`. PubMed Central often has the same paper.
- The title of the concept `homology` is “Homologous traits”, because mathematics has a “Homology” too.
- Some source records are marked `cite-only` or `adapt-nc`. Look at `use` before you take over wording, and never mix NonCommercial and CC BY-SA sources in one lesson.
