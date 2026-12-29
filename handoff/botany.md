# Handoff: botany

State on 2026-12-29 (round 3). The complete curriculum map is built in `curriculum/botany/` (`map.yaml` with `complete: true` and 45 unit YAML files), with 88 new source records in `sources/records/`. Round-2 independent review (`39/46` passed incl. `map`) is recorded in `curriculum/botany/review.yaml`; all 7 remaining `fix` items have been addressed and queued in `build/sheets/botany/map-r3.md`. No lesson has been written yet.

| What | Where | State |
|---|---|---|
| Curriculum map: 45 units, 281 concepts, 137 lessons, 45 checkpoints | `curriculum/botany/map.yaml` and 45 unit files | Round 3 repaired; 0 errors, 0 flags |
| 41 listed paper source records (37 from draft + 4 bonus Tier 1 from `sources/papers/botany.csv`) | `sources/records/` | Added, verified via Europe PMC / OpenAlex / live publisher pages, passes `sources/build.py check` |
| 47 non-paper reference records (45 animal stories + `wikipedia-c4-carbon-fixation` + `wikipedia-carbon-13`) | `sources/records/` | Added from live HTTP-200 non-paper references (zero outside-list papers) |
| Independent map review | `curriculum/botany/review.yaml` | 39/46 passed in r2 (incl. `map`); 7 queued for r3 (`build/sheets/botany/map-r3.md`) |

## Key decisions and changes

- **Strict paper-list compliance (27 Dec 2026 rule):** 89 papers from the Dec 23 draft were NOT in `sources/papers/*.csv` and were NOT recorded. Concepts whose only sources were unlisted papers were re-sourced to verified open records already in `sources/records/` (notably live Kimball Biology pages, Croce 2024, Ngou 2022, Shen 2023, Dalzell 2019, Endara 2023, `wikipedia-carbon-13`, `wikipedia-c4-carbon-fixation`) where confirmed, and left `sources: []` otherwise (32 concepts).
- **Round-3 review repairs (7 items):**
  - `plants-on-the-move`: qualified `solar-tracking` and Lesson 3 goal (some track light directly; young sunflowers combine light with their inner clock).
  - `friends-and-enemies`: updated `berckx-root-lumps.yaml` volume `9` -> `10`.
  - `meet-the-plant-kingdom`: updated `lopez-restrepo-cycads.yaml` volume `7` -> `8` and author `Pablo de Jesús Suarez Moo`; matched `Brachiosaurus` Wikipedia wording (`without further oral processing`).
  - `tissues-and-organs`: reframed celery question and Lesson 1 goal (outer collenchyma strings vs deeper vascular bundles); confirmed `schweingruber-plant-stem.yaml` CC BY 4.0 directly on OAPEN (`own-site`).
  - `c4-and-cam`: added verified `wikipedia-carbon-13` (`carbon-fingerprint`) and `wikipedia-c4-carbon-fixation` (`c4-evolution`, at least 62 origins across 19 plant families).
  - `the-physics-of-shape`: fixed `Heliconius erato` common name (`Red passionflower butterfly`), `flower-shape choices` (not colour), `frontiers-news-butterfly-leaf-shape.yaml` author (`Frontiers Communications`), and `elastic energy` in `snap-and-burst`.
  - `memory-of-winter`: updated `winter-moth` story (`Dutch`, ongoing `are evolving`, spring temperature trigger, genetically controlled timing) and `where: "Section 'Life cycle'"`.
- **Round-2 review repairs (16 items):**
  - Split bundled concepts: `daily-movements` -> `daily-movements` (nyctinasty) + `solar-tracking` (heliotropism); `plants-that-steal` -> `plants-that-steal` (parasitic) + `trapping-prey` (insect-trapping); `plant-regeneration` -> `plant-regeneration` (wound repair/callus) + `grafting` (vascular reconnection; split into `veins-and-regeneration` and `grafts-and-useful-deaths`).
  - Replaced blocked/weak/off-topic animal sources and swapped `yabby` -> `spruce-budworm`, `cactus-moth` -> `cicada`, `cabbage-white` -> `winter-moth`, `trigonotarbid` -> `pea-leaf-weevil` (updated `handoff/animals.md`). Fixed `uky-japanese-beetle.yaml` author order and dropped unsupported `"C-shaped"` and `"cricket"` claims (`model: cricket` uses `name: "Insect prey"` to match Würzburg 2020 press release).
  - Added photosynthesis cross-subject links (`related:`) to `biochemistry/photosystems`, `water-splitting`, `z-scheme`, `photophosphorylation`, `calvin-cycle`, `photorespiration`, and `feeding-rubisco` across `a-leaf-at-work`, `c4-and-cam`, `a-leaf-in-numbers`, and `rebuilding-photosynthesis`.
- **Cross-subject references:** Updated 18 moved `biology/*` references to `ecology/*` and `microbiology-and-immunology/*`, and `biology/allometry` to `biology/allometric-growth`. Added `botany/chemical-defence` as an alias on `specialised-metabolites` and `botany/plant-immunity` as an alias on `effector-triggered-immunity`. Eight `map/taught-twice` title collisions resolved.
- **Reused existing DOI records:** `bogdziewicz-mast-seeding`, `cleland-phenology-community-assembly`, `dudney-interacting-disturbances-forest-ecosystems`, `endara-plant-chemical-defenses`.
- **Tightened summaries:** All 281 concept summaries are `<= 25` words, in British spelling.

## Concepts left `sources: []` (32)

These concepts need verified open sources from `sources/papers/*.csv` or open textbooks before lessons are written:

- `starch-for-the-night`, `floral-symmetry`, `aba-signalling`, `cold-acclimation`
- `fungal-networks`, `carnivorous-plants`, `cost-of-carnivory`, `local-adaptation`, `leaf-economics`
- `nurse-plants`, `plant-coexistence`, `plant-extinction`, `stomatal-models`, `growth-analysis`
- `vulnerability-curves`, `hydraulic-safety-margin`, `optimal-stomata`, `how-drought-kills`, `height-limits`
- `carbon-dioxide-and-forests`, `mechanical-feedback`, `spiral-models`, `genome-size`, `whole-genome-duplication`
- `counting-touches`, `sound-and-vibration`, `plant-learning-claims`, `first-flower`, `plant-phylogenomics`
- `diversification-rates`, `nodulation-evolution`, `nitrogen-fixing-cereals`

## Next steps

1. Complete round-3 independent review of `build/sheets/botany/map-r3.md` (7 parts).
2. Add verified open sources for the 32 concepts currently left `sources: []`.
3. Note 8 `map/waiting` warnings for concepts in not-yet-merged maps (`biophysics`: `diffusion`, `flow-through-a-tube`, `light-absorption`, `osmotic-pressure`, `power-amplification`, `structural-colour`; `neuroscience`: `action-potential`).
4. Write lessons unit by unit starting with `what-plants-need`, opening every cited source claim first. Remember: never mix CC BY-SA with CC BY-NC sources, check page licences in Bellairs (13 pages unlabelled) and image licences in Briggs (some NC), and give no doses, medical advice, or step-by-step experiments.
5. Rebuild catalogue pages (`python3 sources/build.py`) after merging.
