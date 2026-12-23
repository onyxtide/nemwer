# Handoff: quantum mechanics

State on 23 December 2026. Written by the agent that worked on this subject, for whoever takes it over.

## In short

- The curriculum map is written in full: 33 units, 181 concepts and 153 lessons, from foundations to expert.
- **No independent reader has checked it.** Three readers were started on 23 December and stopped at a usage limit before they wrote anything down.
- No lesson is written, apart from the example lesson "The cat in the box", which was already on `main`.

## Where things are

| What | Where |
| --- | --- |
| The map | [`curriculum/quantum-mechanics/`](../curriculum/quantum-mechanics) |
| 73 new source records | [`sources/records/`](../sources/records) |
| Where each source treats each idea | [`quantum-mechanics/where-in-the-sources.md`](quantum-mechanics/where-in-the-sources.md) |
| Quotes, doubts and alternatives for each animal story | [`quantum-mechanics/drafts/animals/`](quantum-mechanics/drafts/animals) |
| The tables that the unit files are made from, and the script | [`quantum-mechanics/map/`](quantum-mechanics/map) |
| Records of sources that the map doesn't use yet | [`quantum-mechanics/reserve-records/`](quantum-mechanics/reserve-records) |

You can edit the unit files by hand. To make them again from the tables instead, run this from the root of the repository. It overwrites every unit except `first-look.yaml` and `map.yaml`:

```sh
uv run python handoff/quantum-mechanics/map/gen.py curriculum/quantum-mechanics
```

Choose one of the two ways and stay with it, because a new run throws away changes made by hand.

## What is checked

- `uv run nemwer check quantum-mechanics` finds nothing to fix. It leaves 185 warnings. 183 of them are `map/waiting`, for ids of subjects whose maps aren't on `main` yet. The other two are about a source of the cat lesson.
- `python3 sources/build.py check` passes. It says that two generated pages are older than the data. The guide leaves them alone until after the merge.
- Every new animal story was compared with its source, and the quote is beside it in the drafts. That was done by the agents that wrote the stories, not by an independent reader.
- The text of the sources was searched for every idea outside `first-look`, and the source lists were corrected where a source turned out not to cover its idea.

## What isn't checked

- **The map as a whole.** The review that `first-look` has on `main` is out of date too, because the unit got three more concepts and three more lessons. Until the map is reviewed, `nemwer check --require reviewed` fails, and so does the check of the pull request.
- **The summaries, word for word.** For most ideas only a line or two of the source was read, not the whole passage. Each lesson still has to find its own evidence.
- **Dead links and retractions** of the new records (`uv run nemwer online --since origin/main`). The run was not made.
- **Ten ids in other subjects** that weren't in the plans we saw: `biochemistry/enzyme`, and in quantum computing `quantum-gate`, `quantum-noise`, `magic-states`, `neutral-atom-qubit`, `superconducting-qubit`, `photonic-qubit`, `quantum-key-distribution`, `adiabatic-quantum-computing` and `quantum-simulation`. They are all under `related`, so none of them blocks a lesson.

## Weak points to look at first

- **Seven ideas have no source that a CC BY-SA lesson may adapt:** `stimulated-emission`, `generalised-uncertainty`, `ehrenfest-theorem`, `wkb-approximation`, `zeeman-effect`, `time-dependent-perturbation-theory` and `classical-limit`. They rest on Fitzpatrick and Likharev, both CC BY-NC-SA. A lesson that adapts them has to be CC BY-NC-SA, or needs another source.
- **`bcs-bec-crossover`** rests on short passages of one tutorial (Wolswijk). A better review exists (Sá de Melo, https://doi.org/10.1146/annurev-conmatphys-032922-115341, CC BY by the publisher's deposit), but its page couldn't be opened.
- **`landau-levels`** has Likharev (NonCommercial), and Lahtinen only mentions them. An open textbook passage is missing.
- **`time-reversal`** follows Bradlyn, who shows the pairs of states for electrons in crystals only.
- **The source `moss-false-vacuum-decay-ising`**, used for `instantons`, is a new preprint. Use it for the method, never for its results.
- **Some last sentences of animal stories are comparisons of ours**, so they aren't in the source: mantis shrimp, rooster, octopus and millipede, and "unlike the electrons in this unit" in the moth's.
- **Two animal sources weren't read in full:** for the mantis shrimp only the summary, and for the parrot the wording from search results.

## Agreements with other subjects

These were agreed among the agents of the subjects. The owner of the project hasn't decided them.

- **Keep every concept id of this map.** Other subjects already plan to link to them, above all physics, chemistry, quantum computing and biophysics.
- **Quantum mechanics teaches** superposition, measurement, interference, decoherence, photons, energy levels, lasers, entanglement, Bell's theorem, spin, the exclusion principle, why the periodic table has its shape, density matrices, open systems, path integrals, the Dirac equation, quantum fields and interpretations.
- **Quantum computing teaches** qubits, gates, the Bloch sphere, tensor products as a tool, Bell states, no-cloning, teleportation, the CHSH game, channels, general measurements, purification, fidelity, entropy, algorithms and error correction.
- **Physics teaches** classical waves, bands and semiconductors, superconductivity, the quantum Hall effect, statistical physics, the standard model, the Higgs mechanism and the renormalisation group.
- **Chemistry teaches** electron configurations in practice, bonds, molecular orbitals and spectroscopy.
- **Mathematics teaches** all the mathematics that is needed: complex numbers, matrices, eigenvalues, Fourier transforms, tensor products, groups.
- **Biophysics** has a compass of birds and light harvesting too. The unit `quantum-tricks-of-life` keeps to the quantum side: `hydrogen-tunnelling`, `radical-pair-mechanism` and `coherence-in-photosynthesis`. Biophysics hasn't been told the final ids.
- **Animals** are used only once in all subjects. Each unit file here names its own. The collie was given back, and the millipede took its place. No other subject had the fan worm. Tardigrade, firefly and hummingbird are taken by biology, quantum computing and botany.

The example lesson `the-cat-in-the-box` belongs to pull request 6 and wasn't changed here.

## Next steps, in this order

1. Bring the branch up to date with `main`, and run both checks again.
2. Give the map to an independent reader, as [the guide](../docs/subject-guide.md#independent-readers) says. The sheet has about 100 kB. If it is too long for one reader, let three share it, with units 1 to 11, 12 to 22 and 23 to 33, and join their answers in one form.
3. Record the answers with `uv run nemwer record quantum-mechanics <form> --by ai`, repair the map, and have the changed units read again.
4. Run `uv run nemwer check quantum-mechanics --require reviewed` and `uv run nemwer online --since origin/main`.
5. Take the folder `handoff/` out of the pull request or keep it, as the owner prefers, and merge the map. The owner merges.
6. Write the lessons unit by unit, one pull request for each unit. Start with the rest of `first-look`, then `packets-of-light`. [The guide](../docs/subject-guide.md) has the steps for a lesson.
7. When the maps of quantum computing, physics and mathematics are on `main`, go through the `map/waiting` warnings that are left.

## What saves time

- LibreTexts books can be read page by page. The publisher's pages of Annual Reviews, JSTOR and some of Elsevier refuse automatic requests.
- For papers, the licence that a publisher registered is at `https://api.crossref.org/works/<doi>`. When only the arXiv version is open, the record has to link to that version. This is so for Ko and for Adlam.
- Full texts of open papers come from `https://www.ebi.ac.uk/europepmc/webservices/rest/<PMC id>/fullTextXML`. It sometimes answers with nothing, and a second try helps.
- The downloaded books and papers aren't in this repository, because their licences differ and they are large. Every record has the link.
