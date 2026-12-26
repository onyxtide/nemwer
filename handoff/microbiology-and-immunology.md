# Handoff: microbiology and immunology

State on 26 December 2026. The subject is new, and it begins with 8 units that Mario moved here from biology. They now have 49 concepts, 25 lessons and 8 checkpoints. Their animals and stories came along. No lesson is written yet. Its sign is a virus that lands on bacteria.

## What is there

`life-too-small-to-see`, `bacteria-and-archaea`, `viruses`, `fungi-and-protists`, `first-line-of-defence`, `immune-memory`, `microbes-that-run-the-planet`, `aiming-immunity`.

- How these units were written and first checked is in [biology.md](biology.md). On 26 December 2026 a new independent reader read them all again. Seven were repaired, all but `fungi-and-protists`, and read again. `immune-memory` gained the idea `antigen-presentation`, which was half of `mhc-diversity` before. What the readers found is in `curriculum/microbiology-and-immunology/review.yaml`.
- Every concept keeps its old address as an alias, such as `biology/bacterium`. Never remove one, because other maps link to it.

## What it teaches

Bacteria, archaea, viruses, fungi and protists in themselves, how microbes live together and run the cycles of the planet, resistance as evolution, and how bodies defend themselves.

**Leave to others:** diseases in people (medicine), medicines against germs (pharmacology), how epidemics spread (ecology), the origin and the border of life (biology), CRISPR and how genes jump between species (genetics), the immune systems of plants (botany).

## What to watch

- Nothing about how to make a germ spread more easily, cause worse disease or resist treatment, and no instructions for growing germs, even when a source has them.
- No medical advice. Explain why vaccination works, not who should be vaccinated or when.
- `expert_review` is off, as it was in biology. If a new unit comes close to diseases or treatment in people, it belongs to medicine, which has it on.

## Next steps, in order

1. **Wait for the sources.** Mario wants strong sources first, catalogued and with their licences checked, before any lesson is made. They will be in `sources/subjects/microbiology-and-immunology.md`. If that page isn't there yet, the work hasn't reached this point.
2. Read [the subject guide](../docs/subject-guide.md), [the format](../docs/format.md) and [CONTRIBUTING.md](../CONTRIBUTING.md). They win over everything here.
3. **Finish the map.** `map.yaml` says `complete: false`. List what is missing at all four levels, compare it with the contents of two or three of the best books in the catalogue, and search with `uv run nemwer find` before you add an idea.
4. Put new units where they belong in the order. The ones that are there can move up and down, but the ids of units, concepts and lessons never change, because they were merged.
5. Choose an animal for each new unit that no other subject has. [animals.md](animals.md) lists those that are taken.
6. Set `complete: true`, give the map to an independent reader, record the form, repair, and open a pull request with the map alone.
7. Write the lessons unit by unit, after the pattern of `first-look` in quantum mechanics.
