# Handoff: chemistry

State on 29 December 2026. All outside-list paper records and Dec 24 independent review fixes for the chemistry map have been
resolved on branch `claude/project-thread-oqeico` (PR #13). The map is ready for re-review of the 54 touched parts.

## Where it stands

| Part | State |
| --- | --- |
| Curriculum map, `curriculum/chemistry/` | 63 units, 327 concepts, 229 lessons and 63 checkpoints; 315/327 concepts (96.3%) carry verified `use: "adapt"` sources, 12 are left empty (`sources: []`) |
| Source records, `sources/records/` | 108 unique records used (45 concept, 63 animal); 0 outside-list papers; 0 non-`adapt` concept sources |
| Independent reader of the map | Dec 24 review completed (`review.yaml`, untouched by hand); 54 units touched by source/review fixes need re-review via `nemwer sheet chemistry map` |
| Lessons | None written |
| 3D models | None made. Each unit names its animal in `animal.model` |

## 29 December 2026 cleanup (outside-list papers + Dec 24 review fixes)

- **28 concept sources cleaned** (plus 3 extra flagged by `sources/build.py check`):
  - **16 concepts filled** with verified, HTTP-200 `use: "adapt"` sources (listed papers `de-la-vega-hernandez-molecular-pumpkins`
    `10.3389/frym.2026.1768077`, `feringa-molecular-machines-nanocar` `10.3389/frym.2023.1275644`,
    `kordala-zeolite-properties` `10.3390/molecules29051069` / `PMC10935046`; existing `bellouin-bounding-global-aerosol-radiative`,
    `lower-chem1-general-chemistry-virtual-textbook`, `morsch-organic-chemistry`; US government public-domain
    `epa-method-200-7`, `epa-method-3200`, `nist-engineering-statistics-handbook`, `cdc-how-water-treatment-works`,
    `noaa-csl-methane-oh-2026`; CC BY / CC BY-SA open texts `chasteen-chemiluminescence`, `kaslan-chem210-general-chemistry`,
    `wikibooks-advanced-inorganic-chemistry`, `wikibooks-structural-biochemistry`).
  - **3 concepts trimmed** to their existing verified `adapt` source (`chemistry-as-data` -> `david-molecular-representations`,
    `heavy-elements` -> `wikibooks-inorganic-chemistry`, `colour-and-dyes` -> `lower-chem1-general-chemistry-virtual-textbook`).
  - **12 concepts honestly left empty (`sources: []`)** where no listed `chemistry.csv` paper or clean `adapt` open textbook was
    found: `chemistry-as-data/chemical-space`, `chemistry-as-data/self-driving-laboratory`, `heavy-elements/superheavy-elements`,
    `light-and-orbitals/photoredox-catalysis`, `molecular-recognition/self-assembly`,
    `molecular-recognition/interlocked-molecules`, `molecular-recognition/systems-chemistry`,
    `one-handed-synthesis/origin-of-homochirality`, `planning-a-synthesis/convergent-synthesis`,
    `searching-the-landscape/conformational-search`, `searching-the-landscape/machine-learned-potential`,
    `searching-the-landscape/crystal-structure-prediction`.
- **48 animal stories moved off outside-list papers** onto verified, HTTP-200 non-paper sources (`is_paper == False`,
  0 new animals needed, 0 stories >40 words; `double-bonds` reuses existing `roberts-basic-principles-organic-chemistry`,
  `air-chemistry` adds `noaa-csl-dms-clouds-2021` for DMS-to-clouds). All replaced chemistry-only outside-list records
  (plus orphaned `butler-north-icelandic-shelf-shells.yaml` and `schultz-kekule-celebration.yaml`) were deleted.
- **Note on Springer Nature / unavailable narrow details:** `air-chemistry` (`blue-petrel`) drops `"16 of 20 chicks"`
  (only in Bonadonna 2006) for UC Davis DMS-foraging + NOAA CSL clouds; `counting-states` (`midge`) drops 2021 light+sound
  cycling (only in Springer Nature paper without PMC) for Yale Scientific 2015 thermodynamics/temperature/pressure.
- **Dec 24 independent review fixes applied:**
  - Concept qualifiers tightened in `periodic-table/groups-and-periods`, `chemical-names/structural-formula`,
    `chemical-names/naming-salts`, `electrons-in-atoms/electron-affinity`, `catalysts/turnover-number`,
    `colour-and-dyes/beer-lambert-law`, `carbonyl-chemistry/acetals-and-imines`, `solving-structures/spin-spin-coupling`,
    `maps-of-phases/raoults-law`, `air-chemistry/ozone-layer`, `pollutants/bioaccumulation`, `pollutants/water-treatment`,
    `green-chemistry/atom-economy`, `finding-traces/calibration-curve`, `finding-traces/internal-standard`,
    `coordination-compounds/high-spin-and-low-spin`.
  - Accessible/fixed story sources: `periodic-table` -> `shubinlab-tiktaalik`, `carbon-skeletons` -> `cotton-motm-muscone`,
    `chemistry-as-data` -> `nps-romo-clarks-nutcracker`, `finding-traces` (`eaton-turkey-vulture-smell` updated to live Bay
    Nature URL; softened `"mistake it for"`), `heavy-elements` (`"He argued that..."`, fur picks up gold-bearing sand),
    `aromatic-rings` (blocked Berichte DOI swapped to Ovid Strunz 1993).
  - Updated `chemical-equilibrium` (`Paul and Tatyana Ehrenfest`), `chemical-names` (`adult male Campbell's monkeys`),
    `catalysts` (`up to 100 °C`), `ions-and-salts` (sodium alongside toxin adsorption), `planning-a-synthesis` (`Czechoslovakia`,
    `jars`), `maps-of-phases` (`glycerol-rich body fluid`), `coordination-compounds` (1869, four species, ~6% copper).

## Agreements with other subjects

- **Biophysics** links to these seven ids, so they must not change: `hydrogen-bond`, `dispersion-force`, `entropy`,
  `gibbs-free-energy`, `activation-energy`, `surface-tension`, `ph-scale`.
- **Physics:** chemistry keeps `atomic-nucleus`, `isotope` and `liquid-crystal`. Both subjects keep `ideal-gas-law`,
  `surface-tension`, `entropy`, `chemical-potential` and `glass-transition`, each from its own side, and chemistry gives them
  titles about chemistry. Chemistry only links to `bragg-diffraction`, `partition-function`, `latent-heat`,
  `measurement-uncertainty`, `microstate` and `monte-carlo-simulation`.
- **Left to others:** proteins, enzymes and metabolism (biochemistry), how medicines act (pharmacology), batteries and fuel
  cells as technology (engineering), quantum theory itself (quantum mechanics), diffusion and the hydrophobic effect
  (biophysics), osmosis (cell biology).
- **Links to other maps:** cross-subject ids link to physics, mathematics, biophysics and marine-biology (`map/waiting` until
  those maps are merged).
- **Animals:** 63 unique animals in `curriculum/chemistry/`. Peruvian booby, wild boar, American kestrel and scaly-foot snail
  were held in reserve and are free again.

## What to know about the sources

- Good for CC BY-SA lessons, general chemistry: Lower (Chem1), Hutchinson, Young, Eames. Compare the data values in Chem1 with a
  second source. Take constants from `nist-codata-constants-2022`.
- Organic: Morsch, but leave out pages 1.2, 24.8, 26.12, 27.2 and the summary of chapter 1 (NonCommercial). The summary of chapter
  15 and page 30.0 show no licence. Shea and Punniyamurthy for synthesis.
- Inorganic: Landskron, Barron, the Wikibook. Vallance on symmetry can be cited but not adapted, because its licence was only
  seen in an index.
- Physical: DeVoe, Ellgen, Crittenden, and Peverati in the LibreTexts edition only.
- Measuring: Raja and Barron. In Van Bramer, 16 of 48 pages show no licence.
- NonCommercial lessons only: Harvey, Soderberg, Boyd, Ge. Never mix one with a CC BY-SA source in a lesson.
- `openstax-chemistry-current` is marked `ask-first`. Its record says what was asked.
- Many of these books hold lab procedures. Lessons explain why a reaction works and leave the procedure out.
- Turacin, the red pigment in the unit `coordination-compounds`, gets its colour mainly from its ring and not from the
  d orbitals of copper. The lesson `why-gems-are-red-or-green` should say so.

## Next steps, in order

1. Have an independent reader review the 54 touched parts of the map: write the sheet with `uv run nemwer sheet chemistry map`,
   have it filled in by someone who didn't edit those units, and record it with `uv run nemwer record`.
2. Re-run `uv run nemwer check chemistry --require reviewed` after merging with the latest `main`, then merge PR #13.
3. Fill the 12 empty concept slots as suitable listed `chemistry.csv` papers or `use: "adapt"` open textbooks are catalogued,
   and write lessons unit by unit starting with `matter`.
