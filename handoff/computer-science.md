# Handoff: computer science

State on 27 December 2026. The map is merged: 53 units, 348 concepts and 240 lessons, from bits to the open questions about computing. The first unit, `everything-is-bits`, has its five lessons and its checkpoint. The next one is `logic-from-switches`. The subject's sign is a NAND gate, from which every other gate can be built.

## What it teaches

Bits and logic gates, algorithms, data structures, what can be computed and how fast, processors, operating systems, networks, databases, programming languages, how big programs are built, how computers are defended, and what computing does to people and to the planet.

**From others.** These ideas were planned in maps that aren't merged. They are here now, under the same names and with their old address as an alias, such as `aliases: [mathematics/algorithms]`:

- From mathematics: `algorithms`, `big-o-notation`, `computational-complexity`, `dynamic-programming`, `finite-automata`, `turing-machines`, `halting-problem`, `p-versus-np` and `randomised-algorithms`.
- From engineering: `digital-signal`, `logic-gate`, `adder`, `memory-cell`, `state-machine`, `processor`, `packet-switching` and `protocol-layers`. The soldier crab stays with engineering, because no source that we may use tells its story.

**Leave to others:** information theory, graph theory and the number theory behind codes (mathematics), electronics and how chips are made (engineering), qubits and quantum algorithms (quantum computing), machine learning (AI and machine learning).

## What to watch

- Independent readers read every unit. Their remarks stand in [review.yaml](../curriculum/computer-science/review.yaml), and many say what a lesson should explain so that nobody misunderstands a short summary. Read them before you write a lesson.
- Security explains why a defence works. A lesson never shows how to break into anything.
- Code in a lesson is short, and explained line by line. The app doesn't run it.

## The first unit as a pattern

- A lamb leads through the whole unit, drawn as SVG. Two sheep that look left or right are the bits 0 and 1, and later lessons come back to them.
- Each lesson has nine or ten exercises, and no type comes twice in a row. Every lesson has at least one with controls to play with.
- The app draws no steps by itself, so a row of bits is a curve with `floor`. `two-signs-are-enough` and `shorthand-for-bits` show how. In `when`, only a single comparison is allowed, so a helper under `values` stands for "both at once".
- What the readers marked most:
  - A card or a recap that rests on the challenge, which many learners skip. Teach it in a normal step, or leave it out.
  - A place that is one paragraph or one section off, and a claim that joins two sources but names only one.
  - Words such as "many", "often" or "usually" that the source doesn't say, and rules without them where the source is more careful.
  - A reply that praises something the learner may not have done. Several mistakes can lead to the same wrong answer.

## Sources

- **Papers come only from the list that Mario sent on 27 December 2026.** The open textbooks and courses of the catalogue can be used as well. Some papers on [the subject's page](../sources/subjects/computer-science.md) aren't on that list, such as those by Turing, Shannon, Dijkstra, Codd, Lamport, Cook and Hoare. The map doesn't name them.
- Each source was opened, and the passage that teaches the idea was found, before the map named it. Of three surveys only the abstract could be read, so read them in full before a lesson cites them: `hassan-survey-serverless-computing`, `higham-mixed-precision-algorithms-numerical` and `schloss-information-visualization`.
- Most animals come from *Frontiers for Young Minds*: short articles for children, reviewed by scientists, under CC BY 4.0. They are easy to adapt.
- These couldn't be opened, so the map doesn't name them. They may be worth another look:
  - `zheng-modern-cryptography-1` and `zheng-modern-cryptography-2`, for the units on cryptography. Springer Nature is down until 3 January 2027.
  - `cs-field-guide`, for the first units. The University of Canterbury is down until about 5 January 2027.
  - `watt-database-design`, which has a chapter on normal forms, and `hailperin-operating-systems-middleware`. Their sites refused the visit.
- **Gaps.** Each of these has no concept of its own, because no source that we may use teaches it well enough:
  - Normal forms of databases. `splitting-tables` comes closest. `watt-database-design` would fill the gap.
  - Testing a design with users. `what-users-need` and `usability` come closest.
  - Mobile networks beyond the basics, such as how neighbouring cells avoid disturbing each other. `radio-range`, `medium-access` and `mobile-networks` come closest.
- **Ideas for later.** The last reader of the whole list names more in [review.yaml](../curriculum/computer-science/review.yaml), under `map`. These have a source, but no concept yet:
  - Codes that show whether somebody changed a message, made with a shared key: `cybok`. `secure-connection` calls them fingerprints, so its lesson has to explain how the key makes them different from those in `cryptographic-hash`.
  - A first look at why an algorithm is correct, soon after sorting: `erickson-algorithms`. `loop-invariants` comes much later.
  - Natural proofs, one reason why P versus NP is so hard to settle: `aspnes-computational-complexity` has a chapter on them. `relativisation` explains another reason.
- **Not looked for yet:** sources for topics that readers missed in the list as a whole. Two readers named the command line with small scripts, the history of computing, online algorithms, and declarative or logic programming. One named animation, atomic instructions and finding mistakes without running the program. Each could become a concept once it has a source.

## Next steps, in order

1. Read [the subject guide](../docs/subject-guide.md), [the format](../docs/format.md) and [CONTRIBUTING.md](../CONTRIBUTING.md). They win over everything here.
2. Write the lessons unit by unit, after the pattern of `first-look` in quantum mechanics and of `everything-is-bits` here. Each unit gets a pull request of its own.
3. When the maps of mathematics, engineering, robotics, and AI and machine learning are merged, run `uv run nemwer check computer-science` again. It then says which links don't fit.
