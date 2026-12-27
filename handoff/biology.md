# Handoff: biology

State on 26 December 2026. The map is finished, read by independent readers and merged. It has 26 units (6 foundations, 9 core, 6 advanced, 5 expert) with 143 concepts, 81 lessons and 26 checkpoints, and `map.yaml` says `complete: true`. Every concept names a source. No lesson is written yet, and no 3D animal is made.

On that day Mario moved 19 units out of biology: 11 to [ecology](ecology.md) and 8 to [microbiology and immunology](microbiology-and-immunology.md). Whatever they need is on those two pages.

How maps and lessons are made is in [docs/subject-guide.md](../docs/subject-guide.md). This page says only what is particular to biology.

## What is missing

Every concept names a source, and [this table](sources.md#ideas-that-had-no-good-source) says where the last fifteen to get one are explained. But since 27 December 2026 [papers come only from our lists](../sources/papers/README.md), and **sixteen concepts name only papers outside them**. They need another source, a listed paper or a catalogued textbook, before their lessons are written.

| Unit | Concepts that need another source |
| --- | --- |
| `cooperation-and-conflict` | `reciprocity`, `family-conflict` |
| `deep-time` | `multicellularity` |
| `genes-that-shape-bodies` | `loss-of-parts`, `phenotypic-plasticity`, `small-useful-steps` |
| `on-the-border-of-life` | `genome-reduction` |
| `our-own-branch` | `hominins`, `bipedalism` |
| `signal-or-chance` | `natural-experiment` |
| `what-selection-acts-on` | `origin-of-multicellularity` |
| `why-we-age` | `life-history-theory`, `antagonistic-pleiotropy`, `disposable-soma` |
| `would-it-happen-again` | `fitness-landscape`, `evolvability` |

### Where the sources need care

- **`scaling-from-networks`:** both sources weigh the explanation, and neither says that it settles the question. Savage and others find it powerful, but for animals of real size it gives an exponent of 0.81, while the data say about three quarters. Harrison and others find it hard to take as a general theory, because the transport systems of animals differ so much.
- **`origin-of-our-species`:** take the 300,000 years from `scerri-subdivided-populations-africa`. `lopez-human-dispersal-out-of-africa` is older and gives a younger age, so use it only for the way out of Africa. It isn't in our paper lists either, so a lesson needs another source for that part.
- **`long-branch-attraction`:** the trees in `philippe-more-sequences-not-enough` put the sponges first, and the study in the unit's story puts the comb jellies first. So leave the question open in the lesson.
- **`major-transitions`:** no single source has all three steps of the summary. Okasha explains the idea, Bourke has the bodies and the colonies, and Szilágyi and others have the chromosomes, in a computer model.
- **`exaptation`:** the clearest text, `thanukos-adaptation-got-its-start`, is NonCommercial in its PDF, although its web page says CC BY. A CC BY-SA lesson can cite it, but adapts `burkett-story-of-dinosaurs`, which has only the feathers.
- **`geographic-mosaic`:** the clearest text, `thompson-four-central-points-coevolution`, is NonCommercial. A CC BY-SA lesson can cite it, but adapts `hanifin-phenotypic-mismatches-arms-race`.
- **`small-useful-steps`:** the map names a review from 2009, `nilsson-evolution-eyes-visually-guided`. It is open, but not in our paper lists.

## Next steps, in order

1. **Write the lessons, one unit for each pull request.** The first unit is `what-is-alive`, with the lessons `is-it-alive`, `from-cell-to-forest`, `what-keeps-life-going` and `life-on-pause`, and then `what-is-alive-checkpoint`. Follow the pattern of `first-look` in quantum mechanics.
2. **Find sources for the sixteen concepts above** before their units come up. Add them as records in `sources/records/` if they have none, and name them in the units. A change of `sources` needs no new reader.

## What to watch

- **Ids never change**, because the map is merged. That goes for units, concepts and lessons.
- **Old names of moved ideas still work.** Some units say `survivorship` where the address is now `ecology/survivorship`. That works through `aliases`, and it keeps their readings valid. Write the new address when a unit changes anyway.
- **Never run `handoff/biology/map-generator/` again.** It would overwrite the units with an old state, and it knows nothing of the move.
- The title of the concept `homology` is “Homologous traits”, because mathematics has a “Homology” too.
- Some source records are marked `cite-only` or `adapt-nc`. Look at `use` before you take over wording, and never mix NonCommercial and CC BY-SA sources in one lesson.

## Agreements with other subjects

They hold as long as nobody changes them. The borders between all subjects are in [who-teaches-what.md](who-teaches-what.md).

- **Biology teaches** what is alive, natural selection, speciation, family trees of species (parsimony and comparative methods), the history and origin of life, the embryo as a whole and evolutionary games.
- **Others teach**, and biology links to them:
  - ecology: food webs, populations and their models, communities, conservation, how epidemics spread
  - microbiology and immunology: bacteria, archaea, viruses, fungi and protists in themselves, and how bodies defend themselves
  - genetics: genes, mutation, meiosis, drift, gene flow, Hardy-Weinberg, the coalescent, Hox genes, horizontal gene transfer, CRISPR
  - bioinformatics: family trees from statistical models
  - cell biology: the cell and its parts, endosymbiosis, mitosis, phagocytosis, morphogens, telomeres, senescence, the minimal cell
  - marine biology: `chemosynthesis` at vents, `coral-partners`, `biological-pump`, `environmental-dna`
  - mathematics: all statistics as such, and the equations behind the models. Biology teaches how to design a study.
  - biophysics: `diffusion`. Physics: `radiometric-dating`. Chemistry: redox, free energy, surfactants.
  - neuroscience: body clocks and sleep. Zoology: animals on land. Agriculture: breeding of crops and farm animals. Medicine: diseases in people.
- **Needs that point to maps which aren't merged yet** are `confidence-intervals`, `differential-equation`, `hypothesis-tests` and `logarithmic-scales`, all in mathematics.
- **Ids that changed after the other authors saw the first list:** `allometry` is now `allometric-growth`, and `lotka-volterra-model` is now `ecology/predator-prey-model`. `statistical-power` is taught by mathematics, and biology has `sample-size` instead.
- **No two units of any subject may share an animal.** [animals.md](animals.md) lists those that are taken. The beaver was given to mathematics.

## How the map was made

The map began with 45 units and 253 concepts, and it was merged on 25 December 2026 with [pull request 11](https://github.com/onyxtide/nemwer/pull/11). Independent readers went through all of it, and through each repaired unit again. `communities`, the last unit that was open, passed after its move to ecology. What the readers of today's units wrote is in `curriculum/biology/review.yaml`. The long record of every pass is in [the version of this page before 26 December's clean-up](https://github.com/onyxtide/nemwer/blob/eb690e0/handoff/biology.md).

[handoff/biology/](biology/) holds working files that nobody needs in order to go on:

- `map-generator/`: the scripts that wrote the first map.
- `notes/animal-stories.md`: what each source says about its animal, with some candidates that weren't used. The licences in the records count, not those in the notes.
- `tools/`: small scripts to find and read sources, to split the sheet of a map among several readers, and to write records. Downloads go to `build/`, which is not committed.

If you look for papers: PeerJ, Oxford University Press, eNeuro, PNAS, the Royal Society, JSTOR and the US Fish and Wildlife Service refused `curl`. PubMed Central often has the same paper.
