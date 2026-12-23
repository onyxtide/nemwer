# Astrophysics: where the work stands

State of 23 December 2026. Work stopped in the middle of the curriculum map. No lesson exists yet.

## In short

- The whole map is drafted as text: 44 units, 306 concepts, 156 lessons and 44 checkpoints, from the turning sky to cosmic inflation.
- It is **not** in the format of the repository yet, so `curriculum/astrophysics/` doesn't exist and `nemwer check` has never seen it.
- Nobody but its author has read it, and most of its facts have not been checked against a source.

## What is here

| File | What it holds |
| --- | --- |
| [`astrophysics/units-01-10.txt`](astrophysics/units-01-10.txt) | foundations |
| [`astrophysics/units-11-20.txt`](astrophysics/units-11-20.txt) | core |
| [`astrophysics/units-21-35.txt`](astrophysics/units-21-35.txt) | advanced |
| [`astrophysics/units-36-44.txt`](astrophysics/units-36-44.txt) | expert. The roughest part: written down last, from notes |
| [`astrophysics/sources.md`](astrophysics/sources.md) | what the short source names in the drafts stand for |
| [`astrophysics/animals.md`](astrophysics/animals.md) | the source behind each animal, and what it says |
| [`astrophysics/parse.py`](astrophysics/parse.py) | reads the drafts into Python and counts words. Run it inside that folder |
| [`astrophysics/crossref.py`](astrophysics/crossref.py) | looks up many DOIs at once, with a neutral client name |
| [`sources/records/bono-cepheids-distance-indicators-stellar.yaml`](../sources/records/bono-cepheids-distance-indicators-stellar.yaml) | the one new source record |

The drafts use one line for each thing:

```
== unit-id | Title
? question          = summary
@ animal model | name | source record | link
~ where the source says it        > story
* concept-id | title | level (f, c, a, e) | needs | related | aliases | sources
  summary
- lesson-id | title | short title (empty: same as the title) | teaches
  goal
! checkpoint title | goal
```

## Done

- The course is planned against the tables of contents of the open textbooks in the catalogue, mainly `quarles-modern-astrophysics`, `quarles-cosmology` and `knox-cosmology-workbook`.
- Every animal has a source that was opened, and the facts found there are in `animals.md`.
- A quick script found no concept or lesson id used twice, every concept taught by exactly one lesson, and no need inside the subject that is harder than its concept or comes too late.

## Unfinished or unchecked

- **Facts.** The summaries of concepts were largely written from general knowledge. The sources beside them were chosen by title and table of contents, and most of the papers were not opened. By the rules of this repository each claim has to be found in a source. Start with the numbers.
- **Stories.** They were written after the sources were read, and nobody has compared the wording again. The one of the olm ends with a claim that its source doesn't make. Some last sentences compare the animal with a star or the universe; that comparison is ours. The `where` texts need a second look too.
- **Records.** About 80 papers and nearly all animal sources still need a record. `sources/build.py record <doi>` makes one for papers of the list. It names this project in its request to Crossref; `crossref.py` doesn't.
- **No source yet:** `fast-blue-optical-transients`, `time-domain-surveys`, `early-galaxies`. Weak ones: `sunyaev-zeldovich-effect`, `ram-pressure-stripping`, `long-gamma-ray-bursts`, `lithium-problem`, `matter-antimatter-asymmetry`, `blind-analysis`, `look-elsewhere-effect`.
- **Length.** Four stories are over 40 words (light-leaving-a-star, exploding-stars, crowds-of-stars, not-fooling-ourselves), and four summaries are at 26 words where 25 is better. `parse.py` lists them.
- **Links to other subjects** follow the plans of those subjects. Only quantum mechanics had a merged map when this was written, so check every `physics/…`, `mathematics/…`, `space-science/…` and `chemistry/…` id again.
- Recent results that may change: `pulsar-timing-arrays`, `evolving-dark-energy`, `s8-tension`, `hubble-tension`, `black-hole-mergers`, `early-galaxies`.

## Agreed with other subjects

- **Space science** teaches the Solar System, orbits, tides, helioseismology, the solar cycle, space weather, habitable zones and life beyond Earth. It tells how our own planets formed and moved. Astrophysics teaches how planets form in general.
- These ids were promised to space science and should stay: `star-colours`, `starlight-spectra`, `fusion-in-the-sun`, `stellar-temperature`, `hydrostatic-equilibrium`, `proton-proton-chain`, `cno-cycle`, `planet-migration`, `cosmic-ray-acceleration`. In the draft `planet-migration` is advanced, not expert as first announced.
- **Physics** teaches relativity, nuclei and particles, and leaves telescopes and black holes to astrophysics.
- **Quantum mechanics** teaches black bodies, spectral lines, tunnelling and degeneracy pressure.
- **Mathematics** teaches statistics, including Bayesian inference. Its ids were confirmed as final by its author.
- **Neuroscience** leaves the jumping spider to astrophysics, and **bioinformatics** has `portia-spider`, hence the id `zebra-jumping-spider`.

## Next steps, in order

1. Make the missing source records, first for the papers that a concept really needs.
2. Check each summary against its source while you turn the drafts into `curriculum/astrophysics/map.yaml` and one file for each unit. `parse.py` already reads them, so a short script can write the files. Its `checkpoint` ids are `<unit>-checkpoint`.
3. Run `uv run nemwer check astrophysics` and `python3 sources/build.py check`, and repair.
4. Give the map to independent readers, as the [subject guide](../docs/subject-guide.md#independent-readers) says. A filled sheet may cover only some units, so several readers can share the map.
5. Open the map as a pull request of its own, and delete this folder's drafts once it is merged.
6. Write the lessons unit by unit, beginning with `turning-sky`.

## Worth knowing

- The current OpenStax *Astronomy 2e* must not be used while its permission is open. The older text and `creighton-survey-astronomy` (the same text, adapted) have unclear terms for AI use: fine as a pointer in the map, a last resort in lessons.
- `quarles-cosmology` has only headings for most of its last chapters. Use `knox-cosmology-workbook` and the reviews for cosmology.
- Several publishers' sites refuse automated reading. PubMed, arXiv, Springer, PLOS and Crossref worked. If a site refuses, take another source.
