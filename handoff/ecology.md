# Handoff: ecology

State on 26 December 2026. The subject is new, and it begins with 11 units that Mario moved here from biology. They now have 71 concepts, 36 lessons and 11 checkpoints. Their animals and stories came along. No lesson is written yet. Its sign is three leaves that follow each other round.

## What is there

`who-eats-whom`, `a-place-to-live`, `populations`, `rivals-hunters-partners`, `communities`, `ecosystems-and-cycles`, `population-models`, `why-so-many-species`, `saving-species`, `warming-world`, `tipping-points`.

- On 26 December 2026 new independent readers read them all again, and each repaired unit once more. What they wrote is in `curriculum/ecology/review.yaml`. Read those notes before you write a lesson, because they name what a lesson should add. How the units came about is in [biology.md](biology.md).
- The readers missed some ideas, which were added the same day: `basic-reproduction-number` in `population-models`, `community` in `communities`, `population-change` in `populations`, `positive-feedback` in `warming-world`, and `captive-breeding` and `moving-species` in `saving-species`, with the lesson `bring-them-back`.
- Every concept keeps its old address as an alias, such as `biology/food-web`. Never remove one, because other maps link to it.
- Three concepts have no source yet: `neutral-biodiversity-theory`, `climate-carbon-feedback` and `ecological-network`. They need one before their lessons. For `climate-carbon-feedback`, don't take what Wilson and Primack say about drying wetlands (chapter 6): they say that it sets more methane free, and that point needs a second source.
- `species-diversity` names only *Statistics for Ecologists*, which is about regression. Find a source that explains how richness and evenness are measured.
- Five sources can only be cited, never adapted: `usfs-gopher-tortoise-burrow`, `griffin-history-human-land-use`, `batt-changes-ecosystem-resilience-detected`, `both-climate-change-population-declines` and `pauli-syndrome-mutualism-reinforces-lifestyle`.

## What it teaches

How living things depend on each other and on their places: food webs, niches, populations and their models, communities, ecosystems and cycles, biodiversity, conservation, life in a warming climate, tipping points. Also how epidemics spread (`sir-model`, `herd-immunity`), as ecology and maths only.

**Leave to others:** evolution and behaviour (biology), life in the sea (marine biology), plants and their partners (botany), animals on land one by one (zoology), farming (agriculture), climate itself (Earth science), microbes in themselves (microbiology and immunology).

## Next steps, in order

1. **Wait for the sources.** Mario wants strong sources first, catalogued and with their licences checked, before any lesson is made. They will be in `sources/subjects/ecology.md`. If that page isn't there yet, the work hasn't reached this point.
2. Read [the subject guide](../docs/subject-guide.md), [the format](../docs/format.md) and [CONTRIBUTING.md](../CONTRIBUTING.md). They win over everything here.
3. **Finish the map.** `map.yaml` says `complete: false`. List what is missing at all four levels, compare it with the contents of two or three of the best books in the catalogue, and search with `uv run nemwer find` before you add an idea.
4. Put new units where they belong in the order. The ones that are there can move up and down, but the ids of units, concepts and lessons never change, because they were merged.
5. Choose an animal for each new unit that no other subject has. [animals.md](animals.md) lists those that are taken.
6. Set `complete: true`, give the map to an independent reader, record the form, repair, and open a pull request with the map alone.
7. Write the lessons unit by unit, after the pattern of `first-look` in quantum mechanics.
