# Neuroscience: what the sources cover

Notes of 23 December 2026, for writing the map and the lessons. The full list with licences is [`sources/subjects/neuroscience.md`](../../sources/subjects/neuroscience.md), and the rules are in [`CONTRIBUTING.md`](../../CONTRIBUTING.md).

## The books

- **Ju, *Neuroscience: Canadian 2nd Edition*** (CC BY, record `ju-neuroscience`). Units 2 to 4 seem to be the authors' own: injured nerve fibres, stroke, multiple sclerosis, long-term loss of nerve cells, patch clamp, tools for circuits, chemogenetics, Cre-Lox, viruses that carry genes, models in a dish, gut microbes, exercise, art and contemplation. Unit 1 (1.1 to 1.9) looks like older OpenStax text, because its addresses name "Anatomy & Physiology", "Concepts of Biology" and "Microbiology". Treat it by the rules for [older OpenStax copies](../../sources/README.md#older-openstax-copies). The record says `ai_terms: none-seen` and should be brought up to date once somebody has read those pages again.
- **Hutchins, *On Becoming a Neuroscientist*** (record `hutchins-becoming-neuroscientist`). The licence changes from page to page, so check it in [`book-chapters.txt`](book-chapters.txt) and in the footer of the page itself.
  - CC BY-SA: the nerve cell, its molecules and electricity, synapses, signalling molecules, receptors, history, brain anatomy, coverings and fluid of the brain, blood–brain barrier, seeing, smell and taste, gut and autonomic nerves, movement, sex and the brain, Alzheimer's, prions, and the chapters "for Physician Assistants".
  - All rights reserved: every chapter called "Cellular & Molecular Neuroscience: …", herniation, electroneurodiagnostics, mathematical analysis and most case studies.
  - Nearly empty: most of the pathways for touch and pain, hearing, balance, language, rhythms and reward.
- **Others for CC BY-SA lessons:** `shook-science-sleep`, `neuromatch-computational-neuroscience`, `oreilly-computational-cognitive-neuroscience`, `chang-dartbrains`, `navarro-learning-statistics-r`, `nolan-applied-human-anatomy`.
- **To cite, not to adapt:** `uthealth-neuroscience-online` covers nearly every topic of the foundations and the core, chapter by chapter, from https://nba.uth.tmc.edu/neuroscience/s1/chapter01.html on.
- **Only for NonCommercial lessons:** `henley-foundations-neuroscience`, `hedges-introduction-neuroscience`, `lim-open-neuroscience-initiative`, `hall-introduction-biological-psychology`, `leclair-neuroscience`.

The two main books are thin on touch and pain, hearing and balance, language, body rhythms and reward. Plan on the review papers there.

## Open reviews by topic

All 99 are CC BY according to the project's paper list, so `python3 sources/build.py record <doi>` starts a record for each. They were chosen by their titles and not read yet. The list also holds 302 explainers of *Frontiers for Young Minds*, which are good for everyday comparisons.

**Touch and pain**

- [How Instructions, Learning, and Expectations Shape Pain and Neurobiological Responses](https://doi.org/10.1146/annurev-neuro-101822-122427), 2023
- [Roles of mechanosensitive channel Piezo1/2 proteins in skeleton and other tissues](https://doi.org/10.1038/s41413-021-00168-8), 2021
- [TRPV1: Structure, Endogenous Agonists, and Mechanisms](https://doi.org/10.3390/ijms21103421), 2020

**The eye**

- [The Retina-Based Visual Cycle](https://doi.org/10.1146/annurev-vision-100820-083937), 2024
- [Behavior-Specific Computations in the Vertebrate Retina](https://doi.org/10.1146/annurev-vision-102122-104700), 2025
- [Non-Image-Forming Functions of Intrinsically Photosensitive Retinal Ganglion Cells](https://doi.org/10.1146/annurev-neuro-112723-035532), 2025
- [Seeing the Light: Perception and Discrimination of Illumination Color](https://doi.org/10.1146/annurev-vision-121423-013755), 2025

**Seeing with the brain**

- [The Quest for an Integrated Set of Neural Mechanisms Underlying Object Recognition in Primates](https://doi.org/10.1146/annurev-vision-112823-030616), 2024
- [Perception and Memory in the Ventral Visual Stream and Medial Temporal Lobe](https://doi.org/10.1146/annurev-vision-120222-014200), 2023
- [Neuronal Representations Supporting Three-Dimensional Vision in Nonhuman Primates](https://doi.org/10.1146/annurev-vision-111022-123857), 2023
- [What V1 Damage Can Teach Us About Visual Perception and Learning](https://doi.org/10.1146/annurev-vision-110323-112823), 2025
- [Using Illusions to Track the Emergence of Visual Perception](https://doi.org/10.1146/annurev-vision-103023-012730), 2024
- [Visual Functions of the Primate Superior Colliculus](https://doi.org/10.1146/annurev-vision-111022-123817), 2023
- [A Whole-Brain Topographic Ontology](https://doi.org/10.1146/annurev-neuro-082823-073701), 2024
- [How Flies See Motion](https://doi.org/10.1146/annurev-neuro-080422-111929), 2023
- [Optimization in Visual Motion Estimation](https://doi.org/10.1146/annurev-vision-101623-025432), 2024

**Hearing and balance**

- [Harmony in the Molecular Orchestra of Hearing: Developmental Mechanisms from the Ear to the Brain](https://doi.org/10.1146/annurev-neuro-081423-093942), 2024
- [Cortical Integration of Vestibular and Visual Cues for Navigation, Visual Processing, and Perception](https://doi.org/10.1146/annurev-neuro-120722-100503), 2023

**Smell**

- [Developing and maintaining a nose-to-brain map of odorant identity](https://doi.org/10.1098/rsob.220053), 2022
- [Canine Olfaction: Physiology, Behavior, and Possibilities for Practical Applications](https://doi.org/10.3390/ani11082463), 2021

**Movement**

- [Spinal Interneurons: Diversity and Connectivity in Motor Control](https://doi.org/10.1146/annurev-neuro-083122-025325), 2023
- [Sensory Feedback and the Dynamic Control of Movement](https://doi.org/10.1146/annurev-neuro-112723-042229), 2025
- [Circuit Modules for Flexible Locomotion](https://doi.org/10.1146/annurev-neuro-112723-061241), 2025
- [Prediction signals in the cerebellum: Beyond supervised motor learning](https://doi.org/10.7554/elife.54073), 2020
- [Cerebellar Functions Beyond Movement and Learning](https://doi.org/10.1146/annurev-neuro-100423-104943), 2024
- [How does the cerebellum contribute to cognitive functions?](https://doi.org/10.1371/journal.pbio.3003688), 2026
- [Fundamental processes in sensorimotor learning: Reasoning, refinement, and retrieval](https://doi.org/10.7554/elife.91839), 2024
- [Functional and molecular insights into muscle proprioceptors](https://doi.org/10.7554/elife.106803), 2025
- [The integrated brain network that controls respiration](https://doi.org/10.7554/elife.83654), 2023

**Brain and body**

- [Neurobiology of Thirst and Hunger Drives](https://doi.org/10.1146/annurev-neuro-112723-032328), 2025
- [Role of the gut–brain axis in energy and glucose metabolism](https://doi.org/10.1038/s12276-021-00677-w), 2022
- [Dynamics of ACTH and Cortisol Secretion and Implications for Disease](https://doi.org/10.1210/endrev/bnaa002), 2020

**Emotion and stress**

- [Neural Circuits for Emotion](https://doi.org/10.1146/annurev-neuro-111020-103314), 2023
- [Understanding Emotions: Origins and Roles of the Amygdala](https://doi.org/10.3390/biom11060823), 2021
- [Neurobiological links between stress and anxiety](https://doi.org/10.1016/j.ynstr.2019.100191), 2019

**The social brain**

- [Neural mechanisms of social homeostasis](https://doi.org/10.1111/nyas.14016), 2019
- [Specialized Networks for Social Cognition in the Primate Brain](https://doi.org/10.1146/annurev-neuro-102522-121410), 2023
- [Neural Control of Sexually Dimorphic Social Behavior: Connecting Development to Adulthood](https://doi.org/10.1146/annurev-neuro-121522-110856), 2023
- [Neural Circuits Underlying Sexually Dimorphic Innate Behaviors](https://doi.org/10.1146/annurev-neuro-112723-034621), 2025

**Reward and choice**

- [Amygdala-cortical collaboration in reward learning and decision making](https://doi.org/10.7554/elife.80926), 2022
- [Adaptive Cost-Benefit Control Fueled by Striatal Dopamine](https://doi.org/10.1146/annurev-neuro-112723-025228), 2025

**Building a brain**

- [New insights into the development of the human cerebral cortex](https://doi.org/10.1111/joa.13055), 2019
- [Molecular Signatures in Cortical Development](https://doi.org/10.1146/annurev-neuro-091823-014001), 2025
- [The Slit–Robo signalling pathway in nervous system development: a comparative perspective from vertebrates and invertebrates](https://doi.org/10.1098/rsob.250026), 2025
- [Development of the Binocular Circuit](https://doi.org/10.1146/annurev-neuro-111020-093230), 2024

**A brain that changes**

- [A Critical Look at Critical Periods](https://doi.org/10.1146/annurev-vision-101322-110319), 2025
- [Beyond the Hippocampus and the SVZ: Adult Neurogenesis Throughout the Brain](https://doi.org/10.3389/fncel.2020.576444), 2020
- [Exploring the Role of Neuroplasticity in Development, Aging, and Neurodegeneration](https://doi.org/10.3390/brainsci13121610), 2023

**Attention**

- [Decoding Covert Visual Attention in Space and Time from Neural Signals](https://doi.org/10.1146/annurev-vision-101322-011902), 2025

**Glia, blood and barriers**

- [Astrocytes as Key Regulators of Neural Signaling in Health and Disease](https://doi.org/10.1146/annurev-neuro-112723-035356), 2025
- [The Many Lives of an Oligodendrocyte Precursor Cell](https://doi.org/10.1146/annurev-neuro-112723-025806), 2025
- [Oligodendrocytes in Development, Myelin Generation and Beyond](https://doi.org/10.3390/cells8111424), 2019
- [Aquaporin-4-dependent glymphatic solute transport in the rodent brain](https://doi.org/10.7554/elife.40070), 2018
- [Meningeal Lymphatics in Central Nervous System Diseases](https://doi.org/10.1146/annurev-neuro-113023-103045), 2024
- [Cross-talk between energy and redox metabolism in astrocyte-neuron functional cooperation](https://doi.org/10.1042/ebc20220075), 2023

**Space and memory**

- [How the Hippocampal Cognitive Map Supports Flexible Navigation](https://doi.org/10.1146/annurev-neuro-112723-023341), 2025
- [Grid Cells in Cognition: Mechanisms and Function](https://doi.org/10.1146/annurev-neuro-101323-112047), 2024
- [Replay and Ripples in Humans](https://doi.org/10.1146/annurev-neuro-112723-024516), 2025
- [Learning, Fast and Slow: Single- and Many-Shot Learning in the Hippocampus](https://doi.org/10.1146/annurev-neuro-102423-100258), 2024

**Synapses and plasticity**

- [Phase Separation–Mediated Compartmentalization Underlies Synapse Formation and Plasticity](https://doi.org/10.1146/annurev-neuro-112723-040159), 2025
- [Structural insights into NMDA receptor pharmacology](https://doi.org/10.1042/bst20230122), 2023
- [Silent Synapses in the Adult Brain](https://doi.org/10.1146/annurev-neuro-112723-032924), 2025

**Clocks and sleep**

- [Circadian Rhythms and Astrocytes: The Good, the Bad, and the Ugly](https://doi.org/10.1146/annurev-neuro-100322-112249), 2023
- [Genomics of circadian rhythms in health and disease](https://doi.org/10.1186/s13073-019-0704-0), 2019
- [Effects of light on human circadian rhythms, sleep and mood](https://doi.org/10.1007/s11818-019-00215-x), 2019
- [Chronotype and Social Jetlag: A (Self-) Critical Review](https://doi.org/10.3390/biology8030054), 2019

**Tools for watching and steering neurons**

- [SpikeInterface, a unified framework for spike sorting](https://doi.org/10.7554/elife.61834), 2020
- [Adeno-Associated Virus Toolkit to Target Diverse Brain Cells](https://doi.org/10.1146/annurev-neuro-111020-100834), 2022
- [From Blur to Brilliance: The Ascendance of Advanced Microscopy in Neuronal Cell Biology](https://doi.org/10.1146/annurev-neuro-111020-090208), 2024

**Brain imaging**

- [Ultra-High Field Imaging of Human Visual Cognition](https://doi.org/10.1146/annurev-vision-111022-123830), 2023
- [EEG Source Imaging: A Practical Review of the Analysis Steps](https://doi.org/10.3389/fneur.2019.00325), 2019
- [Visual Representations: Insights from Neural Decoding](https://doi.org/10.1146/annurev-vision-100120-025301), 2023
- [Navigating the garden of forking paths for data exclusions in fear conditioning research](https://doi.org/10.7554/elife.52465), 2019

**The neural code**

- [Two Sides of the Same Coin: Efficient and Predictive Neural Coding](https://doi.org/10.1146/annurev-vision-112122-020941), 2023

**Circuits and rhythms**

- [Cortical Layer-Dependent Signaling in Cognition: Three Computational Modes of the Canonical Circuit](https://doi.org/10.1146/annurev-neuro-081623-091311), 2024
- [The gamma rhythm as a guardian of brain health](https://doi.org/10.7554/elife.100238), 2024
- [Pareto optimality, economy–effectiveness trade-offs and ion channel degeneracy: improving population modelling for single neurons](https://doi.org/10.1098/rsob.220073), 2022

**Learning rules**

- [The Computational and Neural Bases of Context-Dependent Learning](https://doi.org/10.1146/annurev-neuro-092322-100402), 2023
- [The free energy principle made simpler but not too simple](https://doi.org/10.1016/j.physrep.2023.07.001), 2023
- [Predictive Processing: A Circuit Approach to Psychosis](https://doi.org/10.1146/annurev-neuro-100223-121214), 2024

**Dynamics of many neurons**

- [Topological Neuroscience: Linking Circuits to Function](https://doi.org/10.1146/annurev-neuro-112723-034315), 2025
- [Control Principles of Neural Dynamics Revealed by the Neurobiology of Timing](https://doi.org/10.1146/annurev-neuro-091724-015512), 2025

**Migraine and stroke**

- [Meningeal Mechanisms and the Migraine Connection](https://doi.org/10.1146/annurev-neuro-080422-105509), 2023
- [Neuroinflammation: friend and foe for ischemic stroke](https://doi.org/10.1186/s12974-019-1516-2), 2019

**Dementia and dying nerve cells**

- [The neuropathological diagnosis of Alzheimer’s disease](https://doi.org/10.1186/s13024-019-0333-5), 2019
- [Cryo-EM structures of τ filaments from human brain](https://doi.org/10.1042/ebc20210025), 2021
- [Lost in translation: Inconvenient truths on the utility of mouse models in Alzheimer’s disease research](https://doi.org/10.7554/elife.90633), 2024

**Mental health**

- [Genetic Causes and Modifiers of Autism Spectrum Disorder](https://doi.org/10.3389/fncel.2019.00385), 2019
- [From Organoids to Assembloids: Experimental Approaches to Study Human Neuropsychiatric Disorders](https://doi.org/10.1146/annurev-neuro-112723-023232), 2025

**Mending nerves**

- [Axon death signalling in Wallerian degeneration among species and in disease](https://doi.org/10.1098/rsob.190118), 2019
- [Schwann cell remyelination of the central nervous system: why does it happen and what are the benefits?](https://doi.org/10.1098/rsob.200352), 2021
- [Age-dependent regenerative mechanisms in the brain](https://doi.org/10.1042/bst20230547), 2024
- [Therapeutic Potential of PTBP1 Inhibition, If Any, Is Not Attributed to Glia-to-Neuron Conversion](https://doi.org/10.1146/annurev-neuro-092822-083410), 2023
- [Therapeutic Potential of PTB Inhibition Through Converting Glial Cells to Neurons in the Brain](https://doi.org/10.1146/annurev-neuro-083022-113120), 2023

**Brain meets machine**

- [EEG-Based Brain-Computer Interfaces Using Motor-Imagery: Techniques and Challenges](https://doi.org/10.3390/s19061423), 2019
- [Toward Optogenetic Hearing Restoration](https://doi.org/10.1146/annurev-neuro-070623-103247), 2024
- [Circuit-Specific Deep Brain Stimulation Provides Insights into Movement Control](https://doi.org/10.1146/annurev-neuro-092823-104810), 2024

**Minds and machines**

- [What Do Visual Neural Networks Learn?](https://doi.org/10.1146/annurev-vision-110323-112903), 2025
- [Digital Twin Studies for Reverse Engineering the Origins of Visual Intelligence](https://doi.org/10.1146/annurev-vision-101322-103628), 2024
The two papers on PTB under "Mending nerves" disagree about whether glia can be turned into nerve cells. Say so if a lesson touches it.

## Reaching the pages from a cloud machine

- Plain `curl` worked for doi.org, Crossref, PubMed Central, Europe PMC, OpenAlex, Wikipedia, Project Gutenberg, archive.org, nba.uth.tmc.edu, dartbrains.org, book.compcogneuro.org, neuronaldynamics.epfl.ch, frontiersin.org, nobelprize.org and app.pan.pl.
- Both Pressbooks sites, Annual Reviews, the Royal Society, eLife, Cell Press, JSTOR and The Company of Biologists refused it. They could be read through Tavily, PubMed or bioRxiv.
- The full text of an open paper comes from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=<number>`, one paper at a time. Europe PMC's own full-text address failed when several papers were asked for at once.
