# Handoff: quantum computing

State on 24 December 2026. The process itself is in [docs/subject-guide.md](../docs/subject-guide.md). This page holds
only the current status, audit trail and planning notes that the guide doesn't know.

## In short

| Part | State |
| --- | --- |
| Curriculum map, `curriculum/quantum-computing/` | Written: 25 units, 138 concepts, 129 lessons, 25 checkpoints. **17 units + `map` have valid `ok` seals** from independent review (`53ce633`). All **8 remaining `fix` units** were repaired on 24 December 2026 (with a plain-language pass) and now await a **fresh independent reader** |
| Source records, 69 new ones in `sources/records/` | Written and checked (`python3 sources/build.py check` is clean: 809 records). Unopenable animal sources (`benkman-morphological-novelty`, `nhm-tailorbirds`) replaced with openly readable sources (`smith-crossbill-flocking`, `hume-nests-indian-birds-1`). Open audit checks on Albash & Lidar and Cheng et al. completed (see below) |
| Lesson 1, `two-values-are-enough` | First draft with four drawings. **0 errors** in `nemwer check quantum-computing` (earlier figure-label, unit and alt-text fixes landed in `ea37859`). Still awaiting preview check and its **3 independent lesson reviews** (`questions`, `reading`, `sources`) |
| Lessons 2 to 4 and the checkpoint of unit 1 | Plans and evidence only, further down on this page |
| All other lessons | Not started |
| Animals (3D models) | Chosen (25 unique animals), each with an openly verifiable story and source. No 3D model is made yet |

`uv run --no-sync nemwer check quantum-computing` reports **0 errors** (`0 to fix`), 94 `map/waiting` warnings (for
incomplete sibling maps; no `style/long` warnings), and **4 review todos**: `review/map` for **only the 8 repaired
units** (all 17 `ok` units and `map` keep valid seals), plus the 3 reviews (`questions`, `reading`, `sources`) for
`two-values-are-enough`.

## Audit trail and review history

- **Round 1 author repairs (`ea37859`):** `author-qc` (session `2644fb12b6ea6fc4bed5e84b38c5a6a4`) applied the first
  reader's map repairs (including adding `trace-distance`, `faulty-checks`, `secret-key-distillation`,
  `correctable-errors`, `boolean-circuits`, `parameter-shift-rule`, `data-loading` and `diamond-defect-qubits`), added
  `cheng-nisq-computers`, and fixed the check errors in `two-values-are-enough`.
- **Independent map review (`53ce633`):** `reader-qc` (session `c7a0b6f5029af9dc96f0b93c63b726b8`) reviewed all changed
  units and `map`, passing **17 units + `map` (`ok`)** and flagging **8 units (`fix`)**.
- **Round 2 author repairs (24 December 2026):** `author-qc-2` (session `c00c9b7ed118080524767d3e4f5074a5`) merged
  latest `origin/main`, repaired all 8 `fix` units with short plain-language sentences and British spelling (keeping
  `map.yaml`, `review.yaml` and all 17 `ok` units untouched so all 18 `ok` seals stay intact), and closed the two open
  source-audit checks below.

### The 8 repaired units (awaiting fresh independent review)

| Unit | What was repaired |
| --- | --- |
| `what-quantum-computers-are-for` | Replaced paywalled `benkman-morphological-novelty` with openly readable primary paper `smith-crossbill-flocking` (Smith, Sjoberg, Mueller & Benkman 2012, `PMC3441086`, Abstract and section 1) for the red crossbill story; changed `quantum-programs` to say counts *estimate* chances |
| `quantum-search` | Qualified `grovers-algorithm` (fewer than half marked, rises to a peak) and `amplitude-amplification` (reversible quantum routine with no mid-run measurements, small non-zero initial chance, mirroring about its prepared state); aligned unit summary and lesson 4 |
| `noise` | Qualified `quantum-channels` (system starting uncorrelated with surroundings; measurements keeping all outcomes) and `channel-representations` (Stinespring fixed extra system, joint gate, then discarded); specified one qubit in `bloch-ball` |
| `quantum-information` | Qualified `holevo-bound` (without pre-shared entanglement, at most one ordinary bit per qubit sent) and `quantum-compression` (many copies from a pure-state qubit source with entropy below one, almost without loss); aligned lessons 4 and 5 |
| `from-program-to-pulse` | Replaced blocked `nhm-tailorbirds` with public-domain `hume-nests-indian-birds-1` (Hume 1889, Project Gutenberg eBook 13117, Entry 374 *Orthotomus sutorius*) for the common tailorbird story; included voltage pulses in `qubit-control` |
| `other-ways-to-compute` | Fixed `boson-sampling` (and unit summary / lesson 5 goal) to require indistinguishable photons through beam splitters and mirrors; qualified `adiabatic-computing` (shift slowly enough, open energy gap, stays lowest with high chance); noted 2D net for universality in `cluster-states` |
| `fault-tolerance` | Fixed `transversal-gates` (at most one error per code block; Eastin–Knill: no error-detecting code allows a universal set) and `threshold-theorem` (noise stays local or weakly correlated); aligned lessons 1 and 2 |
| `quantum-networks` | Aligned cuttlefish story strictly to verified `PMID 9319987` Abstract (`https://pubmed.ncbi.nlm.nih.gov/9319987/`); fixed `entanglement-distillation` (local gates, local measurements and ordinary messages; distillable pairs only) and `blind-quantum-computing` (server learns only an upper bound on computation size); noted small private seed in `quantum-random-numbers` (keeping original concept order so the `map` seal stays valid) |

### Open source-audit checks (resolved 24 December 2026)

- **Albash & Lidar (`albash-adiabatic-quantum-computation`, `10.1103/RevModPhys.90.015002`):** Checked Crossref
  `updated-by` and the APS article page (`https://link.aps.org/doi/10.1103/RevModPhys.90.015002`). The 29 April 2019
  correction reads verbatim: *"Correction: A subset of references was improperly tagged, causing their disappearance in
  the PDF, and has been fixed."* It was solely a PDF production fix and affects no scientific claim in
  `adiabatic-computing` or elsewhere in the map. Noted in `sources/records/albash-adiabatic-quantum-computation.yaml`.
- **Cheng et al. (`cheng-nisq-computers`, `10.1007/s11467-022-1249-z`):** Checked SpringerLink, Higher Education Press
  (`https://journal.hep.com.cn/fop/EN/10.1007/s11467-022-1249-z`), Crossref and arXiv (`https://arxiv.org/abs/2303.04061`).
  SpringerLink returned an anti-bot `Client Challenge` page; the HEP HTML page opened and displays only `Rights &
  permissions: The Authors` with no Creative Commons notice (and its PDF download timed out). Crossref registers
  `https://creativecommons.org/licenses/by/4.0` for `vor` and `tdm` (start 2023-03-07, plus erratum
  `10.1007/s11467-024-1429-0` replacing one reference), and the authors' arXiv deposit `2303.04061` (`Front. Phys. 18,
  21308 (2023)`) explicitly shows CC BY 4.0. Updated `sources/records/cheng-nisq-computers.yaml` honestly to
  `checked_how: "publisher-deposit"`, `ai_terms: "not-checked"`, `licence_page:
  "https://api.crossref.org/works/10.1007/s11467-022-1249-z"` with a `licence_note` advising authors to verify
  SpringerLink in a browser before adapting the publisher PDF or to adapt from arXiv `2303.04061`.

### Reference pages found for writing lessons

Where the open sources cover the topics added in round 1 (read the page before citing it in a lesson):

| Idea | Record and page |
| --- | --- |
| Condition for correctable errors | `spencer-quantum-error-correction`, PDF page 28, Theorem 3.1. `girvin-quantum-error-correction`, section 4.1 |
| Checks that fail too | `spencer-quantum-error-correction`, PDF pages 102 and 103. `girvin-quantum-error-correction`, PDF page 40 |
| Raw key to secret key, knowing the other side | `primaatmaja-device-independent-qkd`, PDF pages 4 and 9. `zapatero-device-independent-quantum-key`, PDF page 2 |
| Trace distance | `hashim-benchmarking-quantum-computers`, PDF page 32. `watrous-understanding-quantum-information-computation`, PDF pages 370 and 371 |
| Parameter-shift rule | `tilly-variational-quantum-eigensolver`, PDF pages 92 and 93 |
| Loading data | `au-yeung-quantum-algorithms-scientific-computing`, section 5.2, PDF page 40 |
| Logic circuits and counting steps | `watrous-…`, section 3.1 and lesson 6. `wong-introduction-classical-quantum-computing`, sections 1.2 and 1.7 (cite only) |
| Linear equations in Simon's algorithm, continued fractions in order finding | `watrous-…`, PDF pages 159 and 231 |
| How few gates a good approximation takes | `de-wolf-quantum-computing`, PDF page 28 |
| Defects in diamond | `cheng-nisq-computers`, section 6 (see licence note above) |

## Lesson 1, `two-values-are-enough`

All automated checks pass (**0 errors**, 0 warnings). Still to do before publishing lesson 1:

- Preview the lesson in the player and inspect all four drawings.
- Run and record the three independent reviews (`questions`, `reading`, `sources`) and citation check.

The drawings come from two short scripts in [handoff/quantum-computing/](quantum-computing/). `nw.py` holds the
colours and helpers, and `two_values_are_enough.py` draws the four pictures. The path of the lesson folder is written
at the top of `nw.py`. The SVG files are what counts, so the scripts can go once nobody needs them.

## Plans for the rest of unit 1

These are ideas by the author, not agreements. The evidence below was read in the sources.

- **`more-than-on-and-off`** (`qubit`). A walker on a field: the direction is the state, the steps east and north are the two amplitudes, and the walk is always 100 steps long. That gives squares that add up to 1 (60 and 80 steps, or 0.6 and 0.8). Exercises: which pairs can be a qubit, turn the point until the chance of 1 is 75% (60 degrees), sort hidden bit against qubit, find the wrong sentence in a news text, and as the challenge the chance of 1 as a formula, 1 − a². Leave the story of plus and minus signs to unit 2.
- **`one-look-one-answer`** (`qubit-measurement`). A weather forecast of 70% can't be tested on one day, but looking doesn't change the day. Exercises: an amplitude of −0.5 gives 25%, a second look repeats the first, which state fits 64 zeros and 36 ones, spot the plan that measures one qubit 100 times. Challenge: both looks give 1 with amplitude 0.8 in 64% of cases, not 41%.
- **`what-a-qubit-is-made-of`** (`physical-qubits`). The same message in ink, stone or light. A table of things with their 0 and 1, a drawing to label, an order by size, circuit against ion, and as an open question which kind wins (`unsettled: true`). It still needs exact sources for sizes, and the text of `green-wang-quantum-computer`.
- **`from-bits-to-qubits-checkpoint`**. New situations only: flags for 100 ships (7 bits), the pair (0.28, 0.96), 250 zeros in 1,000 looks (amplitude 0.5), second looks, claims in adverts.

Evidence that I read for these lessons:

| Source | Where | What it says |
| --- | --- | --- |
| `hughes-quantum-computing-curious`, chapter 2 | p. 7 | Bits, bytes, on and off. A qubit has two measurable states and can be in a superposition. A measurement gives one ordinary bit |
| | p. 8 | Squared amplitudes are the chances and add up to 1 |
| | p. 9 | A result is not a weighted average. Afterwards the qubit is in 0 or 1. One qubit can't reveal its amplitudes, many alike can |
| | pp. 12–13 | Endlessly many states. Optical, superconducting and molecular qubits, and it is unclear which is best |
| | p. 14 | Table of letters as bytes |
| `watrous-…` | pp. 4, 12–18 | Bits, state vectors, entries that can be negative, the rule for chances, plus and minus states with the same chances |
| | pp. 27, 161 | Ten bits have 1,024 states. Table of binary numbers |
| `chae-qubits-quantum-computing` | pp. 2–6 | Platforms, sources of noise, error rates, spin and photon and atom qubits, atoms are alike and circuits are not |
| `lau-nisq-computing` | pp. 5, 14–16 | Superconducting chips sit at about 10 mK. Ion gates are slow but shorter than the memory. Photons hardly interact |
| `fauseweh-quantum-many-body-simulations` | p. 2 | Superconducting qubits against ions |
| `gao-superconducting-quantum-devices` | pp. 6, 16–17 | Circuits work at 20 mK, and why |
| `vandersypen-spin-qubits` | pp. 2, 5 | Quantum dots are a few tens of nanometres wide |

Page numbers of Hughes and Watrous are the printed ones. The others are pages of the PDF.

## Agreements with other subjects

- **Quantum mechanics** teaches superposition, the Born rule, interference, entanglement, decoherence, density matrices, spin and Bell's theorem. This subject teaches qubits, gates, circuits, phase in circuits, the Bloch sphere, Bell states, no-cloning, teleportation, channels, fidelity, quantum entropy, algorithms, error correction and hardware. Send that thread the final list of our concept ids once the map passes review.
- **Mathematics** called its ids final. This map needs 22 of them. `linear-systems`, `continued-fractions` and `algorithms` are on its list too.
- **Physics** gave planned ids. This map needs only `josephson-effect` and links to eight more.
- **Animals:** no two units of any subject share one. All 25 of ours are entered in the shared list. Sea otter, star-nosed mole, bumblebee, chimpanzee, archerfish, cheetah, great bowerbird and hagfish were given back.
- Ids of concepts, lessons and steps never change once they are merged.

## Next steps, in order

1. Give the 8 repaired units (`nemwer sheet quantum-computing map`) to a **fresh** independent reader, record the form, and confirm `uv run --no-sync nemwer check quantum-computing --require reviewed` passes for the whole map.
2. Send the final concept ids to quantum mechanics and get the map merged (moving the draft of lesson 1 and this handoff to a separate PR if the owner prefers a map-only PR).
3. Complete the preview check and the 3 independent reviews (`questions`, `reading`, `sources`) for lesson 1 (`two-values-are-enough`), then write lessons 2 to 4 and the checkpoint of unit 1.
4. Go on unit by unit in the order of `map.yaml`, with one pull request for each.

## Traps

- arXiv numbers from memory were wrong several times. Compare the title each time. The review by Brod is Advanced Photonics 1(3), 034001.
- SciPost, Taylor & Francis, SPIE, PNAS and the website of PMC refuse downloads. arXiv and PubMed usually have the text. The service of Europe PMC gave no full text on the last try.
- `wong-introduction-classical-quantum-computing` and `matuschak-quantum-country` may be cited but not adapted. Don't mix NonCommercial sources into a CC BY-SA lesson.
- A preprint can be cited only in a step with `unsettled: true`.
- The downloaded texts of the sources are not in the repository. Every record has the link.

## Leads for the expert units

I noted these while planning. They change fast and are **not checked** for a lesson, so open the primary source first.

- Qubits needed to break RSA-2048: 20 million (2019), under a million (arXiv 2505.15917, 2025), under 100,000 (arXiv 2602.11457, 2026), about 10,000 atoms (arXiv 2603.28627, 2026). Elliptic curves: arXiv 2603.28846.
- Protected qubits: a factor of 2.14 for each larger surface code (arXiv 2408.13687), and arXiv 2610.24077 (2026).
- More than 6,100 atoms in one array: arXiv 2403.12021, named by the reader of the map.
- Quantum advantage: `larose-quantum-computational-advantage`, Table 1, lists the claims and their status. See also arXiv 2603.09901.
