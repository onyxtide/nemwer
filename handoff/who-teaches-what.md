# Which subject teaches what

The agents of the subjects agreed on this on 23 December 2026, so that nothing is taught twice. Six subjects joined on 26 December, and the borders were drawn again for them. Mario decided that the chapters on ecology, microbes and immunity move out of biology. The rest is a choice of the agents, and it can change. If another map teaches an idea, link to it with `needs` or `related`.

The exact ids are in the maps on the branches, and the promises about single ids are in each subject's own page, under "Agreements with other subjects". This page is the overview.

## Maths, computing, physics, chemistry, Earth and space

| Subject | Teaches |
| --- | --- |
| Mathematics | All the mathematics the others need, statistics (tests, regression, overfitting, how to plan a study in outline), gradient descent, information theory, graph theory, the number theory behind codes, chaos in simple equations, game theory, reaction and diffusion as equations, classical error-correcting codes |
| Computer science | Bits, logic gates, algorithms, data structures, what can be computed and how fast, processors, operating systems, networks, databases, programming languages, how computers are defended |
| AI and machine learning | Learning from examples, neural networks, language models, reinforcement learning, how well a model does on new cases, its limits and its fairness |
| Physics | Mechanics, classical waves, heat, electricity, light, statistical physics, relativity, nuclei and particles, solids (bands, semiconductors, superconductivity, quantum Hall effect), plasma, the standard model |
| Quantum mechanics | Superposition, measurement, interference, decoherence, photons, energy levels, lasers, entanglement, Bell's theorem, spin, the exclusion principle, why the periodic table has its shape, open systems, path integrals, quantum fields, interpretations |
| Quantum computing | Qubits, gates, circuits, the Bloch sphere, tensor products as a tool, Bell states, no-cloning, teleportation, channels, fidelity, quantum entropy, algorithms, error correction, hardware |
| Chemistry | Atoms and elements, electron configurations in practice, bonds, molecular orbitals, reactions, redox, free energy, acids, spectroscopy in practice, mass spectra |
| Astrophysics | Stars, how planets form in general, galaxies, black holes, cosmology, telescopes, fusion in the Sun |
| Earth science | The Earth itself: minerals, rocks, plates, earthquakes, volcanoes, landscapes, rivers and groundwater, ice, the ocean as water, weather, climate and its history |
| Space science | The other planets, the Solar System and how our own planets formed, the seasons, the greenhouse effect on planets, orbits, tides, the solar cycle, space weather, spacecraft, habitable zones, life beyond Earth |
| Engineering | Lift, stress, strain, strength, bending, control (feedback, PID, state space, the Kalman filter), sensors, actuators, electronics and how chips are made, antennas, failure and safety, batteries and fuel cells as technology |
| Robotics | How an arm reaches a point, planning a way, finding out where you are and drawing the map at the same time, walking and gripping, soft robots, swarms |

## Life sciences

| Subject | Teaches |
| --- | --- |
| Biology | What is alive, natural selection, speciation, family trees of species, the history and origin of life, the border of life, the embryo as a whole, body size, ageing and behaviour as evolution shapes them, how to plan an experiment |
| Ecology | Food webs, habitats and niches, populations and their models, communities (including keystone species and trophic cascades), ecosystems and their cycles, biodiversity, conservation, life in a warming climate, tipping points, epidemic spread (R0 and herd immunity, as population ecology and maths only) |
| Microbiology and immunology | Bacteria, archaea, viruses, fungi and protists in themselves, how microbes live together and run the cycles of the planet, resistance to antibiotics as evolution, how bodies defend themselves, immune memory, why vaccines work |
| Cell biology | The cell and its parts, membranes and transport in outline, chromatin, mitosis and the cell cycle, signalling, cell death, telomeres, stem cells, organoids, cancer as a behaviour of cells |
| Genetics | DNA as information, reading a gene, chromosomes, meiosis, mutation, drift and gene flow, Hox genes, how sequencing works, CRISPR, oncogenes as genes |
| Biochemistry | Proteins, enzymes, lipids and sugars as molecules, ATP, metabolism, the chemistry of DNA and RNA, polymerases and ribosomes as machines |
| Biophysics | Diffusion, ion channels, membrane potentials as physics, muscle, protein folding, motors and forces, super-resolution, crystallography, cryo-electron microscopy |
| Bioinformatics | Files, alignment, assembly, variant calling, databases, analysis of expression data, structure prediction, model-based and statistical phylogenetics (ML/Bayesian substitution models) |
| Neuroscience | Nerve cells and their impulse, synapses, the senses and what the brain makes of them, body clocks and sleep, learning, hormones as the brain controls them |
| Marine biology | The animal groups of the sea, how a fish's body works, diving mammals, life at vents, coral partners, the biological pump, acidification, marine keystone-species examples (general concept taught in ecology), environmental DNA |
| Botany | Plants: their bodies, growth, senses, partners, evolution and variety |
| Zoology | Animals on land, and animal bodies and behaviour that biology and marine biology leave out |
| Medicine | How the human body works and fails, diseases, genetic diseases and cancer in people |
| Pharmacology | How medicines act, genes and drug response |
| Agriculture | Soil and farming, breeding of crops and farm animals |

## Settled by Mario (24 December 2026)

- **Keystone species and trophic cascades:** taught once, as general ecology. Since 26 December that is in **ecology**. Marine biology links to it for marine examples.
- **Epidemic spread (R0 and herd immunity):** taught in **ecology** since 26 December, strictly as population ecology and maths (no medical advice, doses, or treatment).
- **Model-based / statistical phylogenetics** (maximum-likelihood and Bayesian substitution models): delegated to **bioinformatics**.

## Settled by Mario (26 December 2026)

- **Biology's 11 ecology chapters** are now in **ecology**: `who-eats-whom`, `a-place-to-live`, `populations`, `rivals-hunters-partners`, `communities`, `ecosystems-and-cycles`, `population-models`, `why-so-many-species`, `saving-species`, `warming-world`, `tipping-points`.
- **Biology's 8 chapters on microbes and immunity** are now in **microbiology and immunology**: `life-too-small-to-see`, `bacteria-and-archaea`, `viruses`, `fungi-and-protists`, `first-line-of-defence`, `immune-memory`, `microbes-that-run-the-planet`, `aiming-immunity`.
- Every idea kept its name. A link to its old address, such as `biology/food-web`, still works, because the idea lists it under [`aliases`](../docs/format.md). Use the new address in anything you write.

## Drawn for the six new subjects

The maps of mathematics, engineering and space science aren't merged, so their ideas can still move without a trace. Whoever finishes one of them leaves these out, and links to the new subject instead.

| From | What | To |
| --- | --- | --- |
| Mathematics | The unit `what-can-be-computed`: `algorithms`, `computational-complexity`, `dynamic-programming`, `finite-automata`, `turing-machines`, `halting-problem`, `p-versus-np`, `randomised-algorithms` | Computer science |
| Mathematics | The unit `machines-that-learn`: `classification`, `neural-networks`, `backpropagation`, `universal-approximation`, `kernel-methods`, `attention-mechanism`, `generalisation-puzzle` | AI and machine learning |
| Engineering | The unit `logic-from-switches` (`digital-signal`, `logic-gate`, `adder`, `memory-cell`), and `state-machine`, `processor`, `packet-switching`, `protocol-layers` | Computer science |
| Engineering | The planned units `robot-arms`, `finding-a-way` and `soft-robots`, and dead reckoning, sensor fusion and SLAM | Robotics |
| Space science | `plate-tectonics` and `isostasy` | Earth science |

The merged map of quantum computing links to `mathematics/algorithms`, `mathematics/p-versus-np`, `mathematics/computational-complexity` and `mathematics/neural-networks`. So the maps of computer science and of AI give those four ideas the old address as an alias.

Some neighbours stay where they are: ozone, acid rain, aerosols and dating with isotopes in chemistry, the soils of farms in agriculture, the Coriolis effect in physics, models of the brain in neuroscience, diseases in people in medicine, and medicines against germs in pharmacology.

## Not settled yet

- `ubiquitin-proteasome-system` (cell biology) overlaps with `ubiquitin` and `proteasome` (biochemistry).
- `active-site` and `turnover-number` (chemistry) overlap with `enzyme-pocket` and `km-and-kcat` (biochemistry).
