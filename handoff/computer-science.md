# Handoff: computer science

State on 26 December 2026. The subject is new. It has its entry in [`curriculum/subjects.yaml`](../curriculum/subjects.yaml) and its sign, a NAND gate, from which every other gate can be built. There is no map yet.

## What it teaches

Bits and logic gates, algorithms, data structures, what can be computed and how fast, processors, operating systems, networks, databases, programming languages, and how computers are defended.

**From others.** These ideas were planned elsewhere, in maps that aren't merged. They belong here now:

- From mathematics, the unit `what-can-be-computed`: `algorithms`, `computational-complexity`, `dynamic-programming`, `finite-automata`, `turing-machines`, `halting-problem`, `p-versus-np`, `randomised-algorithms`.
- From engineering, the unit `logic-from-switches` with `digital-signal`, `logic-gate`, `adder` and `memory-cell`, and its animal, the soldier crab. Also `state-machine`, `processor`, `packet-switching` and `protocol-layers`.

**Keep these names, and give them their old address.** The merged map of quantum computing links to `mathematics/algorithms`, `mathematics/p-versus-np` and `mathematics/computational-complexity`. So write `aliases: [mathematics/algorithms]` and so on.

**Leave to others:** information theory, graph theory and the number theory behind codes (mathematics), electronics and how chips are made (engineering), qubits and quantum algorithms (quantum computing), machine learning (AI and machine learning).

## What to watch

- Security explains why a defence works. A lesson never shows how to break into anything.
- Code in a lesson is short, and explained line by line. The app doesn't run it.

## Next steps, in order

1. **Start from the sources.** They were catalogued on 26 December 2026, each with its licence. [The subject's page](../sources/subjects/computer-science.md) names books and courses to begin with, work packages, the gaps, and what to watch out for. Read a paper itself, and its licence, before you build on it.
2. Read [the subject guide](../docs/subject-guide.md), [the format](../docs/format.md) and [CONTRIBUTING.md](../CONTRIBUTING.md). They win over everything here.
3. List the concepts for all four levels, starting from the contents of two or three of the best books in the catalogue. Search with `uv run nemwer find` before you add one.
4. Group them into units, each with an animal that no other subject has. [animals.md](animals.md) lists those that are taken.
5. Write `curriculum/computer-science/map.yaml` with `complete: true` and one file for each unit. Run `uv run nemwer check computer-science`.
6. Give the map to an independent reader, record the form, repair, and open a pull request with the map alone.
7. Write the lessons unit by unit, after the pattern of `first-look` in quantum mechanics.
