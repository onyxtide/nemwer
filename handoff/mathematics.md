# Handoff: mathematics

State on 29 December 2026. The curriculum map is written, cleaned against `origin/main` and the audited paper lists, and ready for fresh independent readers. No lesson exists yet. How maps and lessons are made is in [docs/subject-guide.md](../docs/subject-guide.md), and nothing here replaces it.

## In short

- The **map is written**: 65 units, 463 concepts, 292 lessons and 65 checkpoints, from counting to graduate topics.
- **427/463 concepts (92.2%) have verified open sources** (0 `ask-first`, 0 `cite-only`, 0 outside-list papers); **36 concepts are left empty** (`sources: []`) because no verified open textbook or listed Tier 1 paper in `sources/papers/mathematics.csv` genuinely teaches them yet.
- **All 65 animals** have unique names and verified openable non-paper or listed-paper sources (`hare` replaced `beaver` in `what-can-be-computed` because `computer-science` uses `beaver` on `main`; `great-snipe` replaced the planned `snowshoe-hare` in `best-choice`; `duck` is completed in `numbers-in-a-machine`). Zero clashes with merged maps or `handoff/animals.md`.
- **No independent reader has read the map.** All 66 parts (65 units + `map`) await fresh independent readers.
- **No lesson exists yet.**

## What changed on 29 December 2026

- Merged `origin/main` cleanly and resolved all 3 record clashes:
  - Kept `origin/main`'s `bradlyn-berry-phases-topology.yaml` and added `"mathematics"` to `subjects`.
  - Kept `origin/main`'s `zhang-dive-into-deep-learning.yaml` (`subjects: ["mathematics", "ai-and-machine-learning"]`).
  - Kept `origin/main`'s `lohmann-magnetic-maps.yaml` (added `"mathematics"` to `subjects`), removed `lohmann-magnetic-maps-animal-navigation.yaml`, and pointed `fields-and-flows.yaml` to `lohmann-magnetic-maps` with PMC link `https://pmc.ncbi.nlm.nih.gov/articles/PMC8918461/`.
- Cleaned **all 71 outside-list paper records** and **2 deleted records** (`bailleul-regularity-structures`, `bartlett-deep-learning-statistical-viewpoint`):
  - Replaced `bailleul-regularity-structures` (`random-paths/singular-stochastic-equations`) with listed Tier 1 arXiv paper `berglund-introduction-singular-stochastic-pdes` (`10.48550/arxiv.1901.07420`, CC BY 4.0; `audit: not peer reviewed`).
  - Replaced `bartlett-deep-learning-statistical-viewpoint` (`machines-that-learn/neural-networks`, `generalisation-puzzle`) with `zhang-dive-into-deep-learning` (Ch 4.5).
  - Replaced outside-list concept sources with verified open textbooks/lecture notes: `cline-variational-principles-classical-mechanics`, `zhang-dive-into-deep-learning` (Ch 4.1.3.1, 4.5, 14.6, 25.1, 25.6), `sayama-complex-systems` (Ch 11.1–11.2 incl. `order-and-chaos/cellular-automata`, 13.6, 14.4, 16.2, 16.3), `morris-combinatorics` (Ch 16.1–16.2), `herman-introduction-pdes` (Ch 5.2), `owens-knots-and-4-manifolds` (arXiv:2112.10706 lecture notes, CC BY 4.0), and `wilde-quantum-shannon-theory` (Ch 2.2, 14.10). Left 13 concepts empty (`[]`) rather than adding weak fits.
  - Replaced all 47 remaining outside-list animal-story paper records with opened, verified non-paper sources (textbooks, PhD thesis, university/museum/government pages, MacTutor, SEP, MathWorld, nLab, Wikipedia, historical reports) or existing `siegrist-random`. Reclassified `petersen-immigration-young-plaice` (1896 Danish government report), `moler-gpu-obsession-fractals` (MathWorks technical article), and `wertheim-crocheting-hyperbolic-plane` (*Cabinet* magazine interview) to `kind: "reference"` without `journal:`.
  - Replaced `beaver` (`bbchallenge-fifth-busy-beaver`) in `what-can-be-computed` with free animal `hare` (Floyd's tortoise and hare cycle-finding algorithm, `wikipedia-cycle-detection`, CC BY-SA 4.0).
- Confirmed no `10.4404/hystrix-28.1-11504` reference remains in `curriculum/mathematics/` or `sources/records/`.
- Removed scratch folder `handoff/mathematics/`.

## Notes for readers and lesson writers

- **Empty `sources: []` (36 concepts):** `counting-further/graceful-labelling`, `counting-holes/{persistent-homology,morse-theory}`, `curved-spaces/{tangent-spaces,tensors,curvature-tensor,ricci-flow}`, `curved-surfaces/minimal-surfaces`, `directions-that-stay/perron-frobenius-theorem`, `equations-of-nature/method-of-characteristics`, `games/combinatorial-games`, `hearing-shapes/spherical-harmonics`, `is-it-chance/meta-analysis`, `logic-and-infinity/proof-assistants`, `music-of-the-primes/{primes-in-progressions,riemann-hypothesis,prime-gaps}`, `numbers-in-a-machine/condition-number`, `order-and-chaos/{logistic-map,solitons}`, `other-geometries/erlangen-programme`, `packing-and-tiling/{isoperimetric-inequality,sphere-packing}`, `patterns-of-symmetry/wallpaper-groups`, `rubber-shapes/hairy-ball-theorem`, `shapes-from-equations/{projective-varieties,singularities,schemes}`, `stretching-space/tensor-product`, `sums-of-waves/time-frequency-uncertainty`, `symmetries-that-flow/{harmonic-analysis-on-groups,roots-and-weights}`, `what-is-information/kolmogorov-complexity`, `whole-number-solutions/{pells-equation,algebraic-integers,fermats-last-theorem}`.
- **Springer Nature outage (until 3 January 2027):** No Springer journal papers without PMC are used. Six previously catalogued open-access Springer books remain in concept `sources:` (`panaretos-invitation-statistics-wasserstein-space`, `kurasov-spectral-geometry-graphs`, `langtangen-finite-difference-computing-pdes`, `langtangen-solving-pdes-python`, `seifert-evolutionary-equations`, `breiding-metric-algebraic-geometry`).
- **NC vs CC BY-SA:** Never mix `adapt-nc` sources (`sayama-complex-systems`, `morris-combinatorics`, `herman-introduction-pdes`, `cline-variational-principles-classical-mechanics`, `wilde-quantum-shannon-theory`, `axler-measure-integration-real-analysis`) with CC BY-SA sources in the same lesson.
- **Note on `nielsen-neural-networks-deep-learning`:** Taken offline by its author in November 2026; do not use it.
- **Design note on `bull` (`whole-number-solutions`):** Per `handoff/design.md`, Nemwer's brand stone bull cannot be reused for Archimedes' cattle unit. When 3D figures are made, `whole-number-solutions` needs its own distinct bull figure.
- **Cross-branch housekeeping on `handoff/animals.md`:** Replace `beaver` with `hare` (removing `hare` from the free list), replace planned `snowshoe-hare` with `great-snipe`, and remove the "stories are still missing" note for `duck` and `great-snipe`.
- **Concept IDs are final.** Six concepts trigger `map/taught-twice` warnings against `computer-science` and `ai-and-machine-learning` (`algorithms`, `turing-machines`, `halting-problem`, `p-versus-np`, `randomised-algorithms`, `neural-networks`); keep their IDs intact (other maps may depend on them) and settle cross-links during reader review / unit authoring.
- **Less certain / check-again items before writing lessons:** `counting-further` (Bermond's lobster conjecture status), open questions (`kakeya-problem`, `prime-gaps`, `riemann-hypothesis`, `navier-stokes-problem`, `four-manifolds`), and `lippman-precalculus-investigation-functions` Ch. 9 (check for OpenStax remix attribution before adapting).

## Next steps

1. Run fresh independent readers on the 66 parts (`nemwer sheet mathematics map`), repair any findings, and record with `nemwer record mathematics <form> --by ai`. Never edit `review.yaml` by hand.
2. Rebuild generated source pages (`python3 sources/build.py`) after merging into `main`.
3. Write lessons unit by unit starting with `first-numbers`, opening every source before writing a claim, and giving each lesson its three independent readers.
