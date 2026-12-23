# Physics: handoff

State on 23 December 2026. Nothing of physics is in `main` yet. The curriculum map exists as a complete draft in a short notation, but not yet as the YAML files that the checks and the app read. No lesson has been started.

## What is here

| File | What it holds |
| --- | --- |
| [`physics/units-draft.txt`](physics/units-draft.txt) | The whole map as a draft: 58 units, 372 concepts, 245 lessons and 58 checkpoints, in course order |
| [`physics/animals-draft.txt`](physics/animals-draft.txt) | The animal of each of the 58 units, with its story, its source and the place in the source |
| `sources/records/` | 58 new source records, one for each animal story |

### How to read `units-draft.txt`

- `U id | title | question` starts a unit, and `S` is its summary.
- `C id | title | level | needs | rel related | al aliases` is a concept, and the line after it, which starts with `:`, is its summary. The levels are F foundations, C core, A advanced and E expert. A `-` means that it needs nothing.
- `L id | title | concepts it teaches : goal` is a lesson.
- `K title | goal` is the checkpoint. Its id is meant to be `<unit>-checkpoint` and its short title "Checkpoint".
- Prefixes stand for other subjects: `m/` mathematics, `q/` quantum-mechanics, `ch/` chemistry, `bio/` biophysics, `sp/` space-science, `as/` astrophysics.

### How to read `animals-draft.txt`

Each unit has two lines: `@ unit | model | name | source | where | link`, then the story.

## Done

- The order of topics from the basics to expert, with a level and needs for every concept.
- The split of shared topics with the neighbouring subjects, see below.
- A story for each animal, written from the source that is named with it. For most papers this was the abstract, because the full text is closed. Only the author has compared the stories with their sources.
- `python3 sources/build.py check` passes with the 58 new records. It also says that two generated pages are older than the data, which is expected: they are rebuilt after merging.

## Unfinished or unchecked

- **The map isn't in `curriculum/physics/`.** `nemwer check physics` has never run on it, so circles, wrong order, unknown ids and texts that are too long may still turn up.
- **The concepts have no `sources` yet.** They are meant to come mainly from the open books that [`sources/subjects/physics.md`](../sources/subjects/physics.md) lists first.
- **No independent reader has seen the map**, neither the concepts nor the stories.
- The licences of most new records come from what the publisher registered with Crossref, not from the publisher's own page. The record `gashchak-przewalski-horse-chornobyl` rests on a library catalogue only and is marked `ask-first`.
- Some sources of the stories refused plain downloads and were read through a reading service or a copy: the Argonne deer sheet and the Fermilab ferret page. Borel's paper of 1913 could not be opened, so that story cites a paper that quotes it.

Known faults in the draft:

- `resolution-limit` holds the placeholder `ch-none` in its related concepts. Remove it.
- `surface-tension` has no real title. It has to differ from chemistry's title, and was meant to be about what carries a water strider.
- The goals of the lessons `waves-in-step` (marked "reword") and `sound-in-packets` (marked "check") need new words.
- Three checkpoints still name an older choice of animal or spelling: "The kingfisher's dive" (now a reef heron), "Leap like a frog" (now an Edmontosaurus) and "The horses of Chernobyl" (the story says Chornobyl).
- The summary of `muon-magnetic-moment` is loose. The precision that it gives belongs to the small extra part of the magnetism, not to the whole.
- Titles over 28 characters need a `short`.
- No title should equal one in another subject, which `map/taught-twice` will show.

## Agreements with other subjects

- **Chemistry** teaches `atomic-nucleus`, `isotope` and `liquid-crystal`, and physics links to them. Chemistry links to these ids of physics: `bragg-diffraction` (alias `x-ray-diffraction`), `partition-function`, `latent-heat`, `measurement-uncertainty`, `microstate`, `monte-carlo-simulation`. Both subjects keep `ideal-gas-law`, `surface-tension`, `entropy`, `chemical-potential` and `glass-transition`, under different titles.
- **Biophysics** teaches `brownian-motion`, `diffusion`, `flow-through-a-tube`, `scallop-theorem`, `einstein-relation` and `viscoelasticity`. It leaves these to physics: thermal motion, ionising radiation, viscosity, Reynolds number, drag, Boltzmann distribution, wave impedance, detailed balance, fluctuation theorem, Landauer's principle and `resolution-limit`.
- **Engineering** teaches Kirchhoff's rules (`kirchhoffs-current-law`, `kirchhoffs-voltage-law`, `series-and-parallel`), circuits in time (`time-constant`, `phasor`, `impedance`, `filter`), stress and strain (`stress`, `strain`, `youngs-modulus`, `toughness`), beams (`bending`, `bending-stress`, `beam-deflection`) and wings (`lift`, `angle-of-attack`, `stall`, `lift-coefficient`). It links to physics for levers, torque, static equilibrium, oscillations, Bernoulli, drag, Reynolds number, alternating current, transformer, semiconductor and transistor. The draft doesn't link back to these ids yet.
- **Mathematics** teaches the mathematics of oscillations, waves, chaos, curved spaces and scaling laws.
- **Space science** teaches orbits as free fall, weightlessness, Kepler's laws, orbital energy, escape velocity, tidal forces, the rocket equation and charged particles in space.
- **Quantum mechanics** teaches the quantum ideas themselves, such as photons, energy levels, tunnelling, spin and the exclusion principle. Its ids `landau-levels` and `berry-phase` are guesses in the draft, used only as related concepts.
- **Astrophysics** teaches telescopes, black holes and gravitational waves as things in the sky. Physics teaches the theory of gravity.
- **Animals:** no two units of any subject may share one. Physics keeps the mallard and gave the vervet monkey to engineering. It also gave back barnacle-goose, kingfisher, diplodocus, bee-swarm, pit-pony, basset-hound, beech-marten, red-necked-wallaby, red-eyed-tree-frog, blind-cavefish and paper-wasp. The animals in `animals-draft.txt` are the current ones.

## Next steps, in order

1. Mend the known faults above in the draft.
2. Turn the two drafts into `curriculum/physics/map.yaml` with `complete: true` and one file per unit, as [`docs/format.md`](../docs/format.md#a-unit) describes. A short script can do this. Add `sources` to the concepts, and look each one up in the book before naming it.
3. Run `uv run nemwer check physics` and mend what it finds. Compare the ids and animals with the maps of the other subjects.
4. Give the map to independent readers, as the [subject guide](../docs/subject-guide.md) says: `uv run nemwer sheet physics map`. Several readers can share the units, and one should look at the list as a whole. Record their forms, mend, and pass `uv run nemwer check physics --require reviewed`.
5. Open the map for merging on its own. This pull request can become that one once the files in `handoff/` are no longer needed.
6. Write the lessons unit by unit, starting with `measuring-the-world`, with one pull request per unit.
