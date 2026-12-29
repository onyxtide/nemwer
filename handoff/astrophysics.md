# Astrophysics: where the work stands

State of 29 December 2026. The full curriculum map is built in `curriculum/astrophysics/` (`complete: true`): 44 units, 306 concepts, 156 lessons and 44 checkpoints, from the turning sky to cosmic inflation. No lesson exists yet, and independent map review has not yet been run.

## What was built

- `curriculum/astrophysics/map.yaml` (`complete: true`) and 44 unit YAML files (`format: unit/1`).
- **40** new paper/review/preprint records added via `sources/build.py record <doi>` strictly from `sources/papers/*.csv` (35 non-Springer + 5 Springer Nature with live HTTP-200 PMC mirror URLs: `bond`, `chevance`, `euclid`, `pons`, `turbet`).
- **74** new non-journal source records added in `sources/records/` (verified live HTTP 200 on 29 December 2026): open/public-domain books (`strabo-geography-volume-3`, `chambers-vestiges-natural-history-creation`), NASA/ESA/ALMA/university/museum pages, and CC-BY-SA-4.0 Wikipedia articles.
- Removed `sources/records/bono-cepheids-distance-indicators-stellar.yaml` (not on `origin/main`; Springer Nature DOI `10.1007/s00159-024-00153-0` with no PMC mirror).
- Dropped from concept `sources:` the 18 draft papers not present in `sources/papers/*.csv`, the 6 missing shorthand records (`BE`, `BI`, `CD`, `CP`, `KA`, `MB`), and the 25 Springer Nature papers without a PMC mirror; replaced gaps with verified live non-journal sources (0 concepts left without a source, 0 CC BY-SA + NC mixes).

## Checks and updates completed

- **Word limits:** All 4 stories over 40 words (`light-leaving-a-star`, `exploding-stars`, `crowds-of-stars`, `not-fooling-ourselves`) and all 4 concept summaries at 26 words (`asymptotic-giant-branch`, `excitation-and-ionisation`, `specific-intensity`, `gamma-ray-burst-afterglows`) were trimmed cleanly (all stories ≤ 39 words, all summaries ≤ 25 words).
- **Animal stories:** Every unit's animal is unique across all 711 merged unit animals on `main` and all 32 planned `bioinformatics` animals. Every story and `where:` note was verified against a live HTTP-200 non-journal source (`olm` unsupported ending removed; `fire-beetle` avoids the 1924/1925 Coalinga date conflict; `red-fox` omits methane; `whooper-swan`, `little-egret`, `goby`, `brown-trout` note source wording accurately).
- **Late-2026 factual updates:**
  - `black-hole-mergers`: updated to **490** signals through **GWTC-6.0** (LIGO Lab Caltech release, 16 December 2026).
  - `early-galaxies`: updated to **MoM-z14** (~280 Myr after the Big Bang; NASA Science release, 28 January 2026).
  - `time-domain-surveys`: updated for the start of Rubin Observatory's 10-year LSST in June 2026 (Rubin release, 30 June 2026).
  - `fast-blue-optical-transients`: notes **AT2024wpp** ("the Whippet") black-hole accretion interpretation while keeping FBOT origins hedged (UC Berkeley release, 16 December 2025).
  - `evolving-dark-energy`, `s8-tension`, `hubble-tension`, `pulsar-timing-arrays`: hedged to match 2025–2026 status (DESI DR2, KiDS-Legacy vs DES Y6, TDCOSMO-2026, IPTA DR3 ongoing).
  - `neutron-stars`: roughly 20 to 25 km wide.
- **Cross-subject links:** Fixed `mathematics/classification` → `ai-and-machine-learning/classification` (foundations). All 4 `chemistry/`, 100 `physics/`, 14 `quantum-mechanics/`, and 34 `mathematics/` refs match merged maps with zero level mismatches. The 13 `space-science/` refs remain `map/waiting` warnings until `space-science` merges. All 9 IDs promised to `space-science` are preserved (`star-colours`, `starlight-spectra`, `fusion-in-the-sun`, `stellar-temperature`, `hydrostatic-equilibrium`, `proton-proton-chain`, `cno-cycle`, `planet-migration` [advanced], `cosmic-ray-acceleration`).
- **Incoming `physics` refs:** Added `black-hole` alias on `event-horizon` and `gravitational-wave` alias on `gravitational-wave-strain` (`missing-mass` already has `dark-matter`).

## Notes / pre-existing caveats

- Ten pre-existing Springer Nature records on `main` are still referenced by `curriculum/astrophysics/` without PMC links (`abbott-gravitational-wave-prospects`, `amaro-seoane-astrophysics-lisa`, `arcones-origin-elements`, `garcia-asteroseismology-solar-type-stars`, `matteucci-chemical-evolution-milky-way`, `metzger-kilonovae`, `muller-core-collapse-supernovae`, `noebauer-monte-carlo-radiative-transfer`, `petroff-fast-radio-bursts`, `shah-hubble-constant`); left untouched per `AGENTS.md` (don't modify others' records).
- `openstax-astronomy-older`, `nasa-science-website`, and `nasa-black-hole-spin-iron-line` carry `ai_terms: "unclear"` and should follow `sources/README.md` NASA/OpenStax rules when writing lessons. The current OpenStax *Astronomy 2e* (`ask-first`) and CK-12 are not used anywhere.
- Draft files in `handoff/astrophysics/` remain in place until the map PR is merged.

## Next steps

1. Run independent map review (`docs/subject-guide.md#independent-readers`) and apply any revisions.
2. Merge PR for `curriculum/astrophysics/` and rebuild generated source pages (`python3 sources/build.py`).
3. Verify each concept summary line-by-line against primary textbook/paper sections as lessons are written, starting with `turning-sky`.
