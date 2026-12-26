# Handoff: Earth science

State on 26 December 2026. The subject is new. It has its entry in [`curriculum/subjects.yaml`](../curriculum/subjects.yaml) and its sign, the Earth cut open down to its core. There is no map yet.

## What it teaches

The Earth itself: minerals and rocks, plates, earthquakes, volcanoes, landscapes, rivers and groundwater, ice, the ocean as water, weather, climate and its history.

**From space science**, whose map is a plan, come `plate-tectonics` and `isostasy`.

**Leave to others:** other planets, the seasons and the greenhouse effect on planets (space science), life in the sea, and currents, tides and waves as living things meet them (marine biology), the ozone layer, acid rain, aerosols and dating with isotopes (chemistry), the soils of farms (agriculture), the Coriolis effect and how pressure falls with height (physics), what a warmer climate does to living things and the carbon cycle (ecology), the history of life (biology).

## What to watch

- Climate is settled science in its main lines. Teach it from assessments and textbooks, and show how we know. Leave out advice and politics.
- Explain earthquakes, volcanoes and storms without telling anybody what to do in one.

## Next steps, in order

1. **Wait for the sources.** Mario wants strong sources first, catalogued and with their licences checked, before any lesson is made. They will be in `sources/subjects/earth-science.md`. If that page isn't there yet, the work hasn't reached this point.
2. Read [the subject guide](../docs/subject-guide.md), [the format](../docs/format.md) and [CONTRIBUTING.md](../CONTRIBUTING.md). They win over everything here.
3. List the concepts for all four levels, starting from the contents of two or three of the best books in the catalogue. Search with `uv run nemwer find` before you add one.
4. Group them into units, each with an animal that no other subject has. [animals.md](animals.md) lists those that are taken.
5. Write `curriculum/earth-science/map.yaml` with `complete: true` and one file for each unit. Run `uv run nemwer check earth-science`.
6. Give the map to an independent reader, record the form, repair, and open a pull request with the map alone.
7. Write the lessons unit by unit, after the pattern of `first-look` in quantum mechanics.
