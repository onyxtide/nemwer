# Handoff: mathematics

State on 29 December 2026. The curriculum map has been cleaned against `origin/main` and audited paper lists, aligned with `handoff/who-teaches-what.md` (`what-can-be-computed` moved to `computer-science`, `machines-that-learn` moved to `ai-and-machine-learning`), and reviewed across 7 rounds. No lesson exists yet. How maps and lessons are made is in [docs/subject-guide.md](../docs/subject-guide.md), and nothing here replaces it.

## In short

- The **map is written**: **63 units**, **448 concepts**, **281 lessons** and **63 checkpoints**, from counting to graduate topics.
- **412/448 concepts (92.0%) have verified open sources** (0 `ask-first`, 0 `cite-only`, 0 outside-list papers); **36 concepts are left empty** (`sources: []`) because no verified open textbook or listed Tier 1 paper in `sources/papers/mathematics.csv` genuinely teaches them yet.
- **All 63 animals** are unique vs merged maps and `handoff/animals.md`.
- `what-can-be-computed` (8 concepts, `hare` freed) and `machines-that-learn` (7 concepts, `tench` freed) were removed from `mathematics` because `computer-science` and `ai-and-machine-learning` now teach those concepts with `aliases: [mathematics/<id>]`.
- All 63 remaining units passed independent review in earlier rounds; after moving the two units out, **5 parts** await re-review in `build/sheets/mathematics/map-r8.md` (`order-and-chaos`, `best-choice`, `what-is-information`, `logic-and-infinity`, `map`).
- **No lesson exists yet.**

## What changed on 29 December 2026

- Merged `origin/main` (including PR #68 source-integrity hardening and PR #13 `chemistry`) and resolved all 3 record clashes:
  - Kept `origin/main`'s `bradlyn-berry-phases-topology.yaml` (added `"mathematics"` to `subjects`).
  - Kept `origin/main`'s `zhang-dive-into-deep-learning.yaml` (`subjects: ["mathematics", "ai-and-machine-learning"]`).
  - Kept `origin/main`'s `lohmann-magnetic-maps.yaml` (added `"mathematics"` to `subjects`), removed `lohmann-magnetic-maps-animal-navigation.yaml`, and pointed `fields-and-flows.yaml` to PMC link `https://pmc.ncbi.nlm.nih.gov/articles/PMC8918461/`.
- Cleaned **all 71 outside-list paper records** and **2 deleted records** (`bailleul-regularity-structures`, `bartlett-deep-learning-statistical-viewpoint`):
  - Replaced `bailleul-regularity-structures` (`random-paths/singular-stochastic-equations`) with listed Tier 1 arXiv paper `berglund-introduction-singular-stochastic-pdes` (`10.48550/arxiv.1901.07420`, CC BY 4.0; `audit: not peer reviewed`).
  - Replaced outside-list concept sources with verified open textbooks/lecture notes: `cline-variational-principles-classical-mechanics`, `zhang-dive-into-deep-learning`, `sayama-complex-systems` (Ch 11.1–11.2, 13.6, 14.4, 16.2, 16.3), `morris-combinatorics` (Ch 16.1–16.2), `herman-introduction-pdes` (Ch 5.2), `owens-knots-and-4-manifolds` (arXiv:2112.10706 lecture notes, CC BY 4.0), and `wilde-quantum-shannon-theory` (Ch 2.2, 14.10). Left 13 affected concepts empty (`[]`).
  - Replaced all outside-list animal-story paper records with opened, verified non-paper sources or existing `siegrist-random`. Reclassified `petersen-immigration-young-plaice`, `moler-gpu-obsession-fractals`, and `wertheim-crocheting-hyperbolic-plane` (now pointing to the live reprint `https://theiff.org/publications/cab16-crochet.html`) to `kind: "reference"` without `journal:`.
  - Replaced `curved-spaces`'s blocked Feynman link (and avoided `physics`'s `blind-beetle`) with `plus-catching-waves-kip-thorne` (`blind-ant` / `Blind ant`), and renamed `swings-and-cycles`'s `spiny-dogfish` to `shark` / `Shark` to match Harvard `sharks.pdf`.
- Removed `what-can-be-computed` and `machines-that-learn` (per `handoff/who-teaches-what.md`), deleted their now-unused records (`wikipedia-cycle-detection.yaml`, `brendel-bagnet-classify-images-2019.yaml`), and qualified the 5 internal links to `computer-science/{algorithms,dynamic-programming,halting-problem,turing-machines}`.
- Completed 7 rounds of independent map review (`curriculum/mathematics/review.yaml`, never edited by hand), including accurate Dec 2026 updates for `riemann-hypothesis`, `navier-stokes-problem`, `kakeya-problem`, and `four-manifolds`.
- Removed scratch folder `handoff/mathematics/`. Zero `10.4404/hystrix-28.1-11504` references remain in `curriculum/mathematics/` or `sources/records/`.

## Notes for readers and lesson writers

- **Empty `sources: []` (36 concepts):** `counting-further/graceful-labelling`, `counting-holes/{persistent-homology,morse-theory}`, `curved-spaces/{tangent-spaces,tensors,curvature-tensor,ricci-flow}`, `curved-surfaces/minimal-surfaces`, `directions-that-stay/perron-frobenius-theorem`, `equations-of-nature/method-of-characteristics`, `games/combinatorial-games`, `hearing-shapes/spherical-harmonics`, `is-it-chance/meta-analysis`, `logic-and-infinity/proof-assistants`, `music-of-the-primes/{primes-in-progressions,riemann-hypothesis,prime-gaps}`, `numbers-in-a-machine/condition-number`, `order-and-chaos/{logistic-map,solitons}`, `other-geometries/erlangen-programme`, `packing-and-tiling/{isoperimetric-inequality,sphere-packing}`, `patterns-of-symmetry/wallpaper-groups`, `rubber-shapes/hairy-ball-theorem`, `shapes-from-equations/{projective-varieties,singularities,schemes}`, `stretching-space/tensor-product`, `sums-of-waves/time-frequency-uncertainty`, `symmetries-that-flow/{harmonic-analysis-on-groups,roots-and-weights}`, `what-is-information/kolmogorov-complexity`, `whole-number-solutions/{pells-equation,algebraic-integers,fermats-last-theorem}`.
- **Springer Nature outage (until 3 January 2027):** No Springer journal papers without PMC are used. Six previously catalogued open-access Springer books remain in concept `sources:` (`panaretos-invitation-statistics-wasserstein-space`, `kurasov-spectral-geometry-graphs`, `langtangen-finite-difference-computing-pdes`, `langtangen-solving-pdes-python`, `seifert-evolutionary-equations`, `breiding-metric-algebraic-geometry`).
- **NC vs CC BY-SA:** Never mix `adapt-nc` sources (`sayama-complex-systems`, `morris-combinatorics`, `herman-introduction-pdes`, `cline-variational-principles-classical-mechanics`, `wilde-quantum-shannon-theory`, `axler-measure-integration-real-analysis`) with CC BY-SA sources in the same lesson.
- **Note on `nielsen-neural-networks-deep-learning`:** Taken offline by its author in November 2026; do not use it.
- **Design note on `bull` (`whole-number-solutions`):** Per `handoff/design.md`, Nemwer's brand stone bull cannot be reused for Archimedes' cattle unit. When 3D figures are made, `whole-number-solutions` needs its own distinct bull figure.
- **Cross-branch housekeeping on `handoff/animals.md`:** `mathematics` now has 63 animals: remove `beaver` (`hare` is also freed now that `what-can-be-computed` moved to `computer-science`) and `tench` (freed with `machines-that-learn`), replace `snowshoe-hare` with `great-snipe`, replace `spiny-dogfish` with `shark`, and replace `ladybird` with `blind-ant`.
- **Check-again items before writing lessons:** `counting-further` (Bermond's lobster conjecture status), late-2026 claims (`riemann-hypothesis`, `navier-stokes-problem`, `kakeya-problem`, `four-manifolds`, `prime-gaps`), and `lippman-precalculus-investigation-functions` Ch. 9 (check for OpenStax remix attribution before adapting).

## Next steps

1. Re-read the 5 parts listed in `build/sheets/mathematics/map-r8.md` and record with `nemwer record mathematics <form> --by ai`. Never edit `review.yaml` by hand.
2. Rebuild generated source pages (`python3 sources/build.py`) after merging into `main`.
3. Write lessons unit by unit starting with `first-numbers`, opening every source before writing a claim, and giving each lesson its three independent readers.
