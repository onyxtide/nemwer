# Design of the app and the website

State on 23 December 2026. This page is about the look, the screens, the 3D figures and the page for donations. All of it is on branch `claude/project-thread-getadj`, [pull request 5](https://github.com/onyxtide/nemwer/pull/5), a draft that hasn't been merged. It is up to date with `main`, and its checks are green.

The start page of the whole handoff is `HANDOFF.md` ([pull request 24](https://github.com/onyxtide/nemwer/pull/24)).

## Where to start

1. Get the branch and open `design/screens/pages/index.html` in a browser. It lists every screen of the app and the website, and all of them can be tried out. No server and no account is needed. They are complete: nothing of the design exists only somewhere else.
2. Read [design/README.md](../design/README.md) and the four short pages that it links to: the look, the screens, the figures, donations.
3. Read [design/source/README.md](../design/source/README.md) before you change a screen, and [design/3d/README.md](../design/3d/README.md) before you make a figure.

| Where | What |
| --- | --- |
| `design/tokens/` | Colours, type and shapes for the website (`nemwer.css`) and the app (`nemwer.json`), with a check |
| `design/signs/`, `design/icons/` | Signs of the 21 subjects, icons for buttons and the menu, the six states of a sun |
| `design/screens/pages/` | All 84 pages: 45 screens, 33 of them in the light look too, and 6 boards |
| `design/screens/` | The same as pictures, for a quick look and for the guides |
| `design/source/screens/` | The scripts that write these pages |
| `design/source/lesson-update/` | An unfinished change of the lesson screens, with its plan |
| `design/3d/` | The recipe for the 3D figures |
| `design/source/figures/` | Finished 3D files that aren't in the library yet, and the older scripts |
| `assets/models/` | The library: `cat`, `schrodinger-cat`, `animal-cell` |

## What is decided

By the owner:

- Blue and gold. The dark look for everybody at the first visit, light one tap away.
- The figures are **stone that comes alive**. Smooth, balloon-like 3D models were turned down as not engaging enough. Figures made by ourselves or with a generator such as Meshy are both fine. So far all are made by our own scripts.
- A profile with progress, hints and saved things. The small quizzes and the way sources are shown stay as they are.
- The logo is the bull with the sun, and stays minimal.
- Android and the website. iOS is postponed, and nothing may mention it.
- No adverts. Donations only through Ko-fi and PayPal.
- Game-like without losing quality, for everybody, from the first basics to highly advanced, with comparisons from everyday life.

By us, and seen by the owner, who can still change it:

- **The horizon.** Every idea learned is a small sun that rises, sinks and is lifted again by a review. Gold only for what somebody knows, for a right answer and for the one thing of a step. Blue for everything to tap. Ember for "Not quite".
- No lives, no leagues, no lost streaks, no reminder that nobody asked for. Everything works without an account.
- Stone is polished in lessons and raw or half polished to show progress. The living animal is only the reward for a whole chapter.
- The Nemwer bull always stays stone. We assumed that its figure, like the name and the logo, is not under an open licence, and the owner can still decide that. Other signs, figures and pictures are CC BY-SA 4.0, and the scripts Apache 2.0.
- The app has no donation button and no link to one, because of the rules of Google Play. A donation unlocks nothing.
- The numbers behind all this (sizes, corners, type, contrast) are in [look.md](../design/look.md).

## What is unfinished

| What | Where it stands |
| --- | --- |
| **The lesson screens show an older wording** of The cat in the box, and an older box | The final wording is in [pull request 6](https://github.com/onyxtide/nemwer/pull/6). The change is half done in [design/source/lesson-update](../design/source/lesson-update/README.md), with a list of what is missing. Until then the lesson in the repository is right, and the screens are right about everything but its words |
| **The colour `white` for drawings** | Lessons may soon use it for things that are really white, such as a polar bear. `--nw-white` is missing in `design/tokens`: `#FFFFFF` in the light look, `#F7F3EA` in the dark one, with lines on it in `on-gold`. The rule for it comes with [pull request 27](https://github.com/onyxtide/nemwer/pull/27) |
| **Newer pictures of the figures** | The screens and `design/figures/` show the first version of the figures. The newer ones look almost the same, so this can wait |
| **The rabbit isn't alive yet** | Its stone version is finished, in `design/source/figures/finished/rabbit/`. It needs `figures/rabbit_alive.py`, like `cat_alive.py`. Then it can go into the library for the chapter about Fibonacci in mathematics |
| **All other animals** | The maps have chosen 729 of them, listed in `handoff/animals.md` ([pull request 24](https://github.com/onyxtide/nemwer/pull/24)). Only the cat is complete. Feathers, scales, shells and wet skin still need a module each, like `nemwer3d/fur.py` for fur. **Lessons don't have to wait for them:** the format allows a chapter without its figure, and the app then shows the name and the story alone |
| **Two bulls** | Mathematics has chosen a `bull` (Archimedes) and astrophysics the bull of the sun god. Our figure can't be used for either, because it is part of the brand. Each needs a figure of its own that looks different, or another animal |
| **The animals named in `design/figures.md`** | Chosen before the maps were written. Several have moved to another chapter or subject. The maps win |
| **The page "Support Nemwer"** | The two addresses of Ko-fi and PayPal are missing, in `p_web.py`. The owner has to confirm two drafts: the lines about where the money goes, and that Nemwer is not a registered charity. [donations.md](../design/donations.md) has the list |
| **The website** | Another part of the project builds it, on branch `claude/project-thread-jj3uow`. That branch holds an earlier state of this design. Merge this one into it again |
| **The Android app** | Not started. The plan is to wrap the code of the website, see `handoff/website.md` on its branch. What differs from the website is in [screens.md](../design/screens.md#on-android) |

## Rebuild the screens

You need Python 3 with `numpy` and `pillow`. The checks also need Node and Playwright with Chromium.

```sh
cd design/source/screens
pip install numpy pillow
python make.py                         # writes all 84 pages, in about 20 seconds
node audit.js Main Lesson WebHome      # contrast, sizes to tap, names for screen readers
python repo_shots.py && python repo_export.py    # new pictures for design/screens and design/figures
```

Tried on 23 December: `make.py` writes exactly the pages that are in the repository, and none of the 84 is empty or misses a picture. [design/source/README.md](../design/source/README.md) says which script writes which screen.

Colours are changed in one place, `design/tokens/nemwer.json`, followed by `python3 design/tokens/check.py --write`. `kit.py` has a copy of the colours for the pages. Change it as well.

## Rebuild the 3D figures

You need Python 3.13. Blender comes as a Python package, and no graphics card is needed.

```sh
cd design/3d
python3.13 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python make.py cat poster --quick      # a first small picture
python make.py cat all                 # everything a figure has
```

The figures are `cat`, `rabbit`, `cat_in_box`, `cell` and `bull`. On four cores a 3D file takes seconds, a picture of stone a minute, a living animal 8 minutes and its 24 sides 25 minutes. The same input gives the same file. [design/3d/README.md](../design/3d/README.md) explains step by step how to add an animal.

Whoever makes figures or screens has to **look at the pictures**. The checks find a file that is too big or a missing part, but not an animal that looks like another one, or sad, or cut off.

## Next steps, in order

1. Merge pull request 6, later 27, and this one when the owner has looked at it. `HANDOFF.md` has the order for everything. The owner merges.
2. Add `--nw-white` to `design/tokens`.
3. Finish `design/source/lesson-update`, following its page, and write pages and pictures again.
4. Bring the living rabbit, and put the rabbit into the library.
5. Make the animals of the first chapters that get lessons, a few at a time. Show the owner the first ones of each kind of skin, before making many.
6. Put the addresses into the support page when the owner has them.
7. The Android app, after the website.

## Agreements with other parts

- **Lesson format.** `docs/` and `tools/` belong to it. An animal in the library needs `model.glb`, `poster.webp`, `alive.webp` and at least 9 parts to polish. `stages.webp` is optional and comes with pull request 27.
- **Subjects** choose their animals and find the sources of the stories. They don't make figures.
- **Website.** Its code takes `design/tokens/nemwer.css`, the logo, the signs, the icons and several pictures of `design/figures/` straight from these folders. Don't rename or move them.
- **Logo.** Its files are final. How they were drawn is in `design/logo/source` in pull request 24.
