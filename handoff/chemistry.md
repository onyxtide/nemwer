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

Checks run on 23 December 2026:

- `uv run nemwer check chemistry`: no errors, 168 warnings, 1 open review (the map itself).
  154 warnings only say that the map of another subject isn't merged yet. The other 14 are summaries or stories that are
  1 to 3 words longer than the advice.
- `python3 sources/build.py check`: all good, 804 records. It says that 10 generated pages are older than the data. Those
  are rebuilt after merging, not in a subject's pull request.
- `uv run nemwer check chemistry --require reviewed`, which the pull request runs too, will fail until the map has been read.
- `uv run pytest` was not run, because nothing in `tools/` changed. `uv run nemwer online` was not run.

## Not checked, so don't rely on it

- **The summaries of the concepts.** They were written from general knowledge. The rule is never to write a claim from memory,
  so each one still has to be compared with a source. Look first at those with numbers, such as 118 elements, 74 per cent
  (close packing), 96 per cent (alcohol), the size of a nucleus, "ten degrees often double it", "hundreds of
  approximations", and the two comparisons in the unit `surfaces` with a football pitch and a tennis court.
- **The `sources` of the concepts.** They were matched from the tables of contents of the books. The pages were not opened
  one by one. 39 concepts have none, because no open source for them has been chosen yet:
  actinides, alloy, calibration, chemical-space, chemiluminescence, conformational-search, convergent-synthesis,
  crystal-structure-prediction, detection-limit, dyes-and-pigments, electron-transfer-reaction, emulsion, filtration,
  host-guest-chemistry, hydroxyl-radical, interlocked-molecules, internal-standard, isotope-ratio, isotopic-fingerprint,
  isotopic-tracer, kinetic-isotope-effect, langmuir-isotherm, lanthanides, line-notation, machine-learned-potential,
  metals-in-living-things, molecular-fingerprint, molecular-machines, natural-product, origin-of-homochirality,
  sabatier-principle, self-assembly, self-driving-laboratory, speciation, structure-property-model, superheavy-elements,
  systems-chemistry, turnover-number, water-treatment.
- **The final wording of the animal stories.** Each story was built on a source that was opened, often only its abstract or an
  excerpt. The texts were shortened afterwards and not compared again.
- **Kekulé's speech** (unit `aromatic-rings`): page 1306 comes from another work that cites it, not from the page itself.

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

1. Compare the summaries with the sources, correct them, and fill in `sources` where a good open one exists.
2. Compare each animal story with its source once more.
3. Give the map to one independent reader, as `docs/subject-guide.md` describes: write the sheet with
   `uv run nemwer sheet chemistry map`, have it filled in by someone who didn't write the map, and record it with
   `uv run nemwer record`. Follow what it finds.
4. Compare ids and animals with the maps that have been merged by then.
5. Run `uv run nemwer check chemistry --require reviewed`, mark the pull request ready, and have it merged.
6. Write the lessons unit by unit, beginning with `matter`, one pull request for each unit. Each lesson needs its claims cited,
   three independent readers and a check of its citations.
