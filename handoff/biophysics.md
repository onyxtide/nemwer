# Handoff: biophysics

State on 23 December 2026, when the work stopped. Everything for this subject is on the branch `claude/project-thread-inxv82`.

## In short

- The curriculum map is drafted in full, in a short form of its own: 31 units, 175 concepts (13 foundations, 71 core, 71 advanced, 20 expert), 143 lessons and 31 checkpoints.
- It is **not yet in the format of the repository**. There is no `curriculum/biophysics/` folder, so `nemwer check biophysics` has nothing to check.
- Each unit has an animal with a source that was opened. The stories themselves and their source records are not written yet.
- **Most concept summaries were written from general knowledge and have not been compared with a source.** [CLAUDE.md](../CLAUDE.md) forbids that for finished work, so check each one before the map is merged.
- No lesson, drawing, 3D model or source record exists. No independent reader has seen anything.

## Files

| File | What it holds |
| --- | --- |
| [map-draft-units-01-09.txt](biophysics/map-draft-units-01-09.txt), [10-18](biophysics/map-draft-units-10-18.txt), [19-31](biophysics/map-draft-units-19-31.txt) | the map draft, in teaching order |
| [fact-lookups.md](biophysics/fact-lookups.md) | open papers found for 49 facts, mostly numbers. Only the first 17 rows were looked at |

Each line of the draft starts with a letter, and its fields are split by `|`:

```
U unit id | title | question
S summary of the unit
C concept id | level (f, c, a, e) | title | summary | needs | related | aliases | sources
L lesson id | title | short title | goal | concepts it teaches
X title of the checkpoint | goal
```

A small script on 23 December found: no id twice, each concept taught by exactly one lesson, no need that is harder or comes later within biophysics, and every named source record exists. It did not check the ids of other subjects. 41 summaries are longer than the advised 25 words (the longest has 31, the hard limit is 40). 87 concepts name no source yet.

## Next steps, in order

1. Read [the subject guide](../docs/subject-guide.md) and [the format](../docs/format.md).
2. Put the ids of engineering into the draft (see [below](#agreements-with-other-subjects)).
3. Compare every summary with an opened source, numbers first, and add the source to the concept.
4. Write the 31 animal stories, at most 40 words each, and a record for each source. The table below has the facts.
5. Turn the draft into `curriculum/biophysics/map.yaml` (`complete: true`) and one file per unit.
6. Run `uv run nemwer check biophysics` and `python3 sources/build.py check`.
7. Give the map to an independent reader, repair, and open a pull request with the map alone.
8. Then write the lessons, one pull request per unit, starting with `the-right-size`.

## The animals

"Read" means that the passage was opened. Closed sources can only be cited, in our own words. In the first column is the unit.

| Unit | Animal | What the source says | Source |
| --- | --- | --- | --- |
| the-right-size | rhinoceros-beetle | walked on a treadmill with loads of more than 30 times its body mass. Abstract read | [Kram 1996](https://doi.org/10.1242/jeb.199.3.609) |
| never-still | hellbender | takes in over 90 % of its oxygen from the water, through the skin; its lungs are poor respiratory organs. Abstract read in PubMed | [Guimond and Hutchison 1973](https://doi.org/10.1126/science.182.4118.1263) |
| strong-but-light | hero-shrew | a man of some 160 pounds stood on one, barefoot and on one leg, for minutes, and it was none the worse. Field notes by Herbert Lang, about page 782. Read. Why it has such a spine is unknown ([Stanley 2013](https://doi.org/10.1098/rsbl.2013.0486)) | [Allen 1917](https://archive.org/details/bulletin-american-museum-natural-history-37-769-784) |
| blood-and-breath | rat-snake | its heart lies 17.35 % of the body length from the head, against 33.32 % in ground-dwelling cottonmouths. Read | [PMC5518608](https://doi.org/10.1002/jmor.20697) |
| warm-bodies | opah | the first fully warm-blooded fish; warm and cold vessels wind around each other in its gills. Read | [NOAA Fisheries 2015](https://www.fisheries.noaa.gov/feature-story/warm-blood-makes-opah-agile-predator) |
| running-on-springs | bushbaby | its jump needs about 15 times the power of its muscles; elastic recoil gives it at the end. Read | [Aerts 1998](https://doi.org/10.1098/rstb.1998.0313) |
| through-air-and-water | flying-fish | swims in water and glides above it; a computer model glided up to 45.4 m. Abstract read | [Deng 2019](https://doi.org/10.1088/1748-3190/ab23e6) |
| swimming-in-syrup | scallop | Purcell's scallop theorem. Read. The open paper [Qiu 2014](https://doi.org/10.1038/ncomms6119) (CC BY) states the theorem too and is easier to link | [Purcell 1977](https://doi.org/10.1119/1.10903) |
| living-in-salty-water | backswimmer | holds a film of air on the upper side of its wing cases, up to a flow of 5 m/s. For how many days still has to be read again | [Beilstein J. Nanotechnol. 2, 17](https://doi.org/10.3762/bjnano.2.17), CC BY |
| molecules-that-choose | deer-mouse | high-altitude mice mostly have haemoglobin that binds oxygen more tightly, because DPG affects it less. Abstract read | [Storz 2009](https://doi.org/10.1073/pnas.0905224106) |
| proteins-that-fold | llama | a piece of its antibody unfolds reversibly, with a melting point of 333 K. Abstract read | [Pérez 2001](https://doi.org/10.1021/bi0009082) |
| springy-molecules | darwins-bark-spider | anchor threads up to 25 m across rivers; toughest silk known in 2010. Read | [Agnarsson 2010](https://doi.org/10.1371/journal.pone.0011234), CC BY |
| soft-skins | carp | in the cold its liver raises an enzyme that restores the fluidity of membranes. Abstract read | [Tiku 1996](https://doi.org/10.1126/science.271.5250.815) |
| gates-and-pumps | shore-crab | Skou found the sodium-potassium pump in ground nerve membranes of crabs. Read, pages 184 and 185 of the Nobel lecture | [Skou 1997](https://www.nobelprize.org/prizes/chemistry/1997/skou/lecture/) |
| living-voltage | electric-eel | three species instead of one; 860 V measured in one of them. Read | [de Santana 2019](https://doi.org/10.1038/s41467-019-11690-z), CC BY |
| equations-of-a-nerve | fainting-goat | "fainting" is spasms of the muscles, set off by a sight, touch or sound, for up to a minute. Read | *Laboratory Animal Medicine* 2015, [PMC7149867](https://pmc.ncbi.nlm.nih.gov/articles/PMC7149867/); the chloride channel is in [Beck 1996](https://doi.org/10.1073/pnas.93.20.11248) |
| molecular-motors | black-tetra | with kinesin blocked, pigment grains in skin cells still gathered but hardly spread. Abstract read | [Rodionov 1991](https://doi.org/10.1073/pnas.88.11.4956) |
| the-muscle-machine | bumblebee | X-ray films at 5,000 frames a second suggest that a stretch triggers each wing beat. Abstract read | [Iwamoto and Yagi 2013](https://doi.org/10.1126/science.1237266) |
| the-beating-heart | bulldog | stood in jars of salt water at the Royal Society on 12 May 1909 to show its heartbeat; Parliament asked whether that was cruel. Read. The debate doesn't give the dog's name | [Hansard, 8 July 1909](https://api.parliament.uk/historic-hansard/commons/1909/jul/08/royal-society-conversazione-public) |
| cells-under-stress | starlet-sea-anemone | a pressurised capsule shoots out a coiled thread that turns inside out. Read | [Karabulut 2022](https://doi.org/10.1038/s41467-022-31090-0), CC BY |
| sound-and-hearing | katydid | its tiny ears have an eardrum, a lever and a fluid that sorts notes, as ours do. Abstract read | [Montealegre-Z. 2012](https://doi.org/10.1126/science.1225271) |
| catching-light | four-eyed-fish | each eye has two corneas and two pupils, to see in air and in water at once. Abstract read. That it swims at the surface needs another source | [Salgado 2022](https://doi.org/10.3389/fnins.2022.995469), CC BY |
| glowing-molecules | crystal-jelly | Shimomura collected it in Friday Harbor in 1961; green fluorescent protein comes from it. Read | [Nobel Prize 2008](https://www.nobelprize.org/prizes/chemistry/2008/popular-information/) |
| radiation-and-cells | brine-shrimp | of the eggs hit by a heavy cosmic particle on Apollo flights 10 % became swimming larvae, against 90 % on the ground and 45 % of eggs flown but not hit. Read, page 351. The page doesn't say which flight | [NASA SP-368](https://ntrs.nasa.gov/citations/19760005580) |
| shapes-of-molecules | turkey | the shape of a turkey receptor for adrenaline was solved after small changes made it more stable. Abstract read | [Warne 2008](https://doi.org/10.1038/nature07101) |
| one-molecule-at-a-time | abalone | its shell resists cracks 3,000 times better than the pure mineral; the glue opens in steps. First paragraph read | [Smith 1999](https://doi.org/10.1038/21607) |
| crowds-and-droplets | sandcastle-worm | its glue proteins carry opposite charges. The idea of a dense liquid inspired synthetic glues, but the worm itself seems not to work that way, so the story must say so. Read | [Stewart 2011](https://doi.org/10.1016/j.cis.2010.10.009) |
| patterns-and-clocks | ocellated-lizard | over four years its scales turned green or black by the colours of their neighbours. Abstract read | [Manukyan 2017](https://doi.org/10.1038/nature22031) |
| cells-that-measure | great-peacock-moth | about forty males came in one evening to a female that hatched on 6 May. Read, chapter "The Great Peacock" | [Fabre](https://www.gutenberg.org/ebooks/66762), public domain |
| molecules-in-a-computer | gila-monster | exendin-4 comes from its saliva. Read. **Still open:** that the tiny Trp-cage protein made from it is a test for simulations was not found there; try [Neidigh 2002](https://doi.org/10.1038/nsb798) | [Horváth 2024](https://doi.org/10.1021/acs.jmedchem.4c01553), CC BY |
| far-from-balance | fire-ant | a single ant struggles in water, a raft of linked ants floats for days. Abstract read | [Mlot 2011](https://doi.org/10.1073/pnas.1016658108) |

## Facts seen in a source

These numbers of the draft were found in an open paper, but only in a short passage: DNA bends at about 50 nm ([10.3390/molecules27227769](https://doi.org/10.3390/molecules27227769)); tens of atmospheres in viruses ([10.1016/j.virusres.2026.199767](https://doi.org/10.1016/j.virusres.2026.199767)); proteins are stable by about 5 to 15 kcal/mol ([10.1007/s00894-026-07034-6](https://doi.org/10.1007/s00894-026-07034-6)); bacteria can't coast ([10.1140/epje/s10189-021-00106-w](https://doi.org/10.1140/epje/s10189-021-00106-w)); air rises outside the wingtips of a flying bird ([10.1073/pnas.2606668123](https://doi.org/10.1073/pnas.2606668123)). For Q10 there is only one study of wasp larvae and pupae so far, with 2.2 to 2.6.

## Agreements with other subjects

The subjects agreed on these with each other. The owner of the project did not decide them.

- **Fixed ids of biophysics** that others link to: `diffusion`, `brownian-motion`, `random-walk` (foundations); `ficks-law`, `flow-through-a-tube`, `scallop-theorem`, `entropic-spring`, `membrane-capacitance`, `nernst-potential`, `goldman-equation`, `ion-channels`, `muscle-contraction`, `hydrophobic-effect`, `charge-screening`, `osmotic-pressure`, `light-absorption`, `fluorescence` (core); `einstein-relation`, `viscoelasticity`, `depletion-force`, `synchronisation`, `molecular-dynamics`, `force-field`, `patch-clamp`, `hodgkin-huxley-model`, `cable-equation` (advanced); `active-matter`, `enhanced-sampling`, `conformational-ensemble` (expert).
- **Engineering** teaches the general ideas, and these ids are not in the draft yet: `lift`, `angle-of-attack`, `stall`, `stress`, `strain`, `youngs-modulus`, `strength`, `toughness`, `bending` (foundations); `glide-ratio`, `second-moment-of-area`, `buckling`, `stress-concentration` (core); `fracture-toughness`, `crack-growth`, `composite-material` (advanced). They belong in the `needs` of `tissue-stiffness`, `hollow-bones`, `tough-tissues` and `animal-gliding`, and the aliases `glide-ratio` and `fracture-toughness` should then go. Biophysics keeps the living side.
- **Bioinformatics** teaches `structure-prediction`, `coevolving-positions`, `prediction-confidence` (advanced) and `alternative-conformations` (expert). Biophysics keeps force fields, molecular dynamics and ensembles.
- **Physics** teaches thermal motion, viscosity, Reynolds number, Boltzmann distribution, `resolution-limit`, detailed balance, the fluctuation theorem and Landauer's principle. **Mathematics** teaches `reaction-diffusion` and `cellular-automata`, **biology** `metabolic-scaling` and `allometry`.
- **Cell biology** teaches cells, membranes and motors as parts of a cell, **neuroscience** nerve cells and their impulse, **chemistry** hydrogen bonds, entropy and activation energy, **quantum mechanics** photons, spin and magnetic resonance.
- **Biochemistry** teaches protein structure, chaperones, haemoglobin, enzyme kinetics and ATP. Its ids were not confirmed, so the draft doesn't use them.
- The 31 animals above are reserved for biophysics. No other subject may use them.

## Good to know

- `sources/subjects/biophysics.md` lists the open sources. There is no open general textbook of biophysics, so most units rest on review papers.
- To see whether something is missing, compare the map with the contents of Davidovits, *Physics in Biology and Medicine*, Phillips, *Physical Biology of the Cell*, and Nelson, *Biological Physics*. That has not been done with the books open.
- Europe PMC gives abstracts and open full texts to a script. The web pages of PMC turn scripts away after a while.
