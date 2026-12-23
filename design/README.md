# Design

The look of Nemwer: the logo, the app for Android, and the website.

<img src="screens/app/today.webp" alt="Today: a blue stone bull with the sun rising between its horns" width="200"> <img src="screens/app/map.webp" alt="The map of a subject: every idea is a sun" width="200"> <img src="screens/app/lesson.webp" alt="A lesson: the cat in its box" width="200"> <img src="screens/app/profile.webp" alt="The profile: every known idea in one sky, above the animals" width="200">

| Page | What it explains |
| --- | --- |
| [The look](look.md) | Colours, type, suns, signs, icons, movement and words |
| [The screens](screens.md) | Every screen of the app and the website, and the rules behind it |
| [The figures](figures.md) | The stone animals that come alive, and the story of each one |
| [Donations](donations.md) | Ko-fi and PayPal, and what Google Play allows |

| Folder | What is in it |
| --- | --- |
| [`tokens/`](tokens/) | The colours, type and shapes: `nemwer.css` for the website, `nemwer.json` for the app, and a check for both |
| [`signs/`](signs/) | A sign for every subject, and the script that draws them |
| [`icons/`](icons/) | The icons for buttons, the menu and the six states of a sun |
| [`figures/`](figures/) | Pictures of the 3D figures |
| [`3d/`](3d/) | The recipe for the 3D figures: scripts that build them, take their pictures and write light files for phones |
| [`screens/`](screens/) | Pictures of all screens |
| [`screens/pages/`](screens/pages/) | The screens themselves, as pages that work in any browser. Download the repository and open `index.html` there |
| [`source/`](source/) | The scripts that write these pages, an unfinished change of the lesson screens, and older work on the figures |
| [`logo/`](logo/) | The logo and the app icons |

## Logo

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="logo/nemwer-logo-dark.svg">
  <img src="logo/nemwer-logo.svg" alt="The Nemwer logo: a bull seen from the front with the sun between its horns, next to the name" width="360">
</picture>

A bull seen from the front, in as few shapes as possible, with the sun between its horns. [The name](../README.md#the-name) explains why. The drawing and the letters were made for Nemwer, so no font is needed.

| File in [`logo/`](logo/) | Use it for |
| --- | --- |
| [`nemwer-logo.svg`](logo/nemwer-logo.svg) | The bull with the name, on a light background |
| [`nemwer-logo-dark.svg`](logo/nemwer-logo-dark.svg) | The bull with the name, on a dark background |
| [`nemwer-mark.svg`](logo/nemwer-mark.svg) | The bull alone, on a light background |
| [`nemwer-mark-dark.svg`](logo/nemwer-mark-dark.svg) | The bull alone, on a dark background |
| [`nemwer-mark-one-colour.svg`](logo/nemwer-mark-one-colour.svg) | Printing in one colour. Placed inline in a web page, it takes the colour of the text around it |
| [`app-icon/app-icon.svg`](logo/app-icon/app-icon.svg) | The original of the app icon. The background, the bull and the sun are separate, so each can become a layer of [Android's adaptive icon](https://developer.android.com/develop/ui/views/launch/icon_design_adaptive) |
| [`app-icon/app-icon-1024.png`](logo/app-icon/app-icon-1024.png) | Wherever a bigger picture of the app icon is needed |
| [`app-icon/app-icon-512.png`](logo/app-icon/app-icon-512.png) | Google Play and the website's app manifest |
| [`app-icon/app-icon-192.png`](logo/app-icon/app-icon-192.png) | The website's app manifest |
| [`app-icon/app-icon-maskable-512.png`](logo/app-icon/app-icon-maskable-512.png) | The website's app manifest, as the `maskable` icon that Android crops to its own shape |
| [`app-icon/apple-touch-icon.png`](logo/app-icon/apple-touch-icon.png) | The website when somebody puts it on the home screen of a phone or tablet. Browsers look for it under this name |
| [`favicon/favicon.svg`](logo/favicon/favicon.svg) and [`favicon/favicon.ico`](logo/favicon/favicon.ico) | Browser tabs |

| Colour | Hex | Where it goes |
| --- | --- | --- |
| Blue | `#2F7FD6` | The bull |
| Gold | `#E9B44C` | The sun on a dark background |
| Dark gold | `#E0A02C` | The sun on a light background |
| Navy | `#0B1730` | The app icon background, and the name on a light background |
| Ivory | `#F3EBDD` | The name on a dark background |

- On a page, leave empty space around the logo, at least as wide as the sun.
- Keep the app icon files square. Google Play and Android round the corners themselves.
- Resize the logo as a whole. Do not stretch it, recolour it or redraw its parts.

## What belongs in this folder

Only original artwork. Reference images stay out, as do files with an unknown licence, and fonts are taken from their own packages.

Signs, icons, figures and pictures of screens can be reused under [CC BY-SA 4.0](../LICENSE-CONTENT), and the scripts, `nemwer.css` and `nemwer.json` under the [Apache License 2.0](../LICENSE). Neither covers what makes Nemwer recognisable: its name, its logo, and the figure of its bull (`3d/figures/bull.py`, `bull-front.webp`, `bull-side.webp` and `sun.webp` in `figures/`, `source/figures/finished/bull/`, `source/figures/first-version/bull.py`, and `bull*.webp` and `stone-bull.webp` in `screens/pages/img/`).

`screens/pages/support.js` contains [Preact](https://preactjs.com), which is under the MIT licence. Its text stands at the top of that file.
