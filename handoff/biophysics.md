# Handoff: biophysics

State on 29 December 2026. The complete biophysics curriculum map is now in repository format under `curriculum/biophysics/`.

## In short

- `curriculum/biophysics/` holds `map.yaml` (`complete: true`) and all 31 unit YAML files: 31 units, 175 concepts (13 foundations, 71 core, 71 advanced, 20 expert), 143 lessons and 31 checkpoints.
- All 31 unit animal stories (`<= 40` words each) are written from live HTTP-200 opened non-paper sources or catalogue-listed open sources (zero outside-list journal papers).
- **One animal swap:** `blood-and-breath` changed from `rat-snake` to `arboreal-snake` so the taxon matches the opened source (`wikipedia-hemodynamics`, which speaks of arboreal snakes, not rat snakes specifically).
- **Cross-subject compatibility:** All 43 `biophysics/` references from merged subjects resolve cleanly (aliases `catch-bond` on `catch-bonds`, `nmr-spectroscopy` on `protein-nmr`, and `bacterial-flagellar-motor` on `rotary-motors`). Stale links to merged subjects were updated (`biology/allometric-growth`, `cell-biology/anchoring-junction`, `chemistry/molecular-partition-function`, `chemistry/unit-cell`).
- **Source integrity:** 42 new source records were added in `sources/records/` (29 non-paper animal-story references/monographs and 13 Tier-1 PMC-mirrored CC BY 4.0 reviews from `sources/papers/*.csv`). All Springer Nature records point `licence_page` to their PMC mirrors. Unverified/missing draft source IDs were removed; 98 of 175 concepts carry verified `sources:`, and 77 remain `sources: []` pending future open-source review.
- No lesson, drawing, or 3D model exists yet. Independent map review (`nemwer` review sheet) is the next gate before merging.

## Next steps, in order

1. Complete independent map review across all 31 units (and fix any findings) without editing `review.yaml` by hand.
2. When `engineering`, `physics`, `neuroscience`, and `bioinformatics` merge, verify cross-subject `needs` / `related` links (especially engineering's `lift`, `stress`, `strain`, `youngs-modulus`, `strength`, `toughness`, `bending`, `glide-ratio`, `second-moment-of-area`, `buckling`, `stress-concentration`, `fracture-toughness`, `crack-growth`, `composite-material`).
3. Replace remaining `sources: []` concepts with verified open textbooks or listed `sources/papers/*.csv` reviews as lessons are authored.
4. Note `handoff/animals.md` still lists `rat-snake` for `biophysics`; update it post-merge to `arboreal-snake`.
5. Write lessons unit by unit, starting with `the-right-size`.

## The animals

All 31 animals are disjoint from merged `curriculum/*/*.yaml` and `handoff/animals.md`. Each story matches its opened source without naming a narrower species than the source prints.

| Unit | Animal | Source record |
| --- | --- | --- |
| the-right-size | rhinoceros-beetle | `zimmer-beetle-of-burden` |
| never-still | hellbender | `smithsonian-zoo-hellbender` |
| strong-but-light | hero-shrew | `allen-scutisorex-1917` |
| blood-and-breath | arboreal-snake | `wikipedia-hemodynamics` |
| warm-bodies | opah | `noaa-opah-warm-blood-2015` |
| running-on-springs | bushbaby | `wikipedia-galago` |
| through-air-and-water | flying-fish | `wikipedia-flying-fish` |
| swimming-in-syrup | scallop | `wikipedia-scallop-theorem` |
| living-in-salty-water | backswimmer | `wikipedia-notonecta-glauca` |
| molecules-that-choose | deer-mouse | `wikipedia-eastern-deer-mouse` |
| proteins-that-fold | llama | `wikipedia-single-domain-antibody` |
| springy-molecules | darwins-bark-spider | `wikipedia-darwins-bark-spider` |
| soft-skins | carp | `wikipedia-common-carp` |
| gates-and-pumps | shore-crab | `miamioh-crab-lab` |
| living-voltage | electric-eel | `wikipedia-electric-eel` |
| equations-of-a-nerve | fainting-goat | `wikipedia-fainting-goat` |
| molecular-motors | black-tetra | `sheets-zebrafish-melanocytes-2006` |
| the-muscle-machine | bumblebee | `spring8-bumblebee-flight-2013` |
| the-beating-heart | bulldog | `hansard-waller-bulldog-1909` |
| cells-under-stress | starlet-sea-anemone | `sciencedaily-starlet-anemone-2022` |
| sound-and-hearing | katydid | `livescience-katydid-ears-2012` |
| catching-light | four-eyed-fish | `wikipedia-four-eyed-fish` |
| glowing-molecules | crystal-jelly | `wikipedia-aequorea-victoria` |
| radiation-and-cells | brine-shrimp | `baatout-radiobiology-textbook` |
| shapes-of-molecules | turkey | `rcsb-pdb` (2VT4) |
| one-molecule-at-a-time | abalone | `hansma-lab-afm-ucsb` |
| crowds-and-droplets | sandcastle-worm | `wikipedia-phragmatopoma-californica` |
| patterns-and-clocks | ocellated-lizard | `sciencedaily-ocellated-lizard-2022` |
| cells-that-measure | great-peacock-moth | `fabre-life-of-the-caterpillar` |
| molecules-in-a-computer | gila-monster | `pdb101-exenatide` |
| far-from-balance | fire-ant | `wikipedia-red-imported-fire-ant` |

## Agreements with other subjects

- **Fixed ids of biophysics** kept intact: `diffusion`, `brownian-motion`, `random-walk` (foundations); `ficks-law`, `flow-through-a-tube`, `scallop-theorem`, `entropic-spring`, `membrane-capacitance`, `nernst-potential`, `goldman-equation`, `ion-channels`, `muscle-contraction`, `hydrophobic-effect`, `charge-screening`, `osmotic-pressure`, `light-absorption`, `fluorescence` (core); `einstein-relation`, `viscoelasticity`, `depletion-force`, `synchronisation`, `molecular-dynamics`, `force-field`, `patch-clamp`, `hodgkin-huxley-model`, `cable-equation` (advanced); `active-matter`, `enhanced-sampling`, `conformational-ensemble` (expert).
- **Aliases added for merged subjects:** `catch-bond` (on `catch-bonds`), `nmr-spectroscopy` (on `protein-nmr`). Existing alias `bacterial-flagellar-motor` retained on `rotary-motors`.
- **Styer verified coverage:** `styer-statistical-mechanics` covers `thermal-yardstick`, `two-state-molecule`, `random-coil`, and `entropic-spring`, but does not cover `brownian-motion` or `einstein-relation` (removed from those concepts).
- **Cross-subject note:** `engineering` (`lift`, `angle-of-attack`, `stall`, `stress`, `strain`, `youngs-modulus`, `strength`, `toughness`, `bending`, `glide-ratio`, `second-moment-of-area`, `buckling`, `stress-concentration`, `fracture-toughness`, `crack-growth`, `composite-material`) is not yet merged on `main`.
- **Source catalogue:** Do not run `python3 sources/build.py` to rebuild `sources/README.md` or `sources/subjects/*.md` inside a subject PR; rebuild after merging.
