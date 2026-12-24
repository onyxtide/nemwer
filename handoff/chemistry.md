# Handoff: chemistry

State on 24 December 2026. All 327 concepts in the chemistry map now have verified `use: "adapt"` sources, and the map is
ready for its first independent reader. Everything there is for chemistry is on this branch, `claude/project-thread-oqeico`,
in PR #13.

## Where it stands

| Part | State |
| --- | --- |
| Curriculum map, `curriculum/chemistry/` | Complete draft: 63 units, 327 concepts, 229 lessons and 63 checkpoints, from atoms to open research; 327/327 concepts carry verified `use: "adapt"` sources |
| Source records, `sources/records/` | 89 new ones (66 from `author-chemistry`, 23 added by `author-chemistry-sources`). No record of others was changed |
| Independent reader of the map | Not done. Ready for first independent reader; the map must not be merged before it |
| Lessons | None written |
| 3D models | None made. Each unit names its animal in `animal.model` |

Checks run after filling all 34 missing concept sources (24 December 2026):

- `nemwer check chemistry`: 0 errors, 154 warnings (all `map/waiting` for unmerged maps; 0 `style/long` warnings; 0
  `map/no-source` warnings; 0 concepts with empty `sources`), 1 open review (`review/map`).
- `python3 sources/build.py check`: all good, 829 records, 21 subjects, 12,481 lines in the paper lists (11 generated pages
  older than the data; rebuilt after merging, not in a subject pull request).
- `nemwer check chemistry --require reviewed`, which the pull request runs too, will fail only until the independent map
  reader has reviewed the map.

## Audit trail

- `author-chemistry`: `ca70eb84111de1029edf47bf8c40b2e2` (map draft, 66 initial source records, pre-reader repairs)
- `author-chemistry-sources`: `00aa853b498b8937f141571c7f429198` (filled all 34 remaining concept `sources` with verified
  `use: "adapt"` records, added 23 CC BY records, applied 3 minor summary-accuracy tweaks)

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

- **All 34 previously unsourced concepts now carry verified `use: "adapt"` sources** (24 December 2026, `author-chemistry-sources`).
  No concept in `curriculum/chemistry/` has `sources: []` or any non-`adapt` (`adapt-nc` / `ask-first`) source.
  - **Existing `use: "adapt"` records linked:** `wikibooks-inorganic-chemistry` (Ch 5.12 f-block and Ch 8.1 catalysis) for
    `turnover-number`, `lanthanides`, and `actinides`; `lower-chem1-general-chemistry-virtual-textbook` (Ch 17.6 and `colloids.html`)
    for `sabatier-principle`, `emulsion`, and `dyes-and-pigments`; `openstax-chemistry-older` (Chemistry 1e Ch 21.5, CC BY 4.0;
    not `openstax-chemistry-current`, which is `ask-first`) for `isotopic-tracer`; `jonsson-essential-chemistry-biochemists` for
    `metals-in-living-things`; and `henin-enhanced-sampling-molecular-dynamics` for `conformational-search`.
  - **23 new pure CC BY records added (`sources/records/*.yaml`, all `use: "adapt"`):**
    `ardila-leal-colour-synthetic-dyes`, `ay-albrecht-qsar-thyroid-ad`, `cabello-organic-chemiluminescence`,
    `cherewyk-internal-standard-lod`, `chua-tropospheric-hydroxyl-radical`, `david-molecular-representations`,
    `ezugbe-membrane-wastewater-treatment`, `favilli-mercury-speciation`, `gil-ramirez-catenanes-fifty-years`,
    `kay-rise-molecular-machines`, `khan-host-guest-complexes`, `luttens-virtual-fragment-screening`,
    `nayal-aimnet2-crystal-structure-prediction`, `ollerton-enabling-supramolecular-chemistry`,
    `pinheiro-molecular-ml-potentials`, `qin-inner-outer-sphere-co2rr`, `rosales-martinez-puupehenone-synthesis`,
    `strazewski-essence-systems-chemistry`, `tobias-self-driving-laboratories`, `vitova-actinide-5f-bonding`,
    `weller-mystery-homochirality`, `yakushev-nihonium-moscovium-chemistry`, and `ye-zinc-metalloenzymes-inhibition`.
  - **Verify before adapting:** `pinheiro-molecular-ml-potentials` is `CC-BY-3.0` (`checked_how: "publisher-deposit"` on Crossref);
    open the RSC publisher page before adapting wording. `gil-ramirez-catenanes-fifty-years` and `kay-rise-molecular-machines`
    state Creative Commons Attribution on PMC without a version number (`licence: "CC-BY"`). All 23 new paper records have
    `ai_terms: "not-checked"`.
  - **Summary accuracy tweaks applied while checking sources:**
    - `chemistry-as-data/line-notation`: `"A molecule written as a row of letters..."` -> `"A molecule written as a short string
      of text for a computer. In SMILES, ethanol is CCO."` (SMILES also uses digits and punctuation.)
    - `chemistry-as-data/molecular-fingerprint`: `"Is this group there or not?"` -> `"Is this pattern there or not?"` (accurate
      for circular and path hashed fingerprints as well as structural keys.)
    - `molecular-recognition/interlocked-molecules`: `"No bond joins the parts"` -> `"No covalent bond joins the parts"`
      (mechanical bonding holds the interlocked components together.)
- **Prior checks (`author-chemistry`, 23 December 2026):** `python3 sources/build.py retractions` checked 9,973 DOIs against 74,926
  notices (none retracted); `nemwer online --since origin/main` verified 62 of the original 66 new records live (4 external hosts
  blocked/timed out in sandbox: `allaboutbirds.org`, `discovermagazine.com`, `montereybayaquarium.org`, `ucmp.berkeley.edu`).
  Europe PMC checked `isRetracted=None` for 20 of the 23 newly added records; `chua-tropospheric-hydroxyl-radical` was opened
  directly on `acp.copernicus.org`.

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
