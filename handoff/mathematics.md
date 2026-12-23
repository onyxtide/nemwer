# Handoff: mathematics

State on 23 December 2026. The work stopped in the middle of the curriculum map, before the first lesson. This page says what is there, what is missing or unchecked, what was agreed with other subjects, and what to do next. How maps and lessons are made is in [docs/subject-guide.md](../docs/subject-guide.md), and nothing here replaces it.

## In short

- The **map is written**: 65 units, 463 concepts, 292 lessons and 65 checkpoints, from counting to graduate topics.
- **63 of 65 animals** have a story with an opened source. `numbers-in-a-machine` and `best-choice` have none yet, so `nemwer check` fails.
- **No independent reader has read the map.** It is a draft until that has happened.
- The field `sources` of the concepts is empty everywhere.
- **No lesson exists yet.**

## What is where

| Place | What it is |
| --- | --- |
| `curriculum/mathematics/` | the map: `map.yaml` and one file per unit. Built by the script below |
| `sources/records/` | 62 new source records, all for the animal stories |
| `handoff/mathematics/skeleton.txt` | units in path order, and for each concept `id \| level \| aliases \| needs` |
| `handoff/mathematics/text-1.txt` to `text-4.txt` | the words of the map: titles, summaries, lessons, goals. The format is one line per item, see any unit |
| `handoff/mathematics/animals/batch-a.yaml` to `batch-h.yaml` | the stories, with what the source says (`says`), how sure it is, and a `note` with cautions and ideas for lessons |
| `handoff/mathematics/build_map.py` | joins all of this: `uv run python handoff/mathematics/build_map.py --write`. It also drops needs that other needs already imply |
| `handoff/mathematics/check_skeleton.py` | looks for circles, wrong order and wrong levels. Run it inside its folder |
| `handoff/mathematics/table_of_contents.py` | pulls the contents out of downloaded books, for the field `sources` |

Change either the texts and run the script again, or drop the script and edit the unit files by hand. Don't do both, because the script overwrites the unit files. The folder `handoff/mathematics/` isn't part of the product and can go once the map is merged.

## What the checks say

`uv run nemwer check mathematics`: 12 to fix, 3 to think about, 1 review to do.

- 2 errors: the animals of `numbers-in-a-machine` and `best-choice` are missing.
- 10 errors, "has no concept": they only follow from those two, because a unit without an animal isn't read. They should go away with the animals.
- 3 warnings: one summary has 26 words instead of 25, and the `where` of two stories is a long sentence.
- The review: nobody has read the map.

`python3 sources/build.py check` finds nothing wrong. It says that some generated pages are older than the data, which is normal in a pull request: they are rebuilt after merging. The checks on GitHub will be red for the reasons above. The tests of the tools weren't run, because nothing in `tools/` was changed.

## Not finished or not checked

1. **Two animals are missing.**
   - `numbers-in-a-machine`, planned `duck`: before computers, draughtsmen bent a thin strip, the spline, along points and held it with lead weights called ducks. Raph Levien's thesis (<https://levien.com/phd/thesis.pdf>, pages 19 and 59 of the PDF) names the ducks, and the start of its chapter 3 says what a spline first was. No story and no record are written.
   - `best-choice`, planned `snowshoe-hare`: Gary Belovsky compared what hares eat with an optimum from linear programming (*Theoretical Population Biology* 25, 1984). This is from memory and nothing was opened. Another animal is fine if its source is easier to open.
2. **The map hasn't been reviewed.** I wrote the summaries from general knowledge and thought them through for truth, but didn't compare them with a source one by one. About 210 of them were shortened at the end to fit 25 words, so a reader should look closely at those, above all in the advanced units.
3. **The stories were checked by the agents that wrote them**, not by an independent reader. The two checkers of batches E and G were cut off by a usage limit. What they had saved is complete and reads well, but they never gave a final report.
4. **Less certain stories:** `housefly` (an anecdote, told as one) and `swallowtail` (only one source says who suggested the name).
5. **A choice to make:** the camel story in `parts-of-a-whole` names Imam Ali, as its source does. I would write "a judge" instead, so that a riddle doesn't name a religious figure.
6. **Look again before writing the unit:** `counting-further` (the lobster conjecture was open in November 2026, but some preprints claim a proof), and the summaries of open questions (`kakeya-problem`, `prime-gaps`, `riemann-hypothesis`, `navier-stokes-problem`, `four-manifolds`).
7. **The field `sources` is empty.** The plan was to name a book for a concept only after seeing the topic in its table of contents.
8. **Links to other subjects** (`related`) are left out until those maps are merged. No 3D model of these animals exists yet.

## Books that open

These could be opened directly on 23 December 2026, some as whole books and some as web pages: Hefferon's three books (under `https://jheffero.w3.uvm.edu/`, for example `linearalgebra/book.pdf`; the PDF addresses tried on hefferon.net didn't work), Lebl's four books on jirka.org, Petrunin and Grinberg on arXiv, Axler's *Measure, Integration & Real Analysis* (NonCommercial), the Open Logic Text, the HoTT book, Poritz, *Online Statistics Education* as a PDF, Active Calculus, *Understanding Linear Algebra*, Levin, Keller and Trotter, ORCCA, Siegrist's *Random*, Hitchman, and the LibreTexts books.

Not reached: OpenIntro refused the program, Lippman's PDF reset the connection, and no PDF address of *Infinite Descent* was found. The contents of Brin's *Tea Time Numerical Analysis* couldn't be extracted. The approved sources with their cautions are in [sources/subjects/mathematics.md](../sources/subjects/mathematics.md).

Two gaps matter for the lessons: there is no openly licensed introduction to **topology**, and the one full open text on **measure theory** is NonCommercial. Never mix a CC BY-SA source with a NonCommercial one in a lesson.

## Agreed with other subjects

- **The concept ids are final.** They were announced to all subjects on 23 December, so other maps may already use them in `needs`, for example as `mathematics/logarithms`. An id that has to change must stay in `aliases`. The ids and aliases are in `skeleton.txt`.
- **Mathematics teaches** statistics (tests, regression, the design of studies in outline), computing in theory, machine learning, chaos in simple equations, game theory, classical error-correcting codes, Shannon entropy, P versus NP, and the number theory behind RSA.
- **Others teach:** quantum mechanics has `commutator`; biology has carrying capacity, predator and prey cycles, and evolutionary games as biology; physics has the physics of oscillations, waves, chaos and curved spacetime. Physics also has concepts called `scaling-laws`, `wave-equation` and `laplace-equation`, with titles of their own, which build on ours.
- **Animals:** no two units of any subject may share one. White stork and polar bear came from physics, kangaroo from biochemistry, beaver from biology. Biochemistry had given mule deer and spiny dogfish back, and we use both. During the check, basilisk lizard replaced the great-tailed grackle, orthoceras the sunfish, mule deer the springbok, and spiny dogfish the smooth-hound. The four that were replaced are free again, and so is the Adélie penguin.

## Next steps, in order

1. Find the two missing animals, write their stories and source records, add them to `animals/`, and build the map again.
2. Decide about the camel story, and shorten the one long summary and the two long `where` texts.
3. Run `uv run nemwer check mathematics` until only the review is left.
4. Fill `sources` for the concepts, at least for the first units. This can also wait until the lessons.
5. Have the map read: `uv run nemwer sheet mathematics map`. The sheet can be split among several fresh readers who never saw the map, each with some units, and one of them compares the whole list with the contents of two standard textbooks. Repair, then record the forms with `uv run nemwer record`. Never edit `review.yaml` by hand.
6. Merge the map with its source records, without the folder `handoff/`.
7. Write the lessons unit by unit, one pull request per unit, starting with `first-numbers`. Read [docs/format.md](../docs/format.md) and [docs/exercises.md](../docs/exercises.md) first, open the source before writing a claim, and give each lesson its three independent readers.

## Good to know

- A story or a summary is judged by the page that its link opens. Several journals and PubMed Central refuse programs; the `note` of a story then names another address with the same text.
- Downloaded books and papers aren't in the repository. Most sources of the animal stories may only be cited, so check `use` in the record before adapting anything.
- Keep hedges such as "usually", "about" and "seems" in the summaries and stories. Most of them are there because the plain statement would be false.
