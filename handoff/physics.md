# Physics: handoff

State on 29 December 2026. The complete physics curriculum map is built in `curriculum/physics/` (`map.yaml` with `complete: true` plus 58 unit files: **58 units, 375 concepts, 245 lessons, 58 checkpoints**). First independent review passed 33/59 parts; all 26 `fix` items (`form-1.yaml`, `form-2.yaml`, `form-3.yaml`) have been repaired for r2 re-review.

## What is here

- `curriculum/physics/map.yaml` and 58 unit YAML files (`format: unit/1`) in course order from `measuring-the-world` through `einsteins-equation`.
- `sources/records/`: 58 live HTTP-200 verified non-paper animal story records (after r2 swapped 5 records to `popsci-ig-nobel-ducklings`, `protectthewhitedeer-argonne`, `wikipedia-magnetoreception`, `wikipedia-stochastic-resonance-neuro`, and `wikipedia-lake-baikal`). Zero outside-list papers, zero `casalbuoni-florentine-physics` reuse, zero `ask-first` records.
- `handoff/physics/` (`units-draft.txt` and `animals-draft.txt`) has been removed now that its content is converted to `curriculum/physics/`.

## Done

- Fixed all known draft faults from the earlier handoff plus all 26 r2 review fixes (adding `laser-operation` in `laser-optics` and `antiferromagnetism` + `magnetic-hysteresis` in `magnetic-materials`; aligning `fluid-singularity` with the Sep/Nov 2026 forced and unforced Navier-Stokes claims awaiting peer review and Clay validation).
  - Removed `ch-none` placeholder from `resolution-limit`.
  - Renamed `surface-tension` to `"Surface tension at work"`, and resolved all 3 merged-map title clashes (`power` -> `"Power in physics"`, `resonance` -> `"Resonance in oscillations"`, `crystal-lattice` -> `"Crystal lattices"`).
  - Updated lesson goals for `waves-in-step` and `sound-in-packets`.
  - Fixed swapped checkpoints on `describing-motion` (`"The bowl of fish at sea"`, Galileo's fish) and `special-relativity` (`"Round and round the tree"`, William James's squirrel); updated `light-and-images` (`"The reef heron's strike"`), `computational-physics` (`"Hop or run?"`), and `thermodynamics` (`"The work of horses"`).
  - Refined `muon-magnetic-moment` (precision applies to the small extra part of the muon's magnetism) and `barometric-formula` (added steady-temperature qualifier).
  - Added `short` titles (`<= 28` chars) on every lesson (`short: Checkpoint` on every checkpoint).
  - Trimmed all concept summaries to `<= 25` words and all animal stories to `<= 40` words, aligned verbatim with their opened live sources.
- Fixed cross-subject links: removed nonexistent `chemistry/unit-conversion` (keeping `mathematics/unit-conversion`), remapped `mathematics/neural-networks` -> `ai-and-machine-learning/neural-networks`.
- Disjoint animals across all 634 units (0 model collisions, 0 display-name collisions):
  - Swapped `yellowjacket` -> `yellow-paper-wasp` (`Polistes wattii`, matching The Hindu report; `paper-wasp` was already taken).
  - Disambiguated display names: `Arnold's cat` (`phase-space`), `Arcetri gecko` (`quantum-gases`), `Seagull` (`building-blocks`), `Tokamak snake` (`plasma`), `Fish` (`describing-motion`), `Duckling` (`waves`), `Yellow stingray` (`induction`).
- Cross-subject ownership notes (per `handoff/who-teaches-what.md`): Engineering owns elasticity/stress/strain/Young's modulus/bending/toughness and DC/AC circuit analysis (Kirchhoff, RC/RLC); Chemistry and Physics intentionally share five concept IDs under distinct titles (`ideal-gas-law`, `surface-tension`, `entropy`, `chemical-potential`, `glass-transition`). A dedicated QFT / relativistic QM bridge unit (Dirac equation, Feynman diagrams, renormalisation) is noted as a candidate future expansion.
- Sourced **338 of 375 concepts** from 29 live-verified `use: adapt` open textbooks and reviews (`weideman-physics-9a/9b/9c/9d/9ha/9hb/9hc`, `martin-introductory-physics-building-models`, `moore-mechanics-map`, `taylor-wheeler-spacetime-physics`, `cochran-applications-maxwells-equations`, `konijnenberg-bsc-optics`, `styer-statistical-mechanics`, `ellgen-thermodynamics-chemical-equilibrium`, `akhmerov-open-solid-state-notes`, `tougaard-semiconductor-physics`, `wilson-introduction-physical-electronics`, `chong-computational-physics`, `chong-complex-methods-sciences`, `chong-quantum-mechanics-iii`, `omta-geophysical-flows`, `wiggins-ordinary-differential-equations`, `lebl-notes-diffy-qs`, `crowell-general-relativity`, `pdg-review-particle-physics`, `nist-codata-constants-2022`, `nist-engineering-statistics-handbook`, `maes-local-detailed-balance`, `basile-lectures-quantum-gravity`).
- Left **37 of 375 concepts** honestly with `sources: []` (pending verified open textbooks/reviews we can open live) across 6 units:
  - `least-action` (6 concepts)
  - `phase-space` (7 concepts)
  - `plasma` (6 concepts)
  - `soft-matter` (5 concepts)
  - `superconductivity` (7 concepts)
  - `topological-matter` (6 concepts)

## Unchecked / next steps

- Independent map re-review (r2): `build/sheets/physics/map-r2.md` holds the 26 repaired parts (25 units + `map`). Do not edit `review.yaml` by hand.
- After merge: rebuild generated catalogue pages (`python3 sources/build.py`) and sync `handoff/animals.md` for `yellow-paper-wasp` and updated display names.
- Two animal model IDs (`baikal-seal` and `little-fire-ant`) are not in the 3D library yet (`map/unknown-animal` warning, fine to make later).
- 37 unsourced concepts above need verified open sources before writing lessons for those 6 units.
