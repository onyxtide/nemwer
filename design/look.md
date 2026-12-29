# The look

<img src="screens/boards/look.webp" alt="The colours and the type of Nemwer, dark on the left and light on the right" width="800">

## One idea: the horizon

Every idea that somebody learns is a small sun. It rises when they learn it, sinks slowly as they forget it, and one short review lifts it again. The rest of the design follows from that.

- **Sky and ground.** The upper part of a screen is sky, the lower part is ground, and a slightly curved line between them is the horizon. What the learner knows stands in the sky. What lies ahead waits on the ground.
- **Gold means something.** It is kept for what somebody knows, for a right answer, and for the one thing that a step is about. It is never decoration.
- **The sun of the day.** The daily goal is a sun that rises between the horns of the Nemwer bull. This is a figure in the app. [The logo](README.md#logo) itself never moves or changes.
- **Nothing is taken away.** There are no lives, no leagues, no lost streaks and no adverts. A wrong answer costs nothing, and neither does a day off. An idea that waits too long only sinks a little more.

## Dark and light

Nemwer opens dark for everybody. Light is one tap away, and so is "Like my phone", which follows the setting of the device.

[`tokens/nemwer.css`](tokens/nemwer.css) holds everything on this page as CSS variables, and [`tokens/nemwer.json`](tokens/nemwer.json) holds the colours for the app.

```html
<html>                      <!-- dark -->
<html data-look="light">    <!-- light -->
<html data-look="device">   <!-- whatever the device is set to -->
```

## Colours

| Variable | Dark | Light | What it is for |
| --- | --- | --- | --- |
| `--nw-sky` | `#14264A` | `#E3EEFA` | The upper part of a screen, cards on the ground, quiet buttons |
| `--nw-sky-high` | `#1C3260` | `#D3E3F5` | One step above the sky, for a card on the sky, an open row or the open entry of the menu |
| `--nw-ground` | `#0B1730` | `#FFFFFF` | The page |
| `--nw-ink` | `#F3EBDD` | `#0B1730` | Words, and the line of the horizon |
| `--nw-ink-soft` | `#A9B6CC` | `#4A5872` | Second lines, captions, labels |
| `--nw-line` | `#2F4470` | `#C3D0E0` | Thin lines between things. Too pale to carry meaning |
| `--nw-edge` | `#7F93B5` | `#6B7F9C` | The edge of a field, of an answer to choose, and of a sun that isn't learned yet |
| `--nw-action` | `#7DB4F0` | `#1D5FB0` | Everything that can be tapped |
| `--nw-on-action` | `#0B1730` | `#FFFFFF` | Words on a button |
| `--nw-gold` | `#E9B44C` | `#E0A02C` | What somebody knows, and a right answer |
| `--nw-gold-line` | none | `#A8741A` | The thin edge of a sun. On white, gold alone is too pale for some eyes |
| `--nw-on-gold` | `#0B1730` | `#0B1730` | Words on gold, and text and lines on white in pictures |
| `--nw-ember-text` | `#F08A6C` | `#B5402A` | "Not quite" |

Pictures and models have colours of their own: `--nw-blue` is the main one and also the colour of the signs, `--nw-ember` is its opposite, and `--nw-leaf` and `--nw-violet` are for a third and a fourth thing. `--nw-white` (`#F7F3EA` dark, `#FFFFFF` light) is only for things that are really white, such as snow or bone, with lines in `--nw-on-gold`. Don't use these for words or buttons.

The remaining variables are for a wash behind a right or a wrong answer, the open entry of the menu, the floating menu and the shade behind a sheet. [`nemwer.json`](tokens/nemwer.json) explains each one.

To change a colour, change it in `nemwer.json` and run `python3 design/tokens/check.py --write`. It copies the colours into the CSS and checks that everything can still be told apart.

## Type

| | Font | Setting |
| --- | --- | --- |
| Titles of pages and big sections | Commissioner | weight 680, with its flared cut (`"FLAR" 100`), which echoes the strokes of the logo |
| Headings of groups and cards | Commissioner | weight 650 |
| Text and buttons | Commissioner | 17 pixels on a phone, line height 1.5. Weight 400, and 650 for buttons |
| Formulas | STIX Two Text | 1.15 times the size of the text around them |

Commissioner has Latin, Greek and Cyrillic letters, so lessons can be translated later. Both fonts are free under the SIL Open Font License. Take them from the packages `@fontsource-variable/commissioner` (its file `flar.css` has the flared cut) and `@fontsource-variable/stix-two-text`, and serve them from the website itself. Then no visitor's address goes to another company.

## Suns

<img src="screens/boards/suns.webp" alt="The six states of a sun, and a curve that shows how each review keeps an idea in the sky for longer" width="800">

| State | File in [`icons/suns/`](icons/suns/) | What it means |
| --- | --- | --- |
| New | `new.svg` | Not started. It waits below the horizon |
| Ready | `ready.svg` | They know what it builds on, so they can start |
| Half way | `half-way.svg` | They are in the middle of the lesson |
| Learned | `learned.svg` | It stands in their sky |
| Mastered | `mastered.svg` | They remembered it for months, or passed its challenge |
| Sinking | `sinking.svg` | It is time to review it |

The states differ in shape and not only in colour. Next to a sun, or in its label for a screen reader, there are always words that say the same.

## Signs

<img src="screens/boards/signs.webp" alt="The signs of the first 21 subjects, before and after somebody has started" width="800">

Every subject has a sign cut from the shapes of the logo: strokes that get thinner, leaves, and exactly one disc. The disc is hollow before somebody starts the subject and gold afterwards.

- [`signs/<subject>.svg`](signs/) is the sign in use, and [`signs/new/<subject>.svg`](signs/new/) the one with the hollow disc. The names are the ids of the subjects.
- They stay clear down to 24 pixels. On the screens they are 34 to 50 pixels wide.
- For a new subject, add a sign to [`signs/draw.py`](signs/draw.py) and run it. It writes all files again.

## Icons

[`icons/`](icons/) holds the icons for buttons, drawn with lines of 2.2 on a grid of 24, and [`icons/menu/`](icons/menu/) the four entries of the menu, each closed and open. All of them take the colour of the text around them.

Place an SVG in the page itself rather than in an `<img>`. Then signs, suns and icons change with the look.

## Shapes and movement

- Surfaces are flat. Only the [figures](figures.md) have volume, so they stand out. A sheet and the floating menu have a soft shadow, because they lie above the page.
- Lines around things are kept for fields and for answers to choose. Everything else is separated by space and by the change from sky to ground.
- Corners are round: 22 pixels on cards, 20 on fields and answers, 16 on small tiles, 26 on sheets, and buttons are fully round.
- Things move when something happened: a sun rises, an answer comes up from below. Nothing moves on its own, and movement takes at most a second and a half.
- With "Less movement", in the app or on the device, suns and animals keep still.

## Words

- Short sentences and everyday words, as if a friend explained it. New terms can be tapped to see what they mean.
- "Not quite" instead of "Wrong", followed by what went wrong and what to try.
- Say how things are and leave the choice to the learner. "That is enough for today" stands right below "Next", and Nemwer never sends a reminder that nobody asked for.
- One thing keeps one name everywhere: subject, chapter, idea, lesson, review, hint, saved, animal.

## For everybody

- Words have a contrast of at least 4.5 to 1, and edges, suns and shapes in pictures at least 3 to 1, in both looks. `tokens/check.py` measures it.
- Every button is at least 48 pixels high and 48 wide, in the app and on the website, as [Google asks for Android](https://support.google.com/accessibility/android/answer/7101858).
- Everything works with a keyboard and a screen reader, and shows where the focus is. Whatever can be dragged can also be tapped or typed.
- Every picture, graph and figure has a description in words.
- Text grows with the size that is set on the device, and there is a slider for the text of lessons.
- Nobody needs an account.
