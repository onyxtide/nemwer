# Handoff: microbiology and immunology

State on 26 December 2026. The subject is new, and it begins with 8 units that Mario moved here from biology. They now have 50 concepts, 25 lessons and 8 checkpoints. Their animals and stories came along. No lesson is written yet. Its sign is a virus that lands on bacteria.

## What is there

`life-too-small-to-see`, `bacteria-and-archaea`, `viruses`, `fungi-and-protists`, `first-line-of-defence`, `immune-memory`, `microbes-that-run-the-planet`, `aiming-immunity`.

- On 26 December 2026 new independent readers read them all again, and each repaired unit once more. What they wrote is in `curriculum/microbiology-and-immunology/review.yaml`. Read those notes before you write a lesson, because they name what a lesson should add. How the units came about is in [biology.md](biology.md).
- The readers missed two ideas, which were added the same day: `antigen-presentation` in `immune-memory`, which was half of `mhc-diversity` before, and `fungus-farming` in `fungi-and-protists`.
- Every concept keeps its old address as an alias, such as `biology/bacterium`. Never remove one, because other maps link to it.

## What it teaches

Bacteria, archaea, viruses, fungi and protists in themselves, how microbes live together and run the cycles of the planet, resistance as evolution, and how bodies defend themselves.

**Leave to others:** diseases in people (medicine), medicines against germs (pharmacology), how epidemics spread (ecology), the origin and the border of life (biology), CRISPR and how genes jump between species (genetics), the immune systems of plants (botany).

## What to watch

- The leafcutter ant's story rests on `leal-dutra-genomic-signatures-domestication`, which is CC BY-NC 4.0, as the article itself says. A lesson can cite its facts in its own words. If it adapts the text or a picture, it becomes CC BY-NC-SA and can't use any CC BY-SA source. For the lesson about `fungus-farming`, build on the two open papers instead: `batey-fungus-growing-ants-pathogens` (how the ants feed, weed and protect their garden) and `branstetter-dry-habitats-agriculture-ants` (when and where they began to farm).
- Don't let that lesson say that ants were the first farmers. Their paper calls them the earliest known ones, but another calls some ambrosia beetles the oldest known group of farming insects (Vanderpool and others 2018, https://doi.org/10.1111/mec.14394, abstract). Beetles and termites that farm fungi need a source in the catalogue before the lesson names them.
- Nothing about how to make a germ spread more easily, cause worse disease or resist treatment, and no instructions for growing germs, even when a source has them.
- No medical advice. Explain why vaccination works, not who should be vaccinated or when.
- `expert_review` is off, as it was in biology. If a new unit comes close to diseases or treatment in people, it belongs to medicine, which has it on.

## Next steps, in order

1. **Start from the sources.** They were catalogued on 26 December 2026, each with its licence. [The subject's page](../sources/subjects/microbiology-and-immunology.md) names books and courses to begin with, work packages, the gaps, and what to watch out for. Read a paper itself, and its licence, before you build on it.
2. Read [the subject guide](../docs/subject-guide.md), [the format](../docs/format.md) and [CONTRIBUTING.md](../CONTRIBUTING.md). They win over everything here.
3. **Finish the map.** `map.yaml` says `complete: false`. List what is missing at all four levels, compare it with the contents of two or three of the best books in the catalogue, and search with `uv run nemwer find` before you add an idea.
4. Put new units where they belong in the order. The ones that are there can move up and down, but the ids of units, concepts and lessons never change, because they were merged.
5. Choose an animal for each new unit that no other subject has. [animals.md](animals.md) lists those that are taken.
6. Set `complete: true`, give the map to an independent reader, record the form, repair, and open a pull request with the map alone.
7. Write the lessons unit by unit, after the pattern of `first-look` in quantum mechanics.
