# Handoff: biology

**Changed on 26 December 2026.** Mario moved 19 units out of biology: 11 to [ecology](ecology.md) and 8 to [microbiology and immunology](microbiology-and-immunology.md). Biology keeps 26 units with 143 concepts, 81 lessons and 26 checkpoints. What this page says below about the other 19 units is still true, but their files are now in `curriculum/ecology/` and `curriculum/microbiology-and-immunology/`.

- The units that stayed still link to moved ideas by the old names, such as `food-web` in place of `ecology/food-web`. That works through `aliases`, and it keeps their reviews valid. Write the new address when a unit changes anyway.
- `handoff/biology/map-generator/` knows nothing of the move. Never run it again.
- A new reader of the whole map missed how new and complex parts arise, so three ideas were added the same day: `small-useful-steps` and `exaptation` in `genes-that-shape-bodies`, with the lesson `half-an-eye`, and `cost-of-sex` in `arms-races`. They name no source yet, because these pages aren't in the catalogue. What was opened to write them:
  - Nilsson 2013, *Eye evolution and its functional basis*, https://doi.org/10.1017/S0952523813000035 (CC BY-NC-SA 3.0): the four steps from telling light from dark to a sharp picture, in the abstract.
  - Thanukos 2009, *How the Adaptation Got its Start*, https://doi.org/10.1007/s12052-009-0170-z (CC BY 2.0 at Crossref): dinosaurs with feathers that couldn't fly, under "What is Exaptation?".
  - Roze 2012, *Disentangling the Benefits of Sex*, https://doi.org/10.1371/journal.pbio.1001321 (CC BY 4.0 at Crossref): the twofold cost of males, in Box 1.

State on 2026-12-24. The branch is `claude/project-thread-w0egbj` (pull request 11). It holds the whole map of biology, its first independent reading (`d22599f`), repairs for all 26 flagged units (`0df4533`), two newly approved topics and a plain-language pass (`4f22e33`), a second independent reading (`e429636`: 27 `ok`, 1 `fix` on `communities`), a surgical fix for `trophic-cascade` (`638ad51`), a blind 1-unit re-read of `communities` (`1fac652`: 0 `ok`, 1 `fix` on `succession`), a surgical polish for `succession`, `ecosystem-engineer` and `species-diversity` in `communities`, and its source records. No lesson has been written yet. A fresh independent reader still needs to re-read `communities` (1 unit).

How maps and lessons are made is in [docs/subject-guide.md](../docs/subject-guide.md). This page says only what is particular to biology.

## Done

- **The map**, in `curriculum/biology/`: 45 units (9 foundations, 18 core, 12 advanced, 6 expert) with 253 concepts, 140 lessons and 45 checkpoints. `map.yaml` holds the order and says `complete: true`.
- **An animal with a true story for each unit.** Each primary source was opened and checked during authoring and again during the independent readings.
- **46 new source records** in `sources/records/`, all for those stories.
- **First independent map reading (`d22599f`).** Judged all 46 parts (45 units plus `map`): 20 `ok` (19 units plus `map`), 26 `fix`, 0 `not-opened`.
- **Repair pass (`0df4533`).** Repaired all 26 flagged units and their citations/links.
- **2026-12-24 pass (`author-biology-3`, `4f22e33`, Findings 6 and 10):**
  - **Added 2 topics approved by Mario:**
    1. **Keystone species and trophic cascades** in `communities.yaml` (`keystone-species`, `trophic-cascade`, new lesson `ripples-in-the-web`), grounded in opened `wilson-conservation-biology-sub-saharan-africa` (Chapter 4, Section 4.2.1 and Figure 4.2, CC BY 4.0) and `usfs-gopher-tortoise-burrow` (`cite-only`). Updated `ecosystem-engineer` `related` from `marine-biology/keystone-species` to `keystone-species`. Left `who-eats-whom.yaml` untouched to preserve its `ok` seal (its `related: [marine-biology/keystone-species]` can be updated later).
    2. **Epidemic spread (`R0` and herd immunity)** in `population-models.yaml` (`sir-model`, `herd-immunity`, new lesson `how-infections-spread`), strictly covering population ecology and mathematics (no medical advice, doses or treatment recommendations), grounded in opened `best-introducing-mathematical-biology` (Chapters 4 and 5, CC BY 4.0) and `chasnov-mathematical-biology` (Sections 4.3 and 4.4, CC BY 3.0).
  - **Delegated to Bioinformatics:** model-based / statistical phylogenetics (between `reading-the-tree` and `limits-of-trees`) is explicitly delegated to bioinformatics and was not added to biology.
  - **Plain-language pass (Finding 6):** rewrote stiff or dense wording across all 26 units repaired in `0df4533` (including `evolution-on-a-tree`'s question: "How do you compare cousins without counting the same story twice?") into warm, short everyday British-English sentences while preserving every scientific accuracy qualifier demanded by the first reader (`<= 25` words per concept summary, `<= 40` words per animal story).
- **Merged latest `origin/main` cleanly** (PRs 31–35).
- **Second independent map reading (`reader-biology-3`, `e429636`).** Re-read all 28 changed parts (27 units plus `map`): 27 `ok` (26 units plus `map`), 1 `fix` (`communities` / `trophic-cascade`), 0 `not-opened`, 0 safety issues. All 27 animal stories were verified directly from primary texts. All 44 other units and `map` now hold valid `ok` seals.
- **Surgical 1-unit fix (`author-biology-4`, `638ad51`).** Fixed the single `fix` item in `curriculum/biology/communities.yaml` (`trophic-cascade`) after checking opened `wilson-conservation-biology-sub-saharan-africa` (Biology LibreTexts Sec. 4.2, CC BY 4.0), `batt-changes-ecosystem-resilience-detected` (PMC3808621, `cite-only`), and Heath et al. 2014 (PMC4237542, `10.1111/ele.12200`, CC BY — Introduction and "Brief Synopsis of Cascade Processes", covering both top-down and bottom-up cascades; not catalogued in `sources/records/`):
  - Broadened `trophic-cascade` `summary` so it does not restrict cascades to keystone species: `"A shift at one feeding level can ripple up or down a food web. Fewer top hunters can mean more grazers and fewer plants."` (24 words).
  - Changed `trophic-cascade` `needs` from `[keystone-species, predator-prey-cycles]` to `[food-web, predator-prey-cycles]`, added `related: [keystone-species]`, and added `batt-changes-ecosystem-resilience-detected` alongside `wilson-conservation-biology-sub-saharan-africa` in `sources`.
  - Aligned Lesson 3 (`ripples-in-the-web`) `goal`: `"Trace how losing a key species or shifting a feeding level can ripple across a food web."`
- **Blind 1-unit re-reading (`reader-biology-4`, `1fac652`).** Re-read `communities` (`0 ok, 1 fix`): verified the gopher tortoise story against the opened USFS page and found `trophic-cascade` accurate, with a single blocking `fix` on `succession` (facilitation-only wording and omitting secondary succession on disturbed/burnt ground) plus minor wording notes on `ecosystem-engineer` and `species-diversity`.
- **Surgical 1-unit polish (`author-biology-5`).** Fixed `succession` and tightened `ecosystem-engineer` and `species-diversity` in `curriculum/biology/communities.yaml` (leaving `trophic-cascade`, `keystone-species`, `disturbance`, `invasive-species`, animal story, `needs`/`related`, lessons and concept order untouched) after checking opened sources:
  - `succession` (23 words): `"How a community changes over time on bare or disturbed ground. Early colonists often give way to other species, though the path varies."` Verified against opened `kimball-biology` (`biology-pages.info/S/Succession.html`, CC BY 3.0 — primary and secondary succession) and Zipperer 2011 (`research.fs.usda.gov/treesearch/39205`, public domain — variable trajectories, non-guaranteed endpoints, Connell & Slatyer 1977 facilitation/tolerance/inhibition); also cross-checked scientific consensus in Gettysburg College *Ecology for All* Sec. 18.4 (CC BY-NC-SA, verification only, not adapted).
  - `ecosystem-engineer` (22 words): `"A species that builds or changes a habitat, like corals, trees or beavers with dams. This shapes who else can live there."` Verified against opened `wilson-conservation-biology-sub-saharan-africa` (Biology LibreTexts Sec. 4.2, CC BY 4.0) and Jones, Lawton & Shachak 1994 (*Oikos* 69: 373–386, Cary Institute reprint PDF — autogenic engineers such as corals and trees, allogenic engineers such as beavers with dams; not catalogued in `sources/records/`).
  - `species-diversity` (24 words): `"It combines how many species there are and how evenly they are mixed. Ten equally common tree species beat one common and nine rare."` Verified against opened Bynum (*Biodiversity*, Biology LibreTexts Ch. 6, CC BY 3.0 — richness, evenness, Shannon index; note `fieberg-statistics-ecologists` remains on `sources` untouched for this surgical pass, though its online edition `statistics4ecologists-v3.netlify.app` focuses on regression/mixed/Bayesian models rather than species diversity — consider adding a dedicated source before writing the lesson).
- **Checks on the current state:** `PYTHONPATH=tools /home/antigravity/onyxtide/nemwer/.venv/bin/python -m nemwer.cli check biology` finds no errors and no `style/long` warnings. It gives 123 `map/waiting` warnings (all for concepts of other subjects whose maps are not merged) and 1 `review/map` todo listing only `communities`. `python3 sources/build.py check` finds nothing wrong (`786 records, 21 subjects, 12,481 lines in the paper lists`, 2 generated pages older than the data).

## Audit trail (Finding 11)

- `author-biology` (initial map & source records): `454f38459b4e35d0099ba28630594f99`
- `reader-biology` (first independent map review, `d22599f`): `1cf2b163ee649aebfc9997d5bfc3b9a0`
- `bio-reader-2` (first-round reader helper): `5af8272d2b1395f5a82f176df4e3fe7e`
- `author-biology-2` (26-unit repair pass, `0df4533`): `a8c3a2de9d120e2054dcda40ebde9a53`
- `author-biology-3` (2 new topics, plain-language pass, handoff update, `4f22e33`): `972c5d5aa50e43b3c82dac6c1a2c60a0`
- `reader-biology-3` (second independent map review, `e429636`, 27 `ok` / 1 `fix` on `communities`): `a2b4c5604a346b30adc6bb7c1486e844`
- `author-biology-4` (surgical `trophic-cascade` fix in `communities` and handoff update, `638ad51`): `ffed1b52c6c8ac01c7d6be27122273b0`
- `reader-biology-4` (blind 1-unit re-review of `communities`, `1fac652`, 0 `ok` / 1 `fix` on `succession`): `d39a01d2f2e9dfd73b98bad0536d4060`
- `author-biology-5` (surgical polish of `succession`, `ecosystem-engineer` and `species-diversity` in `communities` and handoff update): `5dfab7bf037bc196cf288af1867fa246`

## Not done, or not checked

- **Fresh independent re-reading of `communities` (1 unit only).** The other 44 units and `map` keep their `ok` seals (18 units from `d22599f`; 26 units plus `map` from `e429636`). Until the fresh reader records an `ok` verdict for `communities`, `nemwer check biology --require reviewed` fails.
- **15 concepts still have empty `sources`** (add catalogued sources before writing their lessons, per Finding 12): `how-biologists-know/scientific-theory`, `our-own-branch/origin-of-our-species`, `our-own-branch/ancient-mixing`, `rules-of-size/allometric-growth`, `rules-of-size/scaling-from-networks`, `rules-of-size/metabolic-theory-of-ecology`, `arms-races/geographic-mosaic`, `why-so-many-species/neutral-biodiversity-theory`, `warming-world/climate-carbon-feedback`, `what-selection-acts-on/major-transitions`, `would-it-happen-again/historical-contingency`, `would-it-happen-again/fitness-landscape`, `limits-of-trees/long-branch-attraction`, `tipping-points/ecological-network`, `on-the-border-of-life/giant-virus`.
- **All 140 lessons and 45 checkpoints.** There are no drafts of them.
- **The 3D animals.** The map only names them.
- **Pre-reader checks done earlier on 2026-12-23:** repaired `cell-biology/anchoring-junction` in `what-selection-acts-on`; verified `lystrosaurus`, `hippopotamus`, `vampire-bat`, `cicada`, `komodo-dragon`, `tardigrade`, `pied-flycatcher`, `griffin-history-human-land-use` (p. 85), `born-stop-fooling-yourself-diagnosing` (CC BY 4.0 on eNeuro PDF and policy), and `gopher-tortoise` exact headings. `python3 sources/build.py retractions` found zero retracted papers and all 37 biology DOIs matched Crossref. `uv run nemwer online --since origin/main` hits the known 403 warning on `usfs-gopher-tortoise-burrow` (`handoff/lesson-format.md`).
- **Not run in the 2026-12-24 passes:** `uv run pytest` (no tool was changed) and `uv run nemwer online --since origin/main` (no new source records were added).

## Next steps, in order

1. **Have `communities` (1 unit) read by a fresh independent reader** who sees only the generated sheet (not this folder or `curriculum/biology/`):

   ```sh
   mkdir -p build/sheets/biology
   uv run nemwer sheet biology map > build/sheets/biology/map.md
   ```

   Record the returned form with `uv run nemwer record biology build/sheets/biology/map.yaml --by ai`. Never hand-edit `curriculum/biology/review.yaml`.
2. **Verify `nemwer check biology --require reviewed` passes with zero errors** (and zero remaining `fix` items).
3. **Merge the map.** Concept, lesson and unit ids can't change after that. Then run `python3 sources/build.py` on `main`, because it reports two generated pages that are older than the data.
4. **Write the lessons, one unit for each pull request.** The first unit is `what-is-alive`, with the lessons `is-it-alive`, `from-cell-to-forest`, `what-keeps-life-going` and `life-on-pause`, and then `what-is-alive-checkpoint`. The pattern to follow is `lessons/quantum-mechanics/the-cat-in-the-box`.

## Agreements with other subjects

These were made between the authors of the maps. They hold as long as nobody changes them.

- **Biology teaches** what is alive, natural selection, speciation, family trees of species (parsimony and comparative methods), the history and origin of life, the embryo as a whole and evolutionary games. Until 26 December it also taught microbes, immunity, ecology, conservation and population models.
- **Others teach**, and biology links to them:
  - genetics: genes, mutation, meiosis, drift, gene flow, Hardy-Weinberg, the coalescent, Hox genes, horizontal gene transfer, CRISPR
  - bioinformatics: model-based / statistical phylogenetics (explicitly delegated from biology per Finding 10)
  - cell biology: the cell and its parts, endosymbiosis, mitosis, phagocytosis, morphogens, telomeres, senescence, the minimal cell
  - marine biology: `chemosynthesis` at vents, `coral-partners`, `biological-pump`, `environmental-dna` (`keystone-species` came to biology on 2026-12-24 and is now in ecology)
  - mathematics: all statistics as such, and the equations behind the models. Biology teaches how to design a study.
  - biophysics: `diffusion`. Physics: `radiometric-dating`. Chemistry: redox, free energy, surfactants.
  - neuroscience: body clocks and sleep. Zoology: animals on land. Agriculture: breeding of crops and farm animals. Medicine: diseases in people (clinical care, doses, treatments).
- **Needs that point to other maps** are `chemistry/oxidation-and-reduction`, `genetics/gene-regulation`, and in mathematics `confidence-intervals`, `differential-equation`, `eigenvalues`, `hypothesis-tests`, `logarithmic-scales` and `matrices`. All other cross-subject links are `related`.
- **Ids that changed after the other authors saw the first list:** `allometry` is now `allometric-growth`, and `lotka-volterra-model` is now `predator-prey-model`. `statistical-power` is taught by mathematics, and biology has `sample-size` instead. The genetics map in pull request 7 uses 15 ids of biology, and all of them exist.
- **No two units of any subject may share an animal.** The check sees only merged maps. The 45 animals of biology are the `model` in each unit file. The beaver was given to mathematics.

## Working files

They are in [handoff/biology/](biology/). None of them is needed to go on, and the folder can go once the map is merged.

- `map-generator/`: historical scripts that wrote the initial map. Unit files in `curriculum/biology/` have since been edited directly, so do not run `run.py` again (it would overwrite those edits).
- `notes/animal-stories.md`: what each source says about its animal, with some candidates that were not used. The licences in the records count, not those in the notes.
- `tools/split_map.py`: splits the sheet of a map among several readers.
- `tools/`, the rest: small scripts to find and read sources (`epmc.py`, `pmc.py`, `web.py`, `cr.py`, `crshow.py`, `toc.py`, `show.py`) and the one that wrote the records (`records.py`, needs the Crossref answers that `cr.py` fetches). Downloads go to `build/`, which is not committed.

## Traps

- Europe PMC's full text answered with error 500. `pmc.py` therefore reads PubMed Central directly.
- PeerJ, Oxford University Press, eNeuro, PNAS, the Royal Society, JSTOR and the US Fish and Wildlife Service refused `curl`. PubMed Central often has the same paper.
- The title of the concept `homology` is “Homologous traits”, because mathematics has a “Homology” too.
- Some source records are marked `cite-only` or `adapt-nc`. Look at `use` before you take over wording, and never mix NonCommercial and CC BY-SA sources in one lesson.
