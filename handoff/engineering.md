# Handoff: engineering

State on 23 December 2026, 21:00 UTC. The work stopped in the middle of the curriculum map. There is no finished map and there are no lessons.

## What is here

| File | What it holds | State |
| --- | --- | --- |
| [`engineering/units/`](engineering/units/) | 27 of 66 planned units (144 concepts), in the format `unit/1`, without their animals | Draft, see below |
| [`engineering/plan-units-28-66.md`](engineering/plan-units-28-66.md) | The other 39 units as a list of concepts, levels and sources | Plan only |
| [`engineering/animal-stories.yaml`](engineering/animal-stories.yaml) | 6 animal stories, each with its source, the exact place and the words that back it | Read in the source by a helper, not checked by a second reader |
| [`engineering/records/`](engineering/records/) | 6 source records for such stories | Not yet in `sources/records/` |
| [`engineering/animal-hints.md`](engineering/animal-hints.md) | An animal and a story idea for all 66 units | From memory, **unchecked** |

Everything lies in `handoff/` and not in `curriculum/`, because a unit without an animal doesn't pass the checks.

## What was checked and what wasn't

- With placeholder animals, `uv run nemwer check engineering` finds no error in the 27 units. It gives 103 warnings, all because the maps of mathematics, physics and other subjects were not merged yet, and asks for the independent reader.
- **The summaries of the concepts were written from general knowledge.** Nobody has compared them with a source yet. The independent reader of the map has not started.
- The `sources` of the concepts were chosen from titles and tables of contents. Mechanics Map, Soler, Levinson, Woolf, Giebultowicz, Baraniuk, Johnson, Wilson, Weideman, Dunn and Kuphaldt were opened for that. Baughman and Kouretzis refused access (403), and Cleynen's site didn't answer. A concept with an empty list has no source yet.
- No reference has been through `claude-science:citation-check`.

## The animal stories

Six helpers were to check 11 stories each. A usage limit stopped them early.

- Written: black garden ant, rat, Darwin's bark spider, planthopper, ironclad beetle, great bowerbird.
- **The bark spider can't stay.** Biophysics already uses `darwins-bark-spider`. The golden orb-weaver was reserved for engineering, and the note under `doubts` says where the same paper has its numbers. The record `agnarsson-toughest-spider-silk` was never written (the paper is 10.1371/journal.pone.0011234).
- The source gives only "rat", not a species, so the reserved black rat became a plain `rat`.
- The record `britannica-1911-crane` is there for the common crane (unit `forces-in-balance`), but its story isn't written.
- 60 stories are still open. Two animals must not be used: the flying fish belongs to biophysics and the mallard to physics.
- Some sites refuse automated reading. Leave them alone and take another open source.

## Agreements with other subjects

- **Physics** leaves these to engineering: Kirchhoff's laws, circuits in time, impedance, stress and strain, bending of beams, lift. Physics teaches levers, torque, static equilibrium, oscillations, Bernoulli, drag force, Reynolds number, transformer, semiconductor and transistor.
- **Space science** leaves these to engineering: feedback and PID, state space, Kalman filter, Mach number and nozzles, stress and strain, antennas and modulation, heat pipes and fins, reliability. It keeps rockets, orbits, entry, attitude control and the link budget.
- **Biophysics** links to engineering for lift, stiffness, buckling and cracks, and teaches the living side itself.
- Ids promised to them, in the drafts: `kirchhoffs-current-law`, `kirchhoffs-voltage-law`, `series-and-parallel`, `stress`, `strain`, `youngs-modulus`, `strength`, `toughness`, `bending`, `bending-stress`, `second-moment-of-area`, `beam-deflection`, `buckling`, `lift`, `angle-of-attack`, `stall`, `feedback`, `sensor`, `actuator`, `redundancy`, `single-point-of-failure`, `fail-safe`, `stress-concentration` (core), `fracture-toughness`, `crack-growth`, `composite-material` (advanced). The promised ids of later units are in bold in the plan.

## Next steps, in order

1. Read [`docs/subject-guide.md`](../docs/subject-guide.md) and [`sources/subjects/engineering.md`](../sources/subjects/engineering.md).
2. Finish the 60 animal stories with an opened source and a record for each. Replace the bark spider.
3. Write units 28 to 66 from the plan.
4. Compare the summaries with the sources, and fill the empty `sources` lists.
5. Move the units to `curriculum/engineering/` without the numbers in the file names, add `map.yaml` with `complete: true`, and move the records to `sources/records/`.
6. Run `uv run nemwer check engineering` and `python3 sources/build.py check`.
7. Give the map to an independent reader (`uv run nemwer sheet engineering map`), record the answer and repair.
8. Open the pull request with the map alone. Then write the lessons, one pull request for each unit.

## Limits to keep

- Fluid mechanics, materials science and computer networks have no open textbook in the catalogue. Unit 57 has no source at all yet.
- Lord (strength of materials), Baker (statics), Fiore (semiconductors) and Steer (microwaves) are NonCommercial. Never mix them with a CC BY-SA source in one lesson.
- Leave current OpenStax editions alone until they have answered. Peterson and Davie (networks) want to be asked first.
- From the pilot's handbook take no operating procedures. From the rocket notes take no propellant recipes or building instructions.
