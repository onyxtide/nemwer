# Handoff: space science

State on 29 December 2026. The complete curriculum map (`curriculum/space-science/map.yaml` and 56 unit files) is built and passes `nemwer check` (0 errors) and `sources/build.py check` (exit 0). No independent map review has been recorded yet, and no lessons exist yet. The rules are in [CONTRIBUTING.md](../CONTRIBUTING.md) and [the guide for a subject](../docs/subject-guide.md), and they win over this page.

## What is done

- **Complete map in `curriculum/space-science/`** (`complete: true`):
  - **56 units**, **306 concepts** (`foundations`: 66, `core`: 97, `advanced`: 105, `expert`: 38), **257 lessons**, and 56 checkpoints.
  - All 56 unit animals are unique and disjoint from all 787 merged animals across 19 subjects on `main` and all 29 planned `marine-biology` animals in `handoff/animals.md`.
  - All **24 incoming `space-science/*` IDs** referenced on `main` and all **30 announced IDs** are preserved (`keplers-third-law` is `core`, matching `astrophysics/masses-from-orbits`).
  - Dropped **`plate-tectonics`** and **`isostasy`** (moved to `earth-science` per `handoff/who-teaches-what.md`); linked to `earth-science/plate-tectonics` and `earth-science/isostasy` instead.
  - Renamed unit 47's comparative `snowball-earth` concept to **`planetary-snowball-states`** (`related: [earth-science/snowball-earth]`) to avoid `map/taught-twice` against `earth-science/snowball-earth`.
  - Updated `biology/carbon-cycle` to `ecology/carbon-cycle` per `handoff/who-teaches-what.md`.
  - Preserved cross-subject links to `astrophysics/` (`star-colours`, `fusion-in-the-sun`, `stellar-temperature`, `hydrostatic-equilibrium`, `proton-proton-chain`, `cno-cycle`, `planet-migration`, `cosmic-ray-acceleration`, `protoplanetary-discs`, `dust-growth`, `streaming-instability`, `core-accretion`), `physics/`, `earth-science/`, `biology/`, `ecology/`, `genetics/`, `chemistry/`, `mathematics/`, `quantum-mechanics/`, `robotics/`, unmerged `engineering/` (9 warnings until merged), and `marine-biology/chemosynthesis` (1 warning until PR #21 merges).
- **Source record cleanup (`sources/records/`)** — `sources/papers/outside.json` untouched:
  - Deleted **59 outside-list paper/review/preprint records** flagged by `sources/build.py check` (30 animal sources + 29 topic papers/reviews).
  - Deleted **47 branch-added Springer Nature journal review records with no PMC copy** (0/47 found in `sources/papers/*.csv` or Europe PMC) to avoid dead Springer Nature URLs during the outage through Jan 3, 2027.
  - Kept **82 Dec-23 records**: 33 branch Springer-with-PMC reviews (all updated to HTTP-200 `https://pmc.ncbi.nlm.nih.gov/articles/<pmc>/` URLs), 20 non-Springer listed papers, and 29 non-paper records.
  - Updated **7 `main` Springer records** cited by this map (`guimond-water-versus-land-temperate`, `hathaway-solar-cycle`, `hein-satellite-navigation`, `juhl-microgravity-musculoskeletal`, `patel-red-risks-mars`, `sitnov-magnetotail-activity`, `verscharen-solar-wind`) to their live HTTP-200 PMC mirror URLs (40 Springer records pointed to PMC total).
  - Added **59 new live-verified Dec-29 non-journal open-page records**: 30 animal story replacements (Wikipedia `CC-BY-SA-4.0`, NASA, university/museum/news pages opened live and verified verbatim) and 29 topic pages (NASA, NOAA, ESA, Wikipedia). Net new records vs `origin/main`: **141**.
  - Zero `ask-first` (OpenStax *Astronomy 2e*, Laczniak) or `forbidden` (CK-12) records cited. Zero CC BY-SA + NC mixing in any concept.
- **Review sheet generated** at `build/sheets/space-science/map.md` (gitignored, ready for independent readers).

## What is unfinished or unchecked

- **Independent map review is still pending** (`review/map` todo). Because 56 units is long, split `build/sheets/space-science/map.md` across fresh independent readers and record results with `nemwer record space-science <form.yaml> --by ai`.
- **No lessons exist yet.**
- Concept summaries in the map have not yet been checked line-by-line against every full-text paper before lesson authoring; open each source and verify `where` and `says` before writing lessons.
- `cudl-rosa-ursina-title-page` (`CC-BY-NC-4.0`, `use: adapt-nc`) is used solely as a citation on unit 9's `animal.source` (never mixed into any concept or CC BY-SA lesson).
- `koskinen-physics-earths-radiation-belts` is a Springer Nature open-access **monograph/book** (no PMC copy); kept for plasma and radiation-belt concepts pending Springer recovery after Jan 3, 2027.
- Annual Reviews papers (`10.1146/annurev-*`) remain listed in Crossref/CSV, though automated HTTP reads are refused by the publisher; read them in a browser or pair with open sources when writing lessons.
- Four kept Dec-23 non-paper animal pages (`cdfw-grunion`, `cnsa-yutu-2`, `rogan-golden-record`, `subaru-ammonite`) were verified verbatim via browse on 29 Dec 2026, though bare Python `urllib` timed out or reset from this VM. `bas-arctic-tern-migration` returned HTTP 202 to HEAD and verified verbatim via browse.
- `bas-arctic-tern-migration`, `ucsd-comparative-placentation-armadillo`, `smithsonianmag-white-bellbird-2019`, `ibe-csic-painted-lady-2024`, `guardian-eclipse-animal-behavior-2024`, `spaceflightnow-esa-cluster-dawn-chorus-2001`, `eurekalert-oxford-harris-hawk-2019`, `improbable-bion-m1-geckos-2016`, `mcgill-hyperbook-starlings-math-2024`, `ucr-news-great-gray-owls-2022`, `uiuc-news-click-beetles-2021`, `solarstorms-1859`, `massgov-sooty-shearwater`, `emory-news-flamingos-2017`, `bristol-news-spider-ballooning-2018`, `berkeley-news-agama-lizards-2012`, `esa-bepicolombo` are `cite-only` (all rights reserved or none shown) and may only be cited, never adapted.
- **Titan ocean update:** Petricca et al. (*Nature*, Dec 2025, `10.1038/s41586-025-09818-x`) challenged a global subsurface ocean on Titan; unit 29 (`titan`) hedges this honestly and cites `wikipedia-titan-moon` (which covers the debate).
- **Swift observatory:** re-entered Earth's atmosphere on 4 November 2026; unit 38's animal story cites the updated 4 Nov 2026 NASA blog post (`fisher-swift-reentry`).
- **Factual corrections applied on 29 Dec 2026 from live animal pages:** Pompeii worm vents capped at 50 °C (not outdated 80 °C); flamingo stance is hammock/sling-like (not locking bones); Bion-M1 geckos: four of five played with the collar; lorikeets chirped and swooped en masse (omitting unverified nest-boxes detail); bar-headed geese: 95% of time below 5,784 m (max 7,290 m); sooty shearwater: non-breeding 64,000 km (omitting "on average").
- **Meteorite dichotomy:** Wikipedia meteorite pages checked do not cover the NC-CC dichotomy explicitly; `meteorite-dichotomy` cites `lee-aqueous-alteration-chondrites` (PMC11794400) as a starting point and needs dedicated review once Springer recovers or a listed non-Springer review is added.
- **Human body in space:** units 12, 48 and 56 explain physiology and research only — no medical advice, doses or limits.
- **NASA material:** may say "uses NASA material", never "according to NASA"; no NASA logos.
- **OpenStax Astronomy:** only `openstax-astronomy-older` (LibreTexts CC BY 4.0 copy) is used; current *Astronomy 2e* (`ask-first`) is not used.

## Next steps

1. Hand `build/sheets/space-science/map.md` to independent map readers (split into manageable chunks) and record reviews with `nemwer record space-science <form.yaml> --by ai`.
2. Fix any findings from the independent review, regenerate a targeted sheet for changed units, and re-review.
3. Merge PR #20 once map review passes, then rebuild `sources/` catalogue pages after merging.
4. Author lessons unit by unit starting with `our-place-in-space`, reading each source's licence page again before adapting text.
