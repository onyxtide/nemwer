# Handoff: bioinformatics

Updated on 2026-12-29 after turning the plain-text plan into `curriculum/bioinformatics/` and cleaning up `sources/records/`.

| | State |
|---|---|
| Source records | 65 new records vs `main` (27 kept listed reviews + `pfungst-clever-hans`, 6 newly added listed paper records, 31 verified live non-journal animal records). All 90 outside-list paper/review records were deleted. `sources/build.py check` exits 0. |
| Curriculum map | `curriculum/bioinformatics/map.yaml` (`complete: true`) and all 32 unit YAML files: 221 concepts (190 sourced, 31 honestly `sources: []`), 147 lessons, 32 checkpoints. |
| Review sheet | Generated at `build/sheets/bioinformatics/map.md` (gitignored); awaiting an independent map reader. |
| Lessons | None started. |

## What was updated on 2026-12-29

- **Removed 90 outside-list paper/review records** flagged by `sources/build.py check` (did not touch `sources/papers/outside.json`).
- **Updated Springer Nature links to live PMC mirrors** (`alser-technology-dictates-algorithms-recent` -> `PMC8390189`, `garg-computational-methods-chromosome-scale` -> `PMC8040228`, `mar-rise-distributions-why-non` -> `PMC6381358`, plus new `skinner-resurgence-magnetic-resonance-techniques` -> `PMC12686250`).
- **Added 6 listed CSV paper records** to cover key concepts after removing outside-list papers: `skinner-resurgence-magnetic-resonance-techniques`, `abeln-introduction-protein-structure-prediction` (preprint/book chapter from 2017, pre-AlphaFold2), `sultana-chromatin-insulators-gene-regulation`, `lu-meta-analysis-federated-learning`, `wieland-structural-practical-identifiability`, and `denecker-fair-bioinfo-turnkey-training`.
- **Replaced 31 outside-list animal sources** with live-opened, non-journal open pages (Wikipedia, university/museum/gov press releases, `palmerpenguins` CC0 dataset, NASA Spinoff, and HAL book chapter `zou-zhang-2020-sequence-convergence`). Kept `pfungst-clever-hans` for Clever Hans (`horse`), verified verbatim against Project Gutenberg (`pg33936.txt`).
  - **Poodle genome count resolved:** `jcvi-boxer-poodle-genomes` does not report 1.5x coverage or a piece count, so Shadow's story now reports only the verified JCVI claim (10,562 SINE location differences between Shadow and Tasha).
  - **Other story corrections to match live non-journal sources:** quagga, portia spider, yeti bears (9 samples: 1 dog, 6 Tibetan brown bears, 2 other Asian bears), swamp sparrow (`songs` / `song types`, >98%, 500+ years), king cobra, woolly monkey, pufferfish, aardvark (Afrotheria, 1998), antarctic krill (48 billion bases, 70% to >92% repeats), aurochs, moustached bat (echolocating bats vs dolphins), gentoo penguin (344 penguins / 342 measured), migratory locust, rock hyrax (>100 mammal species), termite, whale shark, gigantopithecus, roundworm (762 non-reproductive larval cells, tens of thousands profiled), labrador (105 sampled per UCSD Today), sharpshooter, hoatzin, mediterranean mussel (~15,000 dispensable genes per IIM-CSIC), planarian (37 cell types), japanese great tit, tuatara (Ngātiwai Trust Board co-authorship and kaitiakitanga).
- **Resolved all 19 `?` concept sources** against live-checked open books, tutorials, or Europe PMC full text (`hamming-distance`, `binary-search`, `recursion`, `dot-plot`, `affine-gap-penalty`, `search-sensitivity`, `rooting-a-tree`, `mapping-quality`, `variant-effect-prediction`, `structure-comparison`, `homology-modelling`, `rarefaction`, `runs-of-homozygosity`, `whole-genome-alignment`, `zero-shot-variant-scoring`; honestly `sources: []` for `genome-coordinates`, `coverage-gaps`, `genotype-likelihood`, `gene-essentiality`).
- **Upgraded `shortcut-learning` and `fair-data` / `software-environment` / `code-testing` / `computational-notebook`** using existing open records on `main` (`pathak-clever-hans-shortcut-learning`, `turing-way`, `irving-research-software-engineering-python`, `bible-open-guide-data-structures-algorithms`, `harmon-phylogenetic-comparative-methods`, `mccoy-implications-alphafold-2-crystallographic`).
- **Cross-subject links & promised IDs verified against `main`:**
  - Updated 11 aliased links to their canonical addresses (`microbiology-and-immunology/bacterium`, `growth-by-doubling`, `virus-emergence`; `ecology/species-diversity`; `computer-science/algorithms`, `computational-complexity`, `dynamic-programming`, `randomised-algorithms`; `ai-and-machine-learning/attention-mechanism`, `classification`, `neural-networks`).
  - Updated `biophysics/diffraction-limit` to `physics/resolution-limit` (plus `biophysics/super-resolution` in `related`).
  - Kept all promised IDs for `biophysics` (`structure-prediction`, `coevolving-positions`, `prediction-confidence`, `alternative-conformations`) and added alias `protein-structure-prediction` to `structure-prediction` so `ai-and-machine-learning/causes-and-discoveries.yaml` resolves.
- **Wrote full-sentence summary for `letters-into-bits`**, trimmed 3 summaries to <= 25 words, and verified `structure-file` (>200,000 entries; RCSB PDB returned 265,176 on 2026-12-29), `tree-search` (`15!! = 2,027,025`), and `data-diversity`.

## Known traps, scope boundaries & licence notes

- **Round 1 map review fixes (2026-12-29):** 17/33 passed r1 (`review.yaml` recorded). Round 2 fixes updated 5 pre-existing Springer Nature records (`amarasinghe`, `koboldt`, `mahmoud`, `hasin`, `sapoval`) to live PMC mirrors, added `year: 2026` to `wikipedia-aurochs`, added a note on `mcgill-hyperbook-locusts-2024`, refined qualifiers/wording across the 15 flagged units, pointed `shapes-in-big-tables` animal link to `palmerpenguins/articles/examples.html`, and added `ai-and-machine-learning/` and `biochemistry/` cross-links (plus `genetics/noncoding-rna`).
- **Scope boundaries with neighbours:**
  - Computational RNA secondary structure prediction is bridged via `related:` links to `biochemistry/rna-folding` and `genetics/noncoding-rna` (not given a separate bioinformatics unit yet).
  - Structure-based drug discovery and molecular docking belong to **pharmacology** / **biophysics** / **chemistry** rather than this map (ChEMBL stays in the source catalogue for future links).
  - Machine learning fundamentals (`data-leakage`, `shortcut-learning`, `precision-and-recall`, `random-forest`, `convolutional-network`, `cross-validation`, `regularisation`, `word-embeddings`, `transformer`, `large-language-model`, `neighbour-embeddings`) are linked via `related:` to **ai-and-machine-learning**; this map narrows them to bioinformatics-specific angles (homology-aware splits, `p >> n` genomics, DNA motif filters).
- `mehta-introduction-bioinformatics` has mistakes, so don't copy these points: it says that a positive log-odds score means "by chance" (it is the other way round), and that N50 and L50 should both be large. Its k-mer lists don't agree with each other. It gives log2(0.02/1.1) as −41 (it is about −5.8) and calls a change from 2 to 10 a two-fold one of 1. Its Benjamini–Hochberg table doesn't fit its p-values, and it lets transcription start at the start codon, where it means translation.
- `hendrix-applied-bioinformatics` answers scripts with HTTP 403; read through a browser or search service.
- `mcgill-hyperbook-locusts-2024` is a student essay with minor internal wording inconsistencies elsewhere on the page; verify any claim beyond the 532-gene citation (Guo et al. 2011) before lesson writing.
- The single-cell book (`amezquita-…`) moved to `https://bioconductor.org/books/release/scrapbook/`.
- `sauter-…`, `seshasayee-…`, and `oneil-…` are non-commercial. Never mix them with a CC BY-SA source (`openintro-statistics`, `chembl`, `chang-dartbrains`, Wikipedia) in one lesson. Zero clashes exist on the current map.
- `abeln-introduction-protein-structure-prediction` is tagged `kind: "preprint"` (arXiv 2017 chapter, pre-AlphaFold2); cite it only in `unsettled: true` steps unless replaced with a peer-reviewed source during lesson writing.
- 31 concepts honestly have `sources: []` because no listed CSV paper or verified open textbook currently covers them; add listed sources before writing those lessons:
  `a-cell-in-the-computer/gene-essentiality`, `a-cell-in-the-computer/whole-cell-model`, `cells-in-time-and-place/rna-velocity`, `families-of-sequences/profile-hmm`, `families-of-sequences/dn-ds`, `finding-genes/hidden-markov-model`, `finding-genes/viterbi-algorithm`, `from-letters-to-shapes/surface-charge`, `language-of-proteins/model-benchmarking`, `learning-from-examples/data-leakage`, `learning-from-examples/precision-and-recall`, `libraries-of-life/genome-coordinates`, `life-as-text/letters-into-bits`, `measuring-pictures/photo-identification`, `putting-a-genome-together/complete-genome`, `reading-in-scraps/coverage-gaps`, `real-differences/genotype-likelihood`, `thousands-of-questions/p-value-histogram`, `thousands-of-questions/kinds-of-replicates`, `thousands-of-questions/balanced-batches`, `trees-from-sequences/tree-search`, `trees-from-sequences/tree-support`, `trees-with-dates/genomic-epidemiology`, `trees-with-dates/lineage-names`, `trees-with-dates/uneven-sampling`, `weighing-proteins/protein-inference`, `weighing-proteins/protein-quantification`, `who-lives-here/compositional-data`, `who-lives-here/contamination-controls`, `whose-data/genomic-privacy`, `whose-data/overoptimistic-results`.
- All 32 animals are disjoint from `main` (17 merged subjects) and from `astrophysics` (`handoff/animals.md`). Update `handoff/animals.md` separately after merge if needed (not edited in this PR).

## Next steps, in order

1. Hand `build/sheets/bioinformatics/map.md` to an independent reader who hasn't seen the map, record the answers with `nemwer record`, and repair what they find.
2. Add verified listed sources for the 31 `sources: []` concepts before writing their lessons, and check `ai_terms` on `not-checked` records.
3. Rebuild generated `sources/subjects/*.md` pages with `python3 sources/build.py` after merging.
4. Write the lessons unit by unit, starting with `life-as-text`.
5. Remove the two handoff files when the map is merged.
