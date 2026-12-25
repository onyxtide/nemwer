# How the screens and pictures were made

To build the app or the website you don't need this folder. Take the [colours](../tokens/), the [pages](../screens/pages/), the [icons](../icons/) and the [figures](../figures/). You need it when a screen has to change.

| Folder | What is in it |
| --- | --- |
| [`screens/`](screens/) | The scripts that write every page in [`design/screens/pages/`](../screens/pages/) |
| [`figures/finished/`](figures/finished/) | The rabbit and the bull, made with [the recipe](../3d/README.md): the 3D files and their pictures. They aren't in `assets/models/` yet |
| [`figures/first-version/`](figures/first-version/) | The first scripts for the figures, and studies of other styles: fur, glass, gems, lanterns, statues. The recipe has replaced them. Most pictures on the screens were still made with these |
| [`figures/three-styles-shown.webp`](figures/three-styles-shown.webp) | The comparison from which the owner chose the style on 23 December 2026. Since 25 December the animal stays a figurine at the end |
| [`figures/checks/`](figures/checks/) | Three small tools that look at a 3D file. The first line of each says how to call it |

## Look at the screens

Download the repository and open `design/screens/pages/index.html` in a browser. It lists all 84 pages: 45 screens, 33 of them in the light look too, and 6 boards that explain the look. The buttons, exercises and links work. No server is needed.

- Phone screens are 390 × 844 pixels. Pages of the website start at 1280 pixels and fit any width.
- A name that ends in `Day` is the light look, so `LessonDay` is the light version of `Lesson`.
- The two fonts come from Google Fonts. Without the network the pages use a font of the computer.
- Ten pages write messages about `{{ … }}` to the console of the browser while they load, because it reads the drawings before their numbers are filled in. They do no harm.

## How a page is built

A page is one HTML file with its styles written on each element, so colours, sizes and distances can be read straight from it.

| In the file | What it does |
| --- | --- |
| `<x-dc>` | Holds everything that is shown |
| `{{ name }}` | Is filled with what `renderVals()` returns under this name |
| `<sc-if value="{{ … }}">` | Shows its content or leaves it out |
| `<sc-for list="{{ … }}" as="o">` | Repeats its content, once for each entry of a list |
| `class Component` at the end | The state of the page and what happens after a tap |
| [`support.js`](../screens/pages/support.js) | Makes all this work in any browser. It is only for these pages. The app and the website draw the same screens with their own tools |

## Change a screen

```sh
uv run nemwer build --drafts --out build/app   # from the root of the repository, for lesson_data.py
cd design/source/screens
pip install numpy pillow
python make.py              # writes all pages again, in about 20 seconds
```

| Script | What it writes |
| --- | --- |
| `p_app.py` | Today (`Main`), `Subjects`, `Search`, `Map`, `MapIdea` |
| `p_lesson.py` | `Lesson` with all its steps, and single moments of it: `LessonCoin`, `LessonGraph`, `LessonRight`, `LessonWrong`, `LessonDone` |
| `p_more.py` | `Review`, `ReviewCard`, `ReviewAnswer`, `Sources`, all animals (`Collection`), one animal (`Figure`) |
| `p_profile.py` | `Profile`, `Progress`, `Hints`, `Saved`, `Settings` |
| `progress_patch.py` | `Progress` in the dark look, from the owner's own version of it in `edited/Progress.html`. Keep it |
| `p_ex.py` | The twelve exercises, `Ex…` |
| `p_web.py`, with `p_support.py` | The website, `Web…` |
| `p_blocks.py` | The boards that explain the look, `Block…` |

`kit.py` holds the pieces that all of them share: colours, buttons, suns, icons and menus. A screen is written once with names of colours, and `kit.py` makes the dark and the light page from it. `lesson_data.py` reads the example lesson from `build/app`, `scene.py` draws the turning and animated box, `exkit.py` is the markup of the exercises and `engine.js` their logic. `signs.py` draws the signs of the subjects, and `build.py` holds the order and the names for the list.

After a change, look at the pages in both looks, then run the checks. They need Node and [Playwright](https://playwright.dev) with Chromium.

```sh
node audit.js Main Lesson WebHome     # contrast of every text, sizes of everything to tap, names for screen readers
node texts.js Lesson                  # all words of a page, to read them in one go
python same_signs.py                  # are the signs and icons in the repository those on the screens?
python repo_shots.py                  # takes a picture of every screen
python repo_export.py                 # and puts them into design/screens and design/figures
```

`audit.js` prints nothing about a page without a finding. "In text" behind a small target means a word or number inside a sentence.
