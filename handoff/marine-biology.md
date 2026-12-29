# Handoff: marine biology

Updated 2026-12-29 after completing the full 29-unit curriculum map and cleaning all Dec-23 source records for PR #21.

## Done

- **Full curriculum map (`complete: true`)**: [curriculum/marine-biology/map.yaml](../curriculum/marine-biology/map.yaml) and 29 unit files covering all four levels:
  - 29 units, 160 concepts (`foundations`: 30, `core`: 74, `advanced`: 42, `expert`: 14), 112 lessons, and 29 checkpoints.
  - Every concept is taught by exactly one lesson, all dependencies respect level and lesson order, zero cycles, zero title clashes (`map/taught-twice`), zero `map/waiting` links.
- **Ownership rules (`handoff/who-teaches-what.md`, 24/26 Dec 2026)**:
  - `ecology` owns `keystone-species` and `trophic-cascade`. Neither is taught as a primary concept in `marine-biology`; marine examples link to `ecology/keystone-species` and `ecology/trophic-cascade`.
  - All 9 incoming `marine-biology/*` IDs referenced on `main` are preserved: `chemosynthesis`, `coral-partners`, `environmental-dna`, `marine-heatwaves`, `ocean-migrations`, `ocean-acidification`, `marshes-and-mangroves`, `biological-pump`, `sustainable-yield`.
  - All cross-subject links updated from legacy `biology/*` IDs to canonical `ecology/*` and `microbiology-and-immunology/*` addresses, and `biophysics/reynolds-number` updated to `physics/reynolds-number`.
- **Source record cleanup**:
  - Deleted all 80 outside-list paper/review records (leaving `sources/papers/outside.json` untouched).
  - Deleted all 6 DOI-duplicate files and cited `main`'s existing IDs instead (`ballentine-life-sand-grains`, `lorenzo-modes-mechanisms-pacific-decadal`, `goulet-clownfish-anemones`, `pruss-life-edge-cambrian-marine`, `dorbcastel-fish-algae-oysters-winning`, `hespen-nature-against-sea-level-rise`).
  - Updated `lohmann-magnetic-maps` `link:` to its live PMC mirror (`https://pmc.ncbi.nlm.nih.gov/articles/PMC8918461/`).
  - Added 29 live-verified (HTTP 200, full page opened) non-journal open web source records for the 29 unit animals (Wikipedia `CC-BY-SA-4.0`, NOAA/USGS public domain, GOV.UK OGL v3.0, and Australian Antarctic Division `cite-only`).
  - Added 20 listed tier-1 paper/review records from `sources/papers/marine-biology.csv` and `ecology.csv` (including `macreadie-future-blue-carbon-science` via PMC6728345, noting its published correction) to back key concepts.
  - Zero `adapt-nc` sources cited in the map, zero OpenStax `ask-first`, zero CK-12, zero watchlisted journals, zero CC BY-SA + NC mixing.
- **Open points and contested claims resolved**:
  - Trimmed all over-length summaries (<= 25 words), animal stories (<= 40 words), titles (<= 60 chars), and lesson `short` labels (<= 28 chars).
  - Dropped unsourced claims (`blue-carbon` climate-ineffectiveness claim, coral "fingernail"/"seen from space", "a-million-in-a-drop" renamed to `microbes-in-a-drop`, seaweeds surface uptake, unsourced myoglobin claim).
  - Verified animal facts against live opened sources: hammerhead turns credit unusual vertebrae (not "on the spot"); Weddell seal story uses `wikipedia-weddell-seal` (600 m, up to an hour, deeper/longer in daylight; drops unverified "1960s" wording); killer whale story reflects the 2024 two-species proposal and June 2025 committee outcome designating two subspecies; sardine sediment count updated to "at least eight" per NOAA; Atlantic cod reflects 1992 moratorium, >35,000 workers, and 2024 reopening; fiddler crab, parrotfish, Cuvier's beaked whale (2,992 m in 2014; 222-minute dive in 2020), and Antarctic toothfish match their live opened pages.
  - Explicitly hedged contested topics: intermediate disturbance and diversity (`disturbance-and-diversity`), fish olfaction/behaviour in acidified water (`ocean-acidification`), 2025 sea star wasting cause (`finding-the-culprit`), killer whale species proposal (`ecotypes` + Unit 26 story), and warm-bodied fish swimming faster (`warm-bodied-fish`).
- **Animals**: All 29 animals remain disjoint from `main` (787 merged animals) and `space-science` (56 planned animals). `handoff/animals.md` was not edited.
- **Checks**:
  - `sources/build.py check`: exit 0 (`All good: 2660 records, 27 subjects`).
  - Full-repo `nemwer check`: exit 0, zero errors on `marine-biology` (only `map/no-source` on 18 honestly unsourced concepts and `todo review/map`).
  - Generated `build/sheets/marine-biology/map.md` (gitignored) ready for independent readers.

## Remaining before writing lessons

- **Independent map review**: Hand `build/sheets/marine-biology/map.md` to independent readers who have not seen this work, address findings, and record with `nemwer record`.
- **18 concepts honestly carry `sources: []`** pending suitable listed/open sources in the catalogue:
  - `life-under-pressure`, `bodies-in-the-cold`, `warm-bodied-fish`, `cost-of-swimming`, `sinking-cells`, `feeding-by-diffusion`, `chance-encounters`, `redfield-ratio`, `whale-pump`, `return-of-the-whales`, `how-a-body-plan-changes`, `new-species-in-an-open-sea`, `hotspots-of-sea-life`, `cryptic-species`, `cause-or-coincidence`, `models-that-disagree`, `bloom-triggers`, `size-spectrum`.
- **Correction notices**: `macreadie-future-blue-carbon-science` and `goldbogen-whales-dive-feast-fast` (already on `main`, if cited) have published corrections — read them together with the paper before writing lesson text.
- **Attribution notes**: `usgs-estes-sea-otters` requests `"Credit: U.S. Geological Survey"`; `govuk-european-eel-sargasso` is under OGL v3.0; `aad-elephant-seal-bottom-water` is `cite-only`.
- **Cross-subject note**: Older Dec-23 draft files remain under `handoff/marine-biology/` as historical notes; `curriculum/marine-biology/` is the authoritative map.
