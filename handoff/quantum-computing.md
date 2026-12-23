# Handoff: quantum computing

State on 23 December 2026, 21:00 UTC. The owner of the project asked for a wrap-up so that another model can go on.
Work stopped in the middle, so some things here are unfinished on purpose. The process itself is in
[docs/subject-guide.md](../docs/subject-guide.md). This page has only what that guide doesn't know.

## In short

| Part | State |
| --- | --- |
| Curriculum map, `curriculum/quantum-computing/` | Written: 25 units, 130 concepts, 125 lessons, 25 checkpoints. An independent reader passed 17 of 26 parts and wants 9 repaired. **None of the repairs is made yet** |
| Source records, 68 new ones in `sources/records/` | Written, licences looked up. `python3 sources/build.py check` was clean, and none was on the retraction list that day |
| Lesson 1, `two-values-are-enough` | First draft with four drawings. Two errors in the checks. No reader has seen it, and nobody has looked at it in the preview |
| Lessons 2 to 4 and the checkpoint of unit 1 | Plans and evidence only, further down on this page |
| All other lessons | Not started |
| Animals (3D models) | Chosen, with a story and a source for each. No model is made |

`uv run nemwer check quantum-computing` reports 11 errors: the 9 repairs that the reader asked for, and the 2 in
lesson 1. The checks of the pull request fail for as long as these are open. It also gives 87 warnings
of the kind `map/waiting`, because the maps of other subjects aren't merged. Those need no work here.

## The map: what the reader found

The full notes are in `curriculum/quantum-computing/review.yaml`, for the parts that passed too. The reader's
form was recorded with the tool, and the map has not changed since.

The third column is what I had decided to do. It is a plan by the author of the map, and nobody has reviewed it.

| Part | What is wrong | Planned repair |
| --- | --- | --- |
| `from-bits-to-qubits` | The firefly story is told as a rule, but some fireflies don't flash | "Many fireflies …", "Each of these species …" |
| `entangled-qubits` | "The two always agree" holds only if the second qubit starts at 0 | "Turn two qubits that start at 0 into an entangled pair". Also "perfectly copy" in `no-cloning` |
| `quantum-search` | "Faster than any ordinary search" is wrong for sorted lists | Say "in a list without any order" in the unit summary and in `search-limit` |
| `noise` | "Fidelity and trace distance" is two ideas | Split off a concept `trace-distance`, and let `state-discrimination` need it instead of `fidelity`. Give `channel-representations` a lesson of its own |
| `testing-quantum-computers` | The goal of `looks-from-all-sides` promises something impossible | "Many copies" in the goal, in `quantum-tomography` and in the unit summary |
| `other-ways-to-compute` | Most kinds of antlion dig no pits | "Some antlions …", "prey" instead of "ant", and name the start of the discussion as a second place |
| `fault-tolerance` | Missing: the checks fail too and must be repeated | New concept `faulty-checks` with its own lesson, before `threshold-theorem`. To make room (six lessons at most), move `css-codes` and its lesson to the unit `error-correction` |
| `quantum-networks` | Missing: how a raw key with errors becomes a secret one | New concept `secret-key-distillation` before `practical-key-distribution`, taught in the same lesson. Mention that the two must know who is at the other end |
| `map` | The ideas above, and also the condition for correctable errors, logic gates and counting steps | New concepts `correctable-errors` in `error-correction` and `boolean-circuits` in `universal-circuits` (needed by `reversible-computing`) |

Remarks on parts that passed, which I wanted to follow because they help:

- Put `quantum-circuit` straight after `quantum-gate`, in the concepts and in the lessons.
- Move `quantum-programs` from `from-program-to-pulse` to `what-quantum-computers-are-for`, at the level foundations, so that beginners see a program early.
- `simons-algorithm` needs `mathematics/linear-systems`, `order-finding` needs `mathematics/continued-fractions`, and `quantum-speedup` needs `mathematics/algorithms`.
- `variational-algorithms`: a new concept for the parameter-shift rule, needed by `barren-plateaus`. The goal of `never-below-the-truth` should say "never too low".
- `algorithm-toolbox`: a new concept for loading data into amplitudes, taught together with `linear-systems-algorithm`.
- `building-quantum-computers`: defects in diamond as a concept next to `spin-qubits`, loss as a weakness of photons, and no "hundreds of atoms" in a goal, since arrays have thousands by now.
- `boson-sampling`: "thought to be hard to copy". `gottesman-knill-theorem`: the qubits start at 0. Truffle dog: "easier" instead of "easy". `qubit-measurement`: a photon usually doesn't survive the look.

Where the open sources cover the missing ideas. I found these by searching the texts, so read the page before you cite it.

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
| Defects in diamond | Cheng et al., "Noisy intermediate-scale quantum computers", Frontiers of Physics 18, 21308, section 6. It has **no record yet**. I noted its licence as CC BY 4.0, so check that again |

Still to look up: a page of the neon tetra paper that mentions the stripe (the abstract doesn't), and how long gates
on two superconducting qubits take, because the summary says "tens of billionths of a second".

## Lesson 1, `two-values-are-enough`

- `figures/places.svg` has 9 labels, and six is the limit. Drop the row of digits or the caption in the drawing.
- The exercise `guess-the-number` has the unit "questions", which the checks don't know. Remove the line.
- The alt text of the cat picture is two words over the soft limit.
- Then: preview and look at every picture, three independent readers (questions, sources, reading), citation check.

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

- **Quantum mechanics** teaches superposition, the Born rule, interference, entanglement, decoherence, density matrices, spin and Bell's theorem. This subject teaches qubits, gates, circuits, phase in circuits, the Bloch sphere, Bell states, no-cloning, teleportation, channels, fidelity, quantum entropy, algorithms, error correction and hardware. I promised that thread the final list of our concept ids once the map is in a pull request. **It has not been sent.** After the repairs, the ids in this map are the list.
- **Mathematics** called its ids final. This map needs 22 of them. `linear-systems`, `continued-fractions` and `algorithms` for the planned repairs are on its list too.
- **Physics** gave planned ids. This map needs only `josephson-effect` and links to eight more.
- **Animals:** no two units of any subject share one. All 25 of ours are entered in the shared list. Sea otter, star-nosed mole, bumblebee, chimpanzee, archerfish, cheetah, great bowerbird and hagfish were given back.
- Ids of concepts, lessons and steps never change once they are merged. So make the repairs above **before** the map is merged.

## Next steps, in order

1. Repair the map in one go, look up the two open points, and add the record for Cheng et al. if diamond goes in.
2. Run `uv run nemwer check quantum-computing` and `python3 sources/build.py check`. Then print a new sheet and give the changed parts to a **new** independent reader. Record the form, until `check --require reviewed` passes for the map.
3. Send the final ids to quantum mechanics, and get the map merged. The guide wants the map as a pull request of its own, so take the draft of lesson 1 and this handoff out of it if the owner agrees.
4. Finish lesson 1, then write lessons 2 to 4 and the checkpoint of unit 1, as one pull request.
5. Go on unit by unit in the order of `map.yaml`, with one pull request for each.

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
