# Handoff: space science

State on 23 December 2026. Work stopped before the map was written, because the project moves to another model. This page says what is here, what isn't, and what to do next. The rules are in [CONTRIBUTING.md](../CONTRIBUTING.md) and [the guide for a subject](../docs/subject-guide.md), and they win over this page.

## What is done

- **188 new source records** in `sources/records/`. `python3 sources/build.py check` finds nothing wrong with them. `python3 sources/build.py retractions` found no retracted paper on this day.
  - Sources for the 56 animal stories.
  - 112 open reviews and explainers from the catalogue's paper lists, and 16 more papers found outside them, for topics the catalogue covers thinly: heat shields, electric engines, low-thrust paths, orbit determination, optical links, currents in power grids, planetary protection, technosignatures.
  - Four general sources for beginners and engineers: `doody-basics-space-flight`, `nasa-science-solar-system`, `noaa-space-weather`, `nasa-small-spacecraft-technology`.
- **A plan of the whole subject** in [space-science-map-plan.md](space-science-map-plan.md): 56 units (13 foundations, 17 core, 19 advanced, 7 expert) with question, animal and story, concept ids with what they need, how the lessons share them, and which records cover them.

## What is unfinished or unchecked

- **There is no map.** `curriculum/space-science/` doesn't exist, and `nemwer check space-science` says so. No independent reader has seen the plan.
- **There are no lessons.**
- The concept summaries in the plan were not compared with sources. The animal stories were, by the author only.
- **Ids and needs in the plan** were only checked for this: every id is used once, every need inside this subject exists, and every record that is named exists. Levels, circles and the order of lessons were not checked by a tool.
- **28 records with `use: adapt` rest on the licence that the publisher registered**, because the article's own page refused to open or wasn't tried. They say `checked_how: publisher-deposit`. Read the page before you adapt their text. The Annual Reviews papers are among them.
- `neil-chambered-nautilus` and `clark-great-gray-owls` say `index-only`: their CC BY licence was read in Europe PMC, not at the publisher.
- Several papers behind animal stories were read only in the abstract. Their notes say so.
- Most notes on the reviews are based on title and abstract. Open the paper before you cite it.
- For the web pages with all rights reserved, only the copyright notice was read, not what they say about AI. Their `ai_terms` is `not-checked`, and they are `cite-only`.

### Gaps in the sources

- NASA SP-2011-593, *Coming Home*, on re-entry: a working link was not found.
- Attitude control: no good open textbook was found.
- Low-energy transfers between three bodies, and unit 51 on how the planets moved: no open review yet.
- Titan's ocean is disputed since a paper in Nature of December 2025, `10.1038/s41586-025-09818-x`. It has no record and wasn't read.
- `fueten-introduction-planetary-science`, the catalogue's best start for planets, was not used. Its site refused automated reading, and we didn't look for a way around that. A person can open it in a browser.

## Agreements with other subjects

None of these maps was merged when this was written, so check the ids again with `uv run nemwer find <word>`.

These ids were announced to other subjects, so keep them:

> seasons, moon-phases, eclipses, keplers-first-law, keplers-second-law, keplers-third-law, orbital-energy, escape-velocity, orbit-as-free-fall, weightlessness, tidal-forces, roche-limit, orbital-resonance, lagrange-points, rocket-equation, solar-nebula, snow-line, solar-cycle, helioseismology, solar-dynamo, solar-wind, charged-particle-gyration, frozen-in-field, alfven-waves, magnetic-reconnection, habitable-zone, biosignatures, drake-equation, nice-model, grand-tack

| Subject | It teaches | Space science teaches |
| --- | --- | --- |
| Astrophysics | `protoplanetary-discs`, `dust-growth`, `streaming-instability`, `core-accretion`, `planet-migration` (advanced), fusion in the Sun, `hydrostatic-equilibrium`, `cosmic-ray-acceleration` | how our own Solar System formed (core), `nice-model` and `grand-tack` (expert) |
| Physics | gravitation, `debye-shielding`, `plasma-oscillation`, `magnetohydrodynamics`, `adiabatic-invariant` | orbits, escape velocity, tides, gyration and drifts, frozen-in field, Alfvén waves, reconnection |
| Engineering (agreed the same day) | `feedback`, `sensor`, `actuator`, `redundancy`, `single-point-of-failure`, `fail-safe`, `stress`, `strain`, `youngs-modulus` (foundations); `pid-control`, `mach-number`, `converging-diverging-nozzle`, `antenna`, `antenna-gain`, `modulation`, `digital-modulation`, `heat-pipe`, `cooling-fin`, `failure-rate`, `fault-tree` (core); `state-space-model`, `kalman-filter` (advanced) | rockets, orbits, entry and landing, spacecraft power and heat, attitude control, orbit determination, link budget of deep-space links |
| Biology | what life is, `prebiotic-chemistry`, `rna-world`, `protocell`, `last-universal-common-ancestor`, `first-oxygen`, `carbon-cycle` | the planet's side: where life could begin, biosignatures, habitable worlds |
| Mathematics | ellipses, vectors, least squares, optimal control, error-correcting codes | their use in space |

The 56 animals in the plan are reserved for this subject. No two units of any subjects may share one. Given back for others: northern-bald-ibis, giraffe, opae-ula, money-spider.

## Next steps, in this order

1. Decide on this pull request. The records are useful on their own, and `handoff/` can be deleted once it has been used.
2. Look at the maps of other subjects that have been merged since, and correct ids in the plan.
3. Turn the plan into `curriculum/space-science/map.yaml` and 56 unit files, as [the format](../docs/format.md#the-map) shows. Check each summary against a source while writing. Titles have at most 60 characters, short titles 28, questions about 25 words, stories 40 and concept summaries 25.
4. Run `uv run nemwer check space-science` until it finds no errors. A need that another map doesn't have yet is only a warning.
5. Give the map sheet to fresh independent readers. It will be long, and `nemwer record` accepts forms that are only partly filled, so it can be split between several. Wait for all of them, change everything in one go, and hand out a new sheet for what changed.
6. Open the map as a pull request of its own.
7. Then the lessons, unit by unit, starting with `our-place-in-space`. Read the licence page of each source again before adapting it.

## Traps

- **NASA material:** a lesson may say that it uses NASA material, but not "according to NASA". No logos.
- **OpenStax Astronomy:** the older text gives facts only, no wording. The current edition is `ask-first`, and there was no answer about AI use yet.
- **NonCommercial sources** (`barth-astronomy-educators`, `fischer-astrobiology`, `gaia-star-catalogue`, `george-introduction-orbital-mechanics`, `tatum-celestial-mechanics`) only fit lessons marked NonCommercial.
- **Missions change.** Look up the current state of each one. The Swift observatory re-entered the atmosphere on 4 November 2026.
- **The body in space:** units 12, 48 and 56 explain what happens and give no advice, doses or limits to follow.
- Springer answers "too many requests" after about 80 pages at once. Leave a few seconds between them. Some sites refuse automated reading, among them Annual Reviews, PNAS, Royal Society, ScienceDirect and Wiley. Use another source, and don't go around the refusal.
- `sources/build.py record <doi>` only knows papers in the catalogue's lists. For others, write the record by hand.
