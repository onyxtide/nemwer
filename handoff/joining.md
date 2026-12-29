# What happens when all branches come together

On 23 December 2026, after Mario had merged the lesson format, the sources, the design and the website, the 19 branches of the subjects were joined with `main` on one computer, with `sh handoff/join-branches.sh`, and checked. On 25 December the maps of genetics, cell biology, biology, quantum computing and quantum mechanics were merged, without a broken link between them. The points below don't show up in any single pull request, because each branch only sees itself and `main`.

- All branches fit together. Only one file was written differently on two branches, see below.
- `uv run nemwer check` found 165 errors, of three kinds. 131 are source records that aren't written yet, all of them named in the map of biochemistry (82 records). 11 are the repairs that a reader asked for and two slips in a first draft, all in quantum computing. The rest are listed below.
- `uv run pytest` passed. The unit tests of the website pass too (`uv run nemwer build`, then `npm ci`, `npm test` and `npm run build` in `web/`).

## To repair before the second of two maps is merged

| What | Where | What to do |
| --- | --- | --- |
| The same file with different words | `sources/records/ahn-horst-whole-cell-model.yaml` in bioinformatics (16) and cell biology (17) | Leave it out of 16. The paper isn't in our lists, and `main` has deleted the record |
| Two records for one paper | `kvon-snake-limb-enhancer` (bioinformatics, 16) and `kvon-progressive-loss-function-limb` (biology, 11) | Keep the one of biology, whose map already uses it in three places, and change the name in the plan of bioinformatics |
| Two records for one paper | `lohmann-magnetic-maps` (marine biology, 21) and `lohmann-magnetic-maps-animal-navigation` (mathematics, 9) | Keep one and change the name where the other is used |
| Links to ideas that mathematics planned in its two unfinished units | `gradient-descent`, `convexity`, `linear-programming`, `optimisation-duality`, `calculus-of-variations`, `condition-number` | They disappear when the units `best-choice` and `numbers-in-a-machine` have their animals |
| Quantum mechanics links to other names than quantum computing uses | `adiabatic-quantum-computing`, `photonic-qubit`, `superconducting-qubit`, `neutral-atom-qubit`, `quantum-noise`, `quantum-simulation` | The names there are `adiabatic-computing`, `photonic-qubits`, `superconducting-qubits`, `neutral-atom-qubits`, and for the last two look at the unit `noise` and at `analogue-simulation` |
| Biology links to a concept that cell biology doesn't have | `cell-junction` in `what-selection-acts-on` | Look for the fitting one with `uv run nemwer find junction` |
| A source with a stricter licence than its label said | `stollar-protein-structure`, named as a source in five units of biochemistry (18) and in the draft of biophysics (12) | It is `cite-only` on `main`. It can still back a claim, but no lesson may adapt its text or pictures |
| Two concepts with one title | "The nucleus" in chemistry and cell biology, "Resonance" in chemistry and mathematics | They mean different things, so chemistry can say "The atomic nucleus" and "Resonance in molecules" |

## Animals

The maps and drafts of 15 subjects were compared with each other. **No animal is used twice.** The list is in [animals.md](animals.md).

The table of first animals in [design/figures.md](../design/figures.md) is older than the maps, and several of its animals now belong to another unit or subject. The page says so itself: **the maps win**.

Two units have a bull: `bull` in mathematics (Archimedes) and `mnevis-bull` in astrophysics. The Nemwer bull can't serve for either, because it belongs to the brand. Each needs a figure that looks different, or another animal.
