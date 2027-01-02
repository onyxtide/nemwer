# Handoff: quantum mechanics

State on 25 December 2026. The map is on `main`, and the first unit has all its lessons.

## In short

- The curriculum map is written in full: **33 units, 184 concepts, 154 lessons**, from foundations to expert, with **75 new source records** on this branch.
- **First independent map review completed** (`qm-reader-1`, `qm-reader-2`): **12 units `ok`** (`waves-of-matter`, `the-wave-function`, `schrodingers-equation`, `from-quantum-to-classical`, `spin`, `linked-at-a-distance`, `molecules`, `light-photon-by-photon`, `quantum-tricks-of-life`, `every-way-at-once`, `quantum-meets-relativity`, `what-it-means`) and **21 units + `map` marked `fix`**.
- **Wave 2 repairs applied** (`author-qm`) to all 21 `fix` units + `map` (plus `related:` cross-link fixes on `light-photon-by-photon` and `molecules`, keeping their `ok` seals intact).
- **Second independent map review completed** (`reader-qm-2`, `ae41085`): **13 `ok`** (12 units + `map`: `packets-of-light`, `through-the-wall`, `the-language-of-states`, `the-quantum-swing`, `hydrogen`, `nearly-solved`, `the-fine-print-of-atoms`, `atoms-and-light`, `scattering`, `nothing-is-alone`, `quantum-fields`, `order-chaos-and-memory`, and `map`) and **9 units marked `fix`** (`first-look`, `colours-of-atoms`, `place-and-motion`, `trapped`, `particles-without-names`, `symmetry`, `fields-and-phases`, `crowds`, `reality-checks`).
- **9-unit surgical repair applied** (`author-qm-2`, `47c653e`) to those 9 `fix` units without touching `review.yaml`, `map.yaml`, any of the 24 other units, any IDs, or concept order.
- **Third independent map review completed** (`reader-qm-3`, `305873bedd590aa5bb9b719d32676679`, `ce454d9`): **8 `ok`** (`first-look`, `colours-of-atoms`, `place-and-motion`, `trapped`, `particles-without-names`, `fields-and-phases`, `crowds`, `reality-checks`) and **1 `fix`** (`symmetry`). Overall `review.yaml` now holds **32 units + `map` sealed `ok`** (33/34 `ok`, 1 `fix`).
- **1-unit surgical polish applied** (`author-qm-3`) to `symmetry` without touching `review.yaml`, `map.yaml`, any of the 32 other units, any IDs, or concept order. A fourth reader passed `symmetry` (`2f96d8d`), so all 33 units and the map are `ok`, and pull request 14 was merged on 25 December 2026.
- **The first unit, `first-look`, is written in full:** four lessons and the checkpoint. [What to know before the next lessons](#the-lessons-of-first-look) is below. The next unit is `packets-of-light`.

## Where things are

| What | Where |
| --- | --- |
| The map | [`curriculum/quantum-mechanics/`](../curriculum/quantum-mechanics) |
| The lessons | [`lessons/quantum-mechanics/`](../lessons/quantum-mechanics) |
| Independent review record | [`curriculum/quantum-mechanics/review.yaml`](../curriculum/quantum-mechanics/review.yaml) |
| 75 new source records | [`sources/records/`](../sources/records) |
| Where each source treats each idea | [`quantum-mechanics/where-in-the-sources.md`](quantum-mechanics/where-in-the-sources.md) |
| Quotes, doubts and alternatives for each animal story | [`quantum-mechanics/drafts/animals/`](quantum-mechanics/drafts/animals) |
| The tables that the unit files are made from, and the script | [`quantum-mechanics/map/`](quantum-mechanics/map) |
| Records of sources that the map doesn't use yet | [`quantum-mechanics/reserve-records/`](quantum-mechanics/reserve-records) |

The unit YAML files in `curriculum/quantum-mechanics/` are now the source of truth (edited directly during Wave 2 repairs; do not overwrite them with `gen.py`).

## Wave 2 repairs (24 December 2026)

1. **Structural additions (`map`):**
   - Added `periodic-potentials` (discrete translation symmetry, Bloch waves and energy bands) to `symmetry` (taught alongside `parity` in `the-world-in-the-mirror`), cross-linked to `physics/bloch-theorem` and `physics/energy-bands` (`akhmerov-open-solid-state-notes`, `likharev-quantum-mechanics`).
   - Added `wigner-eckart-theorem` (spherical tensor operators and the Wigner–Eckart theorem) to `symmetry` as a dedicated 6th lesson `tensor-operators-and-selection` (`lasek-non-abelian-eth`, `antoine-group-theory-symmetry-physics`), cross-linked from `selection-rules`.
   - Split `hunds-rules` out of `term-symbols` in `the-fine-print-of-atoms` (both taught in `reading-the-code-of-an-atom`), qualifying Hund's rules as empirical rules for light-atom ground configurations in LS coupling with exceptions in excited states and heavy atoms.
   - Ordered `nothing-is-alone` (Unit 25) before `light-photon-by-photon` (Unit 26) in `map.yaml` so `density-matrix` precedes thermal photon statistics.
   - Preserved every existing unit, concept, lesson and checkpoint ID (including all IDs in `first-look.yaml` and `lessons/quantum-mechanics/the-cat-in-the-box/`).
2. **All 6 broken cross-links to `quantum-computing` fixed:**
   - `fields-and-phases` (`adiabatic-theorem`): `adiabatic-quantum-computing` → `adiabatic-computing`.
   - `light-photon-by-photon` (`hong-ou-mandel-effect`, `jaynes-cummings-model`): `photonic-qubit` → `photonic-qubits`, `superconducting-qubit` → `superconducting-qubits` (`related` only; `ok` seal preserved).
   - `molecules` (`rydberg-atoms`): `neutral-atom-qubit` → `neutral-atom-qubits` (`related` only; `ok` seal preserved).
   - `nothing-is-alone` (`relaxation-and-dephasing`): `quantum-noise` → `common-noise`.
   - `order-chaos-and-memory` (`tensor-networks`): `quantum-simulation` → `analogue-simulation`.
3. **All 3 unopenable animal sources replaced with verified open sources (same animal models kept):**
   - `particles-without-names` (`gecko`): replaced `fermi-atoms-in-the-family` with `casalbuoni-florentine-physics` (CC BY 4.0 arXiv HTML, `https://arxiv.org/html/2207.05441v2`, Section 2.1).
   - `nearly-solved` (`flea`): replaced `simon-flea-on-the-elephant` with `dauphinee-asymmetric-wave-functions` (arXiv HTML, `https://arxiv.org/html/1505.03164v1`, Sections I, II.1 and II.3).
   - `order-chaos-and-memory` (`goldfish`): replaced `churchill-learning-maze-goldfish` with `gee-goldfish-temporal-discrimination` (PMC Abstract, `https://pmc.ncbi.nlm.nih.gov/articles/PMC1334363/`).
   - Also updated `animal.link` to direct open PDF/PMC copies on `first-look`, `the-quantum-swing`, `hydrogen`, `symmetry`, `the-fine-print-of-atoms` and `reality-checks`.
4. **Factual and plain-English fixes across all 21 `fix` units:**
   - `first-look` (`quantum-measurement` non-destructive immediate re-measurement), `packets-of-light` (ordinary light threshold, resting electron in Compton scattering, thermal wavelengths), `colours-of-atoms` (bound electrons, thin atomic gas, collisional excitation/de-excitation), `place-and-motion` (same-direction position/momentum minimum spread), `trapped` (well-bottom/kinetic-energy formulation of `zero-point-energy`), `through-the-wall` (unstable nuclei, matching double wells), `the-language-of-states` (same-direction commutator, complete commuting eigenbasis), `the-quantum-swing` (ideal vs gentle-swing harmonic oscillator), `hydrogen` ($l=0$ exception, stationary basis separation, integers), `particles-without-names` (ground-state shell filling), `symmetry` (non-degenerate parity states, Kramers energy eigenstates, two spin-half particles), `nearly-solved` (degenerate perturbation *can* split energies), `the-fine-print-of-atoms` (split `term-symbols` and `hunds-rules`), `atoms-and-light` (single-electron electric dipole rule, density of final states, red-detuned laser cooling), `scattering` (outward spherical wave in all directions, weak/fast Born regime, short-range scattering length), `fields-and-phases` (uniform field Landau levels, energy-gap adiabatic condition), `crowds` (Hartree–Fock exchange/antisymmetry, liquid helium-4 below critical speed), `nothing-is-alone` (`pointer-states` ruins *superpositions*, energy exchange in `relaxation-and-dephasing`), `quantum-fields` (3D integer/half-integer spin-statistics, loop infinities folded into measured charge and mass), `order-chaos-and-memory` (chaotic classical motion, typical mid-spectrum eigenstates in ETH), `reality-checks` (local ready-made answers in an ideal GHZ run, extreme Bell correlations up to local basis changes and unused extra parts in `self-testing`).

## Surgical 9-unit repair (`author-qm-2`, 24 December 2026)

Repaired all 9 `fix` units from `reader-qm-2` (`ae41085`) while keeping `map.yaml`, `review.yaml`, all 24 other units, every ID, and concept order untouched:

1. `first-look`: qualified `quantum-measurement` repeatability for an ideal (projective) measurement leaving the object intact; tightened `born-rule` for a normalised state and discrete outcomes.
2. `colours-of-atoms`: qualified `spectral-lines` as jumps between bound levels (not excluding bound-free continuum); qualified `bohr-model` as giving the right main (non-relativistic) energies for hydrogen with tiny shifts later.
3. `place-and-motion`: reworded `wave-packet` to `"wider the spread of wavelengths"` instead of `"more wavelengths"`.
4. `trapped`: qualified `finite-well` as a well of limited height and width; sharpened `degeneracy` to `"Independent states"`.
5. `particles-without-names`: added `"In three dimensions"` to `bosons-and-fermions`; qualified `electron-shells` with `"usually"`; reworded the `gecko` story to `"from which the name fermions originated"` (with Franco Rasetti) per Casalbuoni et al. (2022) Section 2.1 (`https://arxiv.org/html/2207.05441v2`, 36 words).
6. `symmetry`: qualified `periodic-potentials` bands as `"often separated by gaps"`.
7. `fields-and-phases`: qualified `landau-levels` for non-relativistic spinless charged particles in a plane; tightened `gauge-invariance` to `"every place and time"`.
8. `crowds`: reworded `hartree-fock-method` to state it omits electron correlations, which can matter strongly in some bonds and materials.
9. `reality-checks`: qualified `contextuality` for systems with three or more distinguishable states (Kochen–Specker holds for dimension ≥ 3).

## Surgical 1-unit polish (`author-qm-3`, 24 December 2026)

Fixed the single `fix` unit (`symmetry`) from `reader-qm-3` (`ce454d9`) while keeping `review.yaml`, `map.yaml`, all 32 other units, `periodic-potentials`, `addition-of-angular-momentum`, `wigner-eckart-theorem`, `animal` (narwhal), every ID, and concept order untouched:

1. `hidden-symmetry` (blocking fix) and Lesson 6 `hydrogens-secret` goal: added the `"non-relativistic 1/r model"` qualifier (verified in `maclay-dynamical-symmetries-hydrogen`, Sections 1.1–1.2, `https://www.mdpi.com/2073-8994/12/8/1323`).
2. `symmetry-and-conservation`: specified continuous/smooth turning or shifting (verified in `chong-quantum-mechanics-iii`, §5.1).
3. `parity`: specified flipping all three spatial directions rather than a mirror plane (verified in `benedict-physics-atoms-molecules-photons`, Chapter 3 / Problem 3.6, `1.03: New Page`).
4. `spinor-rotation`: clarified that the sign flip after one full turn is visible only as a relative phase in interference (verified in `klepp-fundamental-phenomena-neutron-interferometers`, Section 3.1, p. 9, `https://arxiv.org/pdf/1407.2526`).
5. `time-reversal`: clarified Kramers degeneracy holds for half-integer total spin and gives equal-energy states in at least pairs (checked against `bradlyn-berry-phases-topology`, Section 5.1 / Exercise 13, `https://arxiv.org/html/2111.08751`).

## Audit trail

- `qm-reader-1` (first independent map review, part 1): `84e277ea51da2e00eb2049e030db1c52`
- `qm-reader-2` (first independent map review, part 2): `945655975bcccbe148afcc52892c3051`
- `author-qm` (Wave 2 repairs, structural additions, cross-link and animal source fixes): `ebc4722804eaa8266351477b56d1c211`
- `reader-qm-2` (second independent map review, `ae41085`, 13 `ok` / 9 `fix`, `map: ok`): `d767f316a5bfc9a17de87b7d0057cc38`
- `author-qm-2` (surgical 9-unit repair pass, `47c653e`): `29aebc2782c7bc158f3b1e9f4da802d9`
- `reader-qm-3` (third independent map review, `ce454d9`, 8 `ok` / 1 `fix` on `symmetry`): `305873bedd590aa5bb9b719d32676679`
- `author-qm-3` (surgical 1-unit polish on `symmetry`): `edc2170c92891614b68dab715edca4a2`

## What is checked

- `PYTHONPATH=tools /home/antigravity/onyxtide/nemwer/.venv/bin/python -m nemwer.cli check quantum-mechanics`: `quantum-mechanics/the-cat-in-the-box: ready`, 0 errors, 0 `style/long` warnings, `188 to think about, 1 reviews to do` (`185` `map/waiting` + `1` `map/unknown-animal` for `ant` + `2` `source/ai-terms` on `the-cat-in-the-box`), 1 `review/map` todo listing strictly `symmetry` (NOT `map` and NOT any of the 32 other units).
- `python3 sources/build.py check`: `All good: 815 records, 21 subjects, 12,481 lines in the paper lists.` (`Pages older than the data: 2. Run python3 sources/build.py after merging to rebuild them.`)
- All 5 new source records (`antoine-group-theory-symmetry-physics`, `casalbuoni-florentine-physics`, `dauphinee-asymmetric-wave-functions`, `gee-goldfish-temporal-discrimination`, `lasek-non-abelian-eth`) verified online against Crossref and their direct URLs.

## Weak points to look at first

- **Eight ideas have no source that a CC BY-SA lesson may adapt:** `stimulated-emission`, `generalised-uncertainty`, `ehrenfest-theorem`, `wkb-approximation`, `zeeman-effect`, `time-dependent-perturbation-theory`, `classical-limit` and `degeneracy-pressure`. They rest on Fitzpatrick and Likharev, both CC BY-NC-SA. A lesson that adapts them has to be CC BY-NC-SA, or needs another source.
- **`lamb-shift`** has no source since 27 December 2026. [Where to look first](sources.md#ideas-without-a-source).
- **`bcs-bec-crossover`** rests on short passages of one tutorial (Wolswijk). A better review exists (Sá de Melo, https://doi.org/10.1146/annurev-conmatphys-032922-115341, CC BY by the publisher's deposit), but its page couldn't be opened.
- **`landau-levels`** has Likharev (NonCommercial), and Lahtinen only mentions them. An open textbook passage is missing.
- **`time-reversal`** follows Bradlyn, who shows the pairs of states for electrons in crystals only.
- **The source `moss-false-vacuum-decay-ising`**, used for `instantons`, is a new preprint. Use it for the method, never for its results.
- **Some last sentences of animal stories are comparisons of ours**, so they aren't in the source: mantis shrimp, rooster, octopus and millipede, and "unlike the electrons in this unit" in the moth's.

## The lessons of `first-look`

| Lesson | Teaches | Built from |
| --- | --- | --- |
| [The cat in the box](../lessons/quantum-mechanics/the-cat-in-the-box/) | `superposition`, `born-rule`, `decoherence` | See the lesson |
| [Two ways that cancel out](../lessons/quantum-mechanics/two-ways-that-cancel-out/) | `quantum-interference` | Hughes and others, Rioux and Watrous, with one paper on neutrons (Klepp and others), one on large molecules (Pedalino and others) and one on decoherence (Hance and Hossenfelder) |
| [What a look changes](../lessons/quantum-mechanics/what-a-look-changes/) | `quantum-measurement` | Rioux, Hughes and others, Konijnenberg, Adam and Urbach, Crowell, Mercatelli for sunglasses, Hance and Hossenfelder for the open question |
| [Seeing without touching](../lessons/quantum-mechanics/seeing-without-touching/) | `interaction-free-measurement` | Rioux |
| [Checkpoint](../lessons/quantum-mechanics/first-look-checkpoint/) | nothing new, asks about all six ideas | The sources of the four lessons |

One setup runs through the unit: two half-silvered mirrors with Exit A, where every photon leaves, and Exit B, which stays dark. Later lessons can use it without explaining it again. The fourth lesson asks for no danger and no harm: the cat only wakes up.

On 2 January 2027 four of these lessons changed, because nothing may rest on a paper outside the lists. Every claim that stayed has a source from the lists or an open textbook. These things left the lessons, and each could come back with a listed source that says it:

- **The cat in the box:** the hammer and the flask are told as parts of our own machine. Schrödinger's own words, and how fast air and light hide the superposition of a grain of dust, are gone.
- **Seeing without touching:** who first thought of it (Elitzur and Vaidman), that it has been done with photons, neutrons and single atoms, and the scan of a human hair. The chance of one third is worked out in the lesson and needs no source.

The book by Landsman (`landsman-foundations-quantum-theory`) has a chapter on the measurement problem that may tell the story of the cat in full. Its publisher's site was down when these lessons were changed.

Hints from the readers of these changes: a second source that names air molecules would make the step on the grain of dust in "The cat in the box" firmer, because Hance and Hossenfelder name dust and photons. The card on small steps in "Seeing without touching" could say why a hit gets unlikely: only the small turned part goes to the thing. The word "infrared" could become "light that our eyes can't see".

What the independent readers found is worth knowing before the next unit:

- **Numbers have to be possible, not only easy.** If exactly two ways lead to one result, the sizes of their amplitudes can't add up to more than 1. A card with 0.6 and −0.5 was wrong for that reason.
- **Say whose number it is.** In a picture with two mirrors, an amplitude belongs either to one step or to the whole way. The pictures here give it to the whole way.
- **A photon that is stopped has no swing direction left.** Questions about a filter have to say what happens to the photon that didn't get through.
- **The lines on a drawn filter only show its direction.** Don't write that light swings along them, because a learner may take them for parts of a real filter.
- **A reader sees only the ideas that came before, not the lessons.** Name the lesson or repeat the thing in half a sentence when a hint leans on it.
- **Cite the published edition.** The arXiv version of the book by Hughes and others has a NonCommercial licence and other page numbers. The book itself is CC BY 4.0.
- The pictures of the setup are drawn by a script that isn't in the repository. Each picture is a plain SVG file and can be changed by hand.

## The animals' stories

Since 27 December 2026 a story may rest only on a listed paper or an open textbook. 21 units have a new one, each read by an independent reader:

- **Three keep their animal, with another source:** `first-look` cat, `molecules` trilobite and `nearly-solved` flea.
- **18 have a new animal:** `crowds` Nassau grouper, `every-way-at-once` pied flycatcher, `fields-and-phases` sockeye salmon, `from-quantum-to-classical` pink salmon, `nothing-is-alone` storm petrel, `order-chaos-and-memory` salamander, `packets-of-light` red-glowing fish, `particles-without-names` warbler, `place-and-motion` gray whale, `quantum-fields` oribatid mite, `quantum-meets-relativity` golden mbuna, `symmetry` Black Sea jellyfish, `the-language-of-states` ptarmigan, `the-quantum-swing` ground squirrel, `the-wave-function` opossum, `through-the-wall` sea urchin, `trapped` northern wheatear and `waves-of-matter` Acanthostega.

### What the last readers left for the lessons

These are remarks of the readers, not errors in the map. Open the source before a lesson says any of it.

- **`first-look`:** only the half-silvered mirrors are a toss-up.
- **`packets-of-light`:** the summary promises solar panels, but no lesson goal names them. How strongly a thing glows also depends on its surface.
- **`waves-of-matter`:** a partial record of the way only makes the stripes fainter. An erased record brings them back only after the dots are sorted. Give a date with "the largest thing so far".
- **`the-wave-function`:** the average and the spread are those of many particles prepared alike. The maps in the article show raccoons, and opossums are its second example.
- **`place-and-motion`:** a wave with one exact momentum is an ideal case that can't be normalised.
- **`trapped`:** in a shallow well, the wave can reach far into the walls.
- **`through-the-wall`:** the drift between two wells needs wells that match closely, and little disturbance.
- **`the-language-of-states`:** the general limit of two spreads depends on the state and can be zero (arXiv 1407.0338). The lesson with three filters uses polarisation, so explain it there.
- **`particles-without-names`:** say that the minus sign of the electrons makes the periodic table, not only that they can't be told apart. The push against collapse has a limit.
- **`from-quantum-to-classical`:** the bracket rule can't hold for all quantities at once (arXiv 1604.07754). Name the turning points of the WKB method.
- **`symmetry`:** energy states *can be written* as Bloch waves, because mixtures of two with the same energy are energy states too.
- **`nearly-solved`:** the lowest guess is the best for the energy, not for every quantity.
- **`molecules`:** the first of the giant molecules were made from rubidium, and the first trilobites from caesium. Name the state that doesn't bind, and the ordinary bond of two electrons.
- **`crowds`:** above absolute zero only a part of the helium flows without friction. Not every quasiparticle is a ripple.
- **`nothing-is-alone`:** the Lindblad equation also needs a weak coupling (arXiv 1906.04478). Copies in the surroundings explain why people agree, not why this one result came out (Zurek 2022, PMC9689795).
- **`every-way-at-once`:** how long a particle takes to cross a wall is still debated (arXiv 1910.08891). The action sets the exponent, and nearby paths a factor in front.
- **`quantum-meets-relativity`:** "speeding up" means looking from a moving place, not a push. Spin doesn't need relativity (Lévy-Leblond, arXiv 1908.03276). The lookalike of the golden mbuna is not a relative, while a positron has the same mass and the opposite charge, so say where the picture stops. Negative energies alone don't sink the first equation, because Dirac's has them too: show that its density can turn negative as well. The filled sea is a picture from history and doesn't work for bosons, so give the modern reading. The electron's magnet is one of the sharpest tests, limited by two measurements of the fine-structure constant that disagree (Fan and others, arXiv 2209.13084).
- **`quantum-fields`:** "has to exist" is strong for the force field (arXiv 2105.11154). `on-shell-amplitudes` could have a lesson of its own.
- **`order-chaos-and-memory`:** a quantum phase transition can also lead from order to disorder. Anyons differ in what they remember.
- **`fields-and-phases`:**
  - Lesson 1 should show how the potentials enter the Hamiltonian, (p − qA)²/2m + qφ, because lessons 2 and 3 need it.
  - The free choice of phase holds only for charged particles.
  - "Slow enough" depends on the gap, and even a faint push in rhythm with the gap spoils it (Amin 2009, arXiv 0810.4335).
  - What acts on the electron in the Aharonov–Bohm effect is still debated (Vaidman, arXiv 1110.6169), so leave it open.
  - Lesson 3 speaks of an electron, but its idea is about charges without spin, so say what spin adds.
  - `berry-phase` could also need `aharonov-bohm-effect`.
  - The story holds for the sockeye of the Fraser River. The lesson could name the river.

## Agreements with other subjects

These were agreed among the agents of the subjects. The owner of the project hasn't decided them.

- **Keep every concept id of this map.** Other subjects already plan to link to them, above all physics, chemistry, quantum computing and biophysics.
- **Quantum mechanics teaches** superposition, measurement, interference, decoherence, photons, energy levels, lasers, entanglement, Bell's theorem, spin, the exclusion principle, why the periodic table has its shape, discrete translation symmetry / Bloch waves in a periodic potential (`periodic-potentials`), spherical tensor operators and the Wigner–Eckart theorem (`wigner-eckart-theorem`), density matrices, open systems, path integrals, the Dirac equation, quantum fields and interpretations.
- **Quantum computing teaches** qubits, gates, the Bloch sphere, tensor products as a tool, Bell states, no-cloning, teleportation, the CHSH game, channels, general measurements, purification, fidelity, entropy, algorithms and error correction.
- **Physics teaches** classical waves, crystal lattices, solid-state band structure (`physics/bloch-theorem`, `physics/energy-bands`), semiconductors, effective mass, Fermi surfaces, superconductivity, the quantum Hall effect, statistical physics, the standard model, the Higgs mechanism and the renormalisation group. Boundary note: `quantum-mechanics/periodic-potentials` covers the quantum symmetry origin of Bloch waves and band gaps (Sakurai §4.3 / Griffiths §5.3) and cross-links `physics/bloch-theorem` and `physics/energy-bands` for condensed-matter crystal physics.
- **Chemistry teaches** electron configurations in practice, bonds, molecular orbitals and spectroscopy.
- **Mathematics teaches** all the mathematics that is needed: complex numbers, matrices, eigenvalues, Fourier transforms, tensor products, groups.
- **Biophysics** has a compass of birds and light harvesting too. The unit `quantum-tricks-of-life` keeps to the quantum side: `hydrogen-tunnelling`, `radical-pair-mechanism` and `coherence-in-photosynthesis`. Biophysics hasn't been told the final ids.
- **Animals** are used only once in all subjects. Each unit file here names its own. The collie was given back, and the millipede took its place. No other subject had the fan worm. Tardigrade, firefly and hummingbird are taken by biology, quantum computing and botany.

## Next steps, in this order

1. Mario plays the unit `first-look` and says what to change. Change that first, because every later unit will follow its example.
2. Write the lessons of `packets-of-light`, then unit by unit in the order of the map. One pull request for each unit. [The guide](../docs/subject-guide.md) has the steps for a lesson.
3. When the maps of physics and mathematics are on `main`, go through the `map/waiting` warnings that are left.

## What saves time

- LibreTexts books can be read page by page. The publisher's pages of Annual Reviews, JSTOR and some of Elsevier refuse automatic requests.
- For papers, the licence that a publisher registered is at `https://api.crossref.org/works/<doi>`. When only the arXiv version is open, the record has to link to that version. This is so for Ko and for Adlam.
- Full texts of open papers come from `https://www.ebi.ac.uk/europepmc/webservices/rest/<PMC id>/fullTextXML`. It sometimes answers with nothing, and a second try helps.
- The downloaded books and papers aren't in this repository, because their licences differ and they are large. Every record has the link.
