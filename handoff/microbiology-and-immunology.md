# Handoff: microbiology and immunology

State on 27 December 2026. The curriculum map is written in full: 39 units, 284 concepts, 129 lessons and 39 checkpoints. The first 8 units came from biology, and 31 are new. No lesson is written yet. Its sign is a virus that lands on bacteria.

## What is there

The map climbs from what a germ is to questions that specialists still argue about: 32 concepts are for beginners, 73 are core, 147 advanced and 32 for experts. `map.yaml` has the order.

- **Microbes:** `finding-the-invisible`, `microbes-at-work`, `how-germs-travel`, `build-of-a-bacterium`, `life-at-the-limits`, `when-bacteria-do-harm`, `gut-garden`, `outsmarting-the-medicines`, `shared-meals-and-living-wires`, `insect-partners`, `bacterial-decisions`, `microbe-wars`, `bacteria-against-phages`, `microbial-worlds`.
- **Viruses, fungi and parasites:** `how-viruses-copy-themselves`, `viruses-that-change-and-hide`, `virosphere`, `fungi-up-close`, `parasites-with-a-plan`.
- **Immunity:** `your-bodys-defenders`, `homes-of-immune-cells`, `kinds-of-antibodies`, `messages-between-defenders`, `alarms-inside-the-cell`, `natural-killers`, `t-cell-decisions`, `when-defence-misfires`, `how-vaccines-teach`, `other-ways-to-be-immune`, `fuel-and-training`, `why-immune-systems-differ`.
- What the independent readers wrote is in `curriculum/microbiology-and-immunology/review.yaml`. Read those notes before you write a lesson, because they name what a lesson should add. How the first 8 units came about is in [biology.md](biology.md).
- Every concept of the first 8 units keeps its old address as an alias, such as `biology/bacterium`. Never remove one, because other maps link to it.

## Which sources it uses

Mario decided on 27 December 2026 that papers come only from the list `nemwer_stage_a6_cleaned.csv`, and that the open textbooks and courses in the catalogue stay. So every paper named in the 31 new units is on that list. The 8 older units still name some papers that aren't, and the sources thread looks after those.

- 229 records are new. For most of them the licence was read in the article itself (`own-site`), and the passages that matter were compared with the summaries. Where `checked_how` says `publisher-deposit`, only the abstract and the publisher's entry could be read, so read the article before you adapt it.
- `sources` says where to look first. It doesn't prove every sentence of a summary.
- Many are reviews for specialists. For the units at the start there are 40 articles for young readers from Frontiers for Young Minds, and Kaiser's and Kimball's books.

## What it teaches

Bacteria, archaea, viruses, fungi and protists in themselves, how microbes live together and run the cycles of the planet, resistance as evolution, and how bodies defend themselves.

**Leave to others:** diseases in people (medicine), medicines against germs (pharmacology), how epidemics spread and how vaccinated people shield others (ecology), cancer as an illness (medicine), the origin and the border of life (biology), CRISPR and how genes jump between species (genetics), the immune systems of plants (botany), prions (biochemistry).

## What to watch

- The leafcutter ant's story rests on `leal-dutra-genomic-signatures-domestication`, which is CC BY-NC 4.0, as the article itself says. A lesson can cite its facts in its own words. If it adapts the text or a picture, it becomes CC BY-NC-SA and can't use any CC BY-SA source. For the lesson about `fungus-farming`, build on the two open papers instead: `batey-fungus-growing-ants-pathogens` (how the ants feed, weed and protect their garden) and `branstetter-dry-habitats-agriculture-ants` (when and where they began to farm).
- Don't let that lesson say that ants were the first farmers. Their paper calls them the earliest known ones, but another calls some ambrosia beetles the oldest known group of farming insects (Vanderpool and others 2018, https://doi.org/10.1111/mec.14394, abstract). Beetles and termites that farm fungi need a source in the catalogue before the lesson names them.
- Nothing about how to make a germ spread more easily, cause worse disease or resist treatment, and no instructions for growing germs, even when a source has them.
- No medical advice. Explain why vaccination works, not who should be vaccinated or when.
- Some new units come close to that line: `when-bacteria-do-harm`, `outsmarting-the-medicines`, `viruses-that-change-and-hide`, `when-defence-misfires` and `how-vaccines-teach`. Their lessons explain why something happens and name no treatment, no recipe and no change that would make a germ worse.
- `expert_review` is off, as it was in biology. If a new unit comes close to diseases or treatment in people, it belongs to medicine, which has it on.

## Next steps, in order

1. Read [the subject guide](../docs/subject-guide.md), [the format](../docs/format.md) and [CONTRIBUTING.md](../CONTRIBUTING.md). They win over everything here.
2. Write the lessons unit by unit, after the pattern of `first-look` in quantum mechanics. Begin with `life-too-small-to-see`.
3. For each lesson, start from the sources that its concepts name. Read a paper itself, and its licence, before you build on it.
4. Units, concepts and lessons that are in `main` never change their ids. A new unit can still go anywhere in the order.
