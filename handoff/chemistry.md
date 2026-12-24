# Handoff: chemistry

State on 23 December 2026. The work stopped here because Mario is moving the project to another model.
Everything there is for chemistry is on this branch, `claude/project-thread-oqeico`, in a draft pull request.

## Where it stands

| Part | State |
| --- | --- |
| Curriculum map, `curriculum/chemistry/` | Complete draft: 63 units, 327 concepts, 229 lessons and 63 checkpoints, from atoms to open research |
| Source records, `sources/records/` | 66 new ones, mostly for the animal stories. No record of others was changed |
| Independent reader of the map | Not done. The map must not be merged before it |
| Lessons | None written |
| 3D models | None made. Each unit names its animal in `animal.model` |

Checks run after pre-reader repairs (23 December 2026):

- `uv run --no-sync nemwer check chemistry`: 0 errors, 154 warnings (all `map/waiting` for unmerged maps; all 14 `style/long`
  warnings resolved), 1 open review (`review/map`).
- `python3 sources/build.py check`: all good, 806 records (10 generated pages older than the data; rebuilt after merging, not in a
  subject pull request).
- `python3 sources/build.py retractions`: 9,973 DOIs compared against 74,926 notices; none retracted or in doubt.
- `uv run --no-sync nemwer online --since origin/main`: 62 of 66 new source records verified live with 0 errors (4 external hosts
  blocked or timed out in the sandbox: `allaboutbirds.org`, `discovermagazine.com`, `montereybayaquarium.org`, `ucmp.berkeley.edu`).
- `uv run --no-sync nemwer check chemistry --require reviewed`, which the pull request runs too, will fail only until the
  independent map reader has reviewed the map.

## Pre-reader repairs completed

- **Cross-subject duplicate titles fixed (`handoff/joining.md`):** renamed `inside-the-atom/atomic-nucleus` (`The nucleus` ->
  `The atomic nucleus`, clashing with `cell-biology/nucleus`) and `shapes-of-molecules/resonance` (`Resonance` -> `Resonance in
  molecules`, clashing with `mathematics/forced-oscillations`). Verified 0 concept title collisions across all 30 remote branches
  and 65/65 cross-subject links matching existing remote subject maps (`mathematics`, `quantum-mechanics`, `cell-biology`,
  `biology`).
- **All 14 `style/long` warnings resolved:** trimmed 13 concept summaries to 25 words or fewer and the `decorator-crab` story in
  `chemical-reactions.yaml` to 37 words.
- **Numerical and factual claims verified against primary sources and open textbooks:**
  - Verified 118 IUPAC elements, 74 per cent close packing (Wikibooks Inorganic Chemistry Ch 6), 95.63% by mass ethanol–water
    azeotrope (Peverati 13.2), nucleus size (~10^4–10^5 times narrower; qualified for hydrogen-1 having no neutrons), Avogadro's
    number (NIST CODATA 2022), ~10 °C doubling rule of thumb (Chem1 `dynamics-3.html`; tightened phrasing in `arrhenius-equation`),
    BET monolayer surface area vs tennis court / football pitch (Raja & Barron 2.3: IRMOF-13 at 1702.3 m²/g), ozone destruction
    by chlorine atoms (NOAA 2022 / EPA: thousands to >100,000), trace gases <0.1% of dry air (NASA; fixed `air-chemistry` unit
    summary from `rare gases` to `trace gases`), pH 7 at 25 °C (Young 8.5 / Chem1 `abcon-2.html`), carbon-12 atomic weight scale
    and isotopic fractionation/fingerprints (Chem1 `int-1.html`), ligand substitution rate range (Hillier & Wydrzynski 2008),
    relativity in gold/mercury (Chem1 `atpt-1.html`), electric double layer thickness (Chem1 `ec-1.html`), alloy hardening
    (Wikibooks Ch 7.2), Bartlett 1962 xenon discovery (Wikibooks Ch 9.6), and `CCO` SMILES for ethanol (PubChem CID 702).
  - Updated `calculating-molecules/exchange-correlation-functional` to match Kaplan, Levy & Perdew (2023, Sec. II: surfeit of
    approximations with no single best DFA) rather than asserting "hundreds".
  - Qualified specialist edge cases: `periodic-table/outer-electrons` (helium in group 18), `ions-and-salts/ionic-crystal`,
    `acids-and-bases/neutralisation` (salt without water), `double-bonds/pi-bond` & `e-and-z-isomers` (free twisting),
    `handed-molecules/enantiomer` (non-superimposable mirror images) & `diastereomer` (general non-mirror-image stereoisomers),
    `following-electrons/curved-arrows` (electrons generally), `molecules-and-light/rotational-spectrum` (polar molecules, nearly
    even spacings), and `searching-the-landscape/machine-learned-potential` (`quantum calculations` rather than `exact`).
- **Animal stories and `where` citations checked against primary abstracts/texts:**
  - Fixed `functional-groups.yaml` (`striped-skunk`, Wood 1990): three of the seven major compounds are thiols (`(E)-2-butene-1-thiol`,
    `3-methyl-1-butanethiol`, `2-quinolinemethanethiol`), not two.
  - Replaced the unverified secondary `page 1306` note for Kekulé's speech in `aromatic-rings.yaml` with the Crossref-verified
    report page range (`pages 1265 to 1312`).
  - Updated `where` in `separating-molecules.yaml` (`Abstract and results`, since the 29-compound count is in results) and
    `pollutants.yaml` (`Abstract and main text`, since ozone formation of 6PPD-quinone is in the main text).
- **Verified `sources` added where opened pages confirmed coverage (34 concepts remain without a chosen open book yet):**
  added `lower-chem1-general-chemistry-virtual-textbook` to `isotope-ratio`, `isotope-fractionation`, `isotopic-fingerprint`,
  `kinetic-isotope-effect`, `electrical-double-layer`, and `relativistic-effects`; `wikibooks-inorganic-chemistry` to `alloy`,
  `close-packing`, and `noble-gas-compounds`; and `raja-physical-methods-chemistry-nano-science` to `langmuir-isotherm`.

## Remaining items to watch during lesson writing

- **34 concepts still have `sources: []`** and will need open-licensed sources chosen when their lessons are written:
  actinides, calibration, chemical-space, chemiluminescence, conformational-search, convergent-synthesis,
  crystal-structure-prediction, detection-limit, dyes-and-pigments, electron-transfer-reaction, emulsion, filtration,
  host-guest-chemistry, hydroxyl-radical, interlocked-molecules, internal-standard, isotopic-tracer, lanthanides,
  line-notation, machine-learned-potential, metals-in-living-things, molecular-fingerprint, molecular-machines,
  natural-product, origin-of-homochirality, sabatier-principle, self-assembly, self-driving-laboratory, speciation,
  structure-property-model, superheavy-elements, systems-chemistry, turnover-number, water-treatment.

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
- **Links to other maps:** the ids used from physics, mathematics and biophysics were compared with the lists that those
  subjects had planned on 23 December, and all were there. They become errors if a finished map leaves one out.
- **Animals:** no two units of any subject may share one, and the check only sees what is merged. The 63 of chemistry are in the
  unit files. Peruvian booby, wild boar, American kestrel and scaly-foot snail were held in reserve and are free again.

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

1. Give the map to one independent reader, as `docs/subject-guide.md` describes: write the sheet with
   `uv run nemwer sheet chemistry map`, have it filled in by someone who didn't write the map, and record it with
   `uv run nemwer record`. Follow what it finds.
2. Compare ids and animals with the maps that have been merged by then.
3. Run `uv run nemwer check chemistry --require reviewed`, mark the pull request ready, and have it merged.
4. Write the lessons unit by unit, beginning with `matter`, one pull request for each unit. Each lesson needs its claims cited,
   three independent readers and a check of its citations.
