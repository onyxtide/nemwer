# Handoff: botany

State on 2026-12-29 (round 2). The complete curriculum map is built in `curriculum/botany/` (`map.yaml` with `complete: true` and 45 unit YAML files), with 86 new source records in `sources/records/`. Round-1 independent review (`30/46` passed) is recorded in `curriculum/botany/review.yaml`; all 16 `fix` items (`15` units + `map`) have been addressed and queued in `build/sheets/botany/map-r2.md`. No lesson has been written yet.

| What | Where | State |
|---|---|---|
| Curriculum map: 45 units, 281 concepts, 137 lessons, 45 checkpoints | `curriculum/botany/map.yaml` and 45 unit files | Round 2 repaired; 0 errors, 0 flags |
| 41 listed paper source records (37 from draft + 4 bonus Tier 1 from `sources/papers/botany.csv`) | `sources/records/` | Added, verified via Europe PMC / OpenAlex / live publisher pages, passes `sources/build.py check` |
| 45 animal story reference records | `sources/records/` | Added from live HTTP-200 non-paper references (zero outside-list papers) |
| Independent map review | `curriculum/botany/review.yaml` | 30/46 passed in r1; 16 queued for r2 (`build/sheets/botany/map-r2.md`) |

## Key decisions and changes

- **Strict paper-list compliance (27 Dec 2026 rule):** 89 papers from the Dec 23 draft were NOT in `sources/papers/*.csv` and were NOT recorded. Concepts whose only sources were unlisted papers were re-sourced to verified open records already in `sources/records/` (notably live Kimball Biology pages, Croce 2024, Ngou 2022, Shen 2023, Dalzell 2019, Endara 2023) where confirmed, and left `sources: []` otherwise (33 concepts).
- **Round-2 review repairs (16 items):**
  - Split bundled concepts: `daily-movements` -> `daily-movements` (nyctinasty) + `solar-tracking` (heliotropism); `plants-that-steal` -> `plants-that-steal` (parasitic) + `trapping-prey` (insect-trapping); `plant-regeneration` -> `plant-regeneration` (totipotency/wound repair) + `grafting` (vascular reconnection).
  - Replaced blocked/weak/off-topic animal sources: `hawkmoth` (`wikipedia-angraecum-sesquipedale`, 1903 discovery by Rothschild & Jordan), `grasshopper` (`eurekalert-mimosa-pudica-2022`, Saitama University release), `brachiosaurus` (`wikipedia-brachiosaurus`), `treeshrew` (`wikipedia-nepenthes-rajah`), `white-rhinoceros` (`wikipedia-white-rhinoceros`, carbon-isotope teeth analysis), `spruce-budworm` (`wikipedia-eastern-spruce-budworm` canonical URL + `Pest of forests` section). Fixed `uky-japanese-beetle.yaml` author order (`Daniel A. Potter, Michael F. Potter, Lee H. Townsend`) and dropped unsupported `"C-shaped"` and `"cricket"` claims (`model: cricket` uses `name: "Insect prey"` to match Würzburg 2020 press release).
  - On-topic animal swaps (free list / checked disjoint): `cactus-moth` -> `cicada` (`a-leaf-in-numbers`, evaporative cooling), `cabbage-white` -> `winter-moth` (`memory-of-winter`, budburst timing), `trigonotarbid` -> `pea-leaf-weevil` (`wheat-that-feeds-itself`, *Rhizobium* nodule feeding). Returned `cactus-moth`, `cabbage-white`, `trigonotarbid` and `yabby` (`-> spruce-budworm`) to `handoff/animals.md`.
  - Fixed scientific precision: `wind-pollination` (conifers bear cones), `fast-movers` (pulvinus vs whole-leaf timing), `helpers-at-the-roots` (most legumes), `race-for-light` (support tissue, often wood), `what-is-a-plant` (nearly all photosynthetic), `flowering-plants` (land-plant species), `xylem` (tapered tracheids with pits), `root-anatomy` (monocot pith), `signs-of-hunger` (older leaves yellow first on N deficiency), `nitrogen-for-plants` (on their own), `leaf-senescence` (in an orderly way), `c4-photosynthesis` (typically), `greening` (eudicot seedlings hook), `shade-avoidance` (sun-loving), `photoperiodism` (or much earlier), `embryo-patterning` (PIN7 upward then PIN1 downward), `leaf-conductance`, `leaf-energy-balance`, `photosynthesis-model` (C3), `growth-analysis` (before self-shading), `postman-butterfly` (flower-learning vs leaf-shape tests + hypothesis hedge), `flc-silencing` (Arabidopsis/Brassicaceae vs cereals), `counting-touches` (calcium for two, hormone signals for digestion), `tumbling-flower-beetle` (of flowering plants), `first-flower` (spiral carpels, contested).
  - Added photosynthesis cross-subject links (`related:`) to `biochemistry/photosystems`, `water-splitting`, `z-scheme`, `photophosphorylation`, `calvin-cycle`, `photorespiration`, and `feeding-rubisco` across `a-leaf-at-work`, `c4-and-cam`, `a-leaf-in-numbers`, and `rebuilding-photosynthesis` (without breaking passed seals on `a-leaf-at-work` or `rebuilding-photosynthesis`).
- **Cross-subject references:** Updated 18 moved `biology/*` references to `ecology/*` and `microbiology-and-immunology/*`, and `biology/allometry` to `biology/allometric-growth`. Added `botany/chemical-defence` as an alias on `specialised-metabolites` and `botany/plant-immunity` as an alias on `effector-triggered-immunity`. Eight `map/taught-twice` title collisions resolved.
- **Reused existing DOI records:** `bogdziewicz-mast-seeding`, `cleland-phenology-community-assembly`, `dudney-interacting-disturbances-forest-ecosystems`, `endara-plant-chemical-defenses`.
- **Tightened summaries:** All 281 concept summaries are `<= 25` words, in British spelling.

## Concepts left `sources: []` (33)

These concepts need verified open sources from `sources/papers/*.csv` or open textbooks before lessons are written:

- `starch-for-the-night`, `carbon-fingerprint`, `floral-symmetry`, `aba-signalling`, `cold-acclimation`
- `fungal-networks`, `carnivorous-plants`, `cost-of-carnivory`, `local-adaptation`, `leaf-economics`
- `nurse-plants`, `plant-coexistence`, `plant-extinction`, `stomatal-models`, `growth-analysis`
- `vulnerability-curves`, `hydraulic-safety-margin`, `optimal-stomata`, `how-drought-kills`, `height-limits`
- `carbon-dioxide-and-forests`, `mechanical-feedback`, `spiral-models`, `genome-size`, `whole-genome-duplication`
- `counting-touches`, `sound-and-vibration`, `plant-learning-claims`, `first-flower`, `plant-phylogenomics`
- `diversification-rates`, `nodulation-evolution`, `nitrogen-fixing-cereals`

## Next steps

1. Complete round-2 independent review of `build/sheets/botany/map-r2.md` (16 parts).
2. Add verified open sources for the 33 concepts currently left `sources: []`.
3. Note 8 `map/waiting` warnings for concepts in not-yet-merged maps (`biophysics`: `diffusion`, `flow-through-a-tube`, `light-absorption`, `osmotic-pressure`, `power-amplification`, `structural-colour`; `neuroscience`: `action-potential`).
4. Write lessons unit by unit starting with `what-plants-need`, opening every cited source claim first. Remember: never mix CC BY-SA with CC BY-NC sources, check page licences in Bellairs (13 pages unlabelled) and image licences in Briggs (some NC), and give no doses, medical advice, or step-by-step experiments.
5. Rebuild catalogue pages (`python3 sources/build.py`) after merging.
