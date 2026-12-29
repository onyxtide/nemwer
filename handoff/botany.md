# Handoff: botany

State on 2026-12-29. The complete curriculum map is built in `curriculum/botany/` (`map.yaml` with `complete: true` and 45 unit YAML files), with 86 new source records in `sources/records/`. No lesson has been written yet, and an independent map review (`review.yaml`) is still to be done.

| What | Where | State |
|---|---|---|
| Curriculum map: 45 units, 278 concepts, 136 lessons, 45 checkpoints | `curriculum/botany/map.yaml` and 45 unit files | Built, passes `check_maps` with 0 errors and 0 flags |
| 41 listed paper source records (37 from draft + 4 bonus Tier 1 from `sources/papers/botany.csv`) | `sources/records/` | Added, verified via Europe PMC / OpenAlex / live publisher pages, passes `sources/build.py check` |
| 45 animal story reference records | `sources/records/` | Added from live HTTP-200 non-paper references (zero outside-list papers) |
| Independent map review | `curriculum/botany/review.yaml` | Not yet run (`nemwer sheet botany map`) |

## Key decisions and changes from the Dec 23 draft

- **Strict paper-list compliance (27 Dec 2026 rule):** 89 papers from the Dec 23 draft were NOT in `sources/papers/*.csv` and were NOT recorded. Concepts whose only sources were unlisted papers were re-sourced to verified open records already in `sources/records/` (notably live Kimball Biology pages, Croce 2024, Ngou 2022, Shen 2023, Dalzell 2019, Endara 2023) where confirmed, and left `sources: []` otherwise (33 concepts).
- **Animal stories:** All 45 unit animal stories were verified directly against live HTTP-200 non-paper pages (Smithsonian National Zoo, USGS, NPS, RHS, Woodland Trust, Linnean Society, NHM London, San Diego Zoo, BBG, USU Extension, UKY Entomology, UBC Zoology, University of Tokyo, Uni Würzburg, Indiana University, University of Aberdeen, SICB, North East Museums, Wikisource, Wikipedia, etc.) and rewritten to stay strictly within what each source explicitly states (`<= 40` words each).
- **Animal swap:** `yabby` was swapped to `spruce-budworm` (from the free list in `handoff/animals.md`) for `how-a-plant-builds-itself` so every animal story relies on a verified live source without unlisted papers. `handoff/animals.md` was updated accordingly. `how-a-flower-is-made` uses `model: hummingbird`, `name: Hummingbird` (distinct from `biochemistry`'s `ruby-throated-hummingbird`).
- **Cross-subject references:** Updated 18 moved `biology/*` references to `ecology/*` and `microbiology-and-immunology/*`, and `biology/allometry` to `biology/allometric-growth`. Added `botany/chemical-defence` as an alias on `specialised-metabolites` and `botany/plant-immunity` as an alias on `effector-triggered-immunity` to satisfy existing links from `ecology` and `microbiology-and-immunology`. Eight `map/taught-twice` title collisions were resolved by giving botany distinct titles (and adding `related:` links to `ecology/forest-layers` and `ecology/forest-carbon`).
- **Reused existing DOI records:** `bogdziewicz-mast-seeding`, `cleland-phenology-community-assembly`, `dudney-interacting-disturbances-forest-ecosystems`, `endara-plant-chemical-defenses`.
- **Tightened summaries:** All 278 concept summaries are `<= 25` words, in British spelling, with honest qualifiers on open or model-based claims (`c4-evolution`, `rise-of-flowers`, `fossils-and-clocks`, `height-limits`, `plant-extinction`, `haustorium`, `counting-plants`, `fungal-networks`, `plant-learning-claims`, `sound-and-vibration`, `allelopathy`, `defence-priming`).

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

1. Run an independent map review (`uv run nemwer sheet botany map`) by a reviewer who did not author the map, apply edits, and record `curriculum/botany/review.yaml`.
2. Add verified open sources for the 33 concepts currently left `sources: []`.
3. Note 8 `map/waiting` warnings for concepts in not-yet-merged maps (`biophysics`: `diffusion`, `flow-through-a-tube`, `light-absorption`, `osmotic-pressure`, `power-amplification`, `structural-colour`; `neuroscience`: `action-potential`).
4. Write lessons unit by unit starting with `what-plants-need`, opening every cited source claim first. Remember: never mix CC BY-SA with CC BY-NC sources, check page licences in Bellairs (13 pages unlabelled) and image licences in Briggs (some NC), and give no doses, medical advice, or step-by-step experiments.
5. Rebuild catalogue pages (`python3 sources/build.py`) after merging.
