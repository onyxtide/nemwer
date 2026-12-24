# Handoff: the website

The state is that of 24 December 2026. All code is in [`web/`](../web/) on `main`, merged with [pull request 29](https://github.com/onyxtide/nemwer/pull/29), [pull request 32](https://github.com/onyxtide/nemwer/pull/32) (first complete version), and [pull request 34](https://github.com/onyxtide/nemwer/pull/34) (privacy email and donation links). It takes its colours, signs and pictures from [`design/`](../design/).

- [In short](#in-short)
- [Run, test and build it](#run-test-and-build-it)
- [What works and what is missing](#what-works-and-what-is-missing)
- [Where things are](#where-things-are)
- [Decisions to keep](#decisions-to-keep)
- [Known faults, and what nobody has checked](#known-faults-and-what-nobody-has-checked)
- [Hosting, publishing and the domain](#hosting-publishing-and-the-domain)
- [What waits for Mario](#what-waits-for-mario)
- [Next steps, in order](#next-steps-in-order)
- [For the other parts of the project](#for-the-other-parts-of-the-project)

## In short

Started on your own computer, the whole first version of the website works: home page, subjects with search, map, lesson player with sources, reviews, profile with progress/hints/saved items/animals, settings, sources, licences, privacy, support and the 404 page. It fits phones and computers, and progress stays in the browser.

**The full website is not published yet.** `nemwer.com` is connected and shows the small being-built page (`website/being-built/`), hidden from search engines. Support page wording and donation links were confirmed on 24 December 2026. Do not publish the site until the homepage hero stacking fix is merged.

## Run, test and build it

You need [uv](https://docs.astral.sh/uv/) and Node 22.18 or newer. These steps were tried in a fresh copy from GitHub on 23 December.

```sh
uv sync
npm ci --prefix tools/runtime
npm ci --prefix web
uv run nemwer build          # writes the finished lessons as data into build/app

cd web
npm run dev                  # to work on it: http://localhost:5173
npm run build                # the finished site, in web/dist
node scripts/serve.mjs       # shows web/dist on http://localhost:4173, with the same addresses as Firebase
```

Run `uv run nemwer build` again after a lesson, a map or a 3D model has changed. With `--drafts` it also takes lessons that still wait for a review.

| Check | Command, in `web/` | Result on 24 December |
| --- | --- | --- |
| Types | `npm run check` | clean |
| Logic | `npm test` | 358 tests passed, in one second |
| Build | `npm run build` | 39 prerendered pages |
| Browser and accessibility | `npm run e2e -- --trace off`, after a build | Playwright + `axe-core` WCAG 2.1 AA checks across home and all pages, both looks, phone and desktop (plus hero layering and screenshot check) |
| Lessons and tools, from the main folder | `uv run nemwer check`, `uv run pytest` | passed |

The browser tests cover the home page (including hero layering and mobile sun placement), lesson player, reviews, profile, settings, small pages, Support links, narrow 760px header wrap, 3D `model-viewer` CSP loading, and `axe-core` WCAG 2.1 AA checks in both looks. Each test also fails when a page reports an error or is wider than its window.

I also tried it with the branches of all subjects joined by [join-branches.sh](join-branches.sh). The website then has 359 pages and builds in two seconds, and the maps of mathematics, chemistry and biology look right. The tests of the website pass there too.

## What works and what is missing

| Address | What is there | State |
| --- | --- | --- |
| `/today` | The sun of the day between the horns, the next lesson, and how many ideas are sinking | Works |
| `/subjects` | All 21 subjects by area, and a search through subjects, chapters, lessons and ideas | Works |
| `/subjects/<subject>`, `/subjects/<subject>/<chapter>` | The map: suns above the horizon are known, blue circles can be started | Works |
| `/learn/<subject>/<lesson>` | The lesson: all ten kinds of exercise, hints, sources, terms, bookmarks, reading aloud, the end with the sun and the animal | Works |
| `/learn/<subject>/<lesson>/sources` | Every fact with the work behind it | Works |
| `/review` | The sky with every known idea, a round of cards, practice for two ideas that somebody mixes up | Works |
| `/` | The home page: interactive sky/sun, subjects, box, sources, stone cat, depth strata | **Works** (hero stacking & mobile sun overlap fixed in this PR) |
| `/profile`, and `/profile/` with `progress`, `hints`, `saved`, `animals` | Progress, hints, saved items with notes/undo, and animals collection | Works (PR #32) |
| `/settings` | Goal of the day, look, text size, reading aloud, less movement, delete own data with confirm | Works (PR #32) |
| `/sources`, `/licences`, `/privacy`, `/support`, and the page for a wrong address | Site pages, privacy contact email (`contact@mariokade.com`), confirmed Ko-fi/PayPal links and Support copy, 404 search | Works (PRs #32, #34) |

Everything that the remaining design screens show is in `design/screens/pages/index.html` (in both looks):

| Page to write | Its design in `design/screens/pages/` | What helps you |
| --- | --- | --- |
| Home | `WebHome` | The box of the cat is `src/player/box.tsx`, the stages of the animal are `src/parts/animal.tsx` |
| Profile on a computer, one long page | `WebProfile` | `src/lib/learn.ts` has `numbers`, `mixUps`, `secondTries`, `keep`, `drop`, `putBack`, `note` and `remember`. `monthOf` in `src/lib/day.ts` makes the calendar, `src/lib/kept.ts` finds the question for a saved thing |
| Profile on a phone, one screen each | `Profile`, `Progress`, `Hints`, `Saved`, `Settings` | The same. "Practise the difference" leads to `/review?apart=<idea>&apart=<idea>` |
| Animals, and one of them | `WebCollection`, `Collection`, `Figure` | `src/parts/story.tsx`, and `alive-turn.webp` in the folder of the animal with its 24 sides |
| Support | `WebSupport` | [`design/donations.md`](../design/donations.md) (confirmed on 24 December 2026; `GIVE` is live in `src/app/site.ts`) |
| All sources, licences, privacy, wrong address | Not drawn | Built in PR #32 |

The rules behind the screens are in [`design/screens.md`](../design/screens.md) and [`design/look.md`](../design/look.md).

## Where things are

It is one set of pages for phones and computers, in Preact 11 and TypeScript, built with Vite 8. Every page is also written as a finished HTML file, so it can be read before any program runs. The Android app is meant to wrap this same code.

| Folder in `web/` | What is in it |
| --- | --- |
| `scripts/content.mjs` | Turns `build/app` into small files that a page can load one by one, in `public/data` and `public/models`. It also cuts the pictures of the animals. Git ignores both folders |
| `scripts/prerender.mjs` | The last step of a build. Writes each page as HTML, with its title, its security rules, `robots.txt` and, after the launch, the sitemap |
| `src/lib/` | The logic without any page: what somebody knows, reviews, marking, the sky, the map, search. Every file has tests |
| `src/app/` | Addresses, loading, what the browser remembers, the menu and the foot |
| `src/pages/` | One file for each address |
| `src/player/` | The lesson, with one file for each kind of exercise |
| `src/review/` | The sky, the card and the four grades |
| `src/parts/` | What several pages share: words with formulas and sources, suns, animals, signs, sheets |
| `src/styles/` | All styles. They end up in one file, so every class name can be used only once |
| `tests/unit/`, `tests/e2e/` | The tests. `tests/e2e/example.ts` makes up a fuller Nemwer with more lessons, and a learner called Alex |

Three things come from outside `web/`, so that the website, the app and the checks always agree: `tools/runtime/mark.js` marks the answers, `tools/player/graph.js` draws the graphs, and `design/tokens/nemwer.css` holds the colours.

`node tests/e2e/example.ts some/folder` writes the made-up data as files. `alex.json` in there is what the browser of somebody with 15 ideas remembers. To see a page through their eyes, put that text into the browser's storage under the key `nemwer`.

A page is one file with three parts: `head` for its title, `load` for its data, and the page itself. `frame` says what stands around it: `app` for the menu and the foot, `site` for pages about Nemwer, `menu` for the menu alone, `head` for a menu on computers only, and `none` for a lesson.

**The first drawing** has to be the same in the browser as in the finished HTML. So a page is first drawn as if nobody had learned anything, and what the browser remembers comes right after it. Give a part that would jump then the class `wait`. The small program at the top of `index.html` sets the look before anything is visible, and sends somebody who comes back from `/` to `/today`.

**Preact 11** gives no `px` to plain numbers in a `style`, and passes `ref` on like any other property.

## Decisions to keep

These follow from the design and from what Mario wants. Change them only on purpose, because people's progress hangs on some of them.

- One lesson is one idea and one sun. A checkpoint isn't an idea, but it counts for the goal of the day.
- The goal of a day is never more than what can still be learned.
- The animal of a chapter is polished by the share of ideas that somebody knows, rounded down. It wakes up when all of them are known and the checkpoint is passed.
- An idea is mastered when every one of its cards would last 60 days, or when somebody solves the challenge at the first try without a hint.
- The reviews use [`ts-fsrs`](https://github.com/open-spaced-repetition/ts-fsrs). After the first review a card comes back in 10 minutes, 1, 2 or 8 days, for Forgot, Hard, Good and Easy.
- A round has at most 20 cards. The ideas that wait longest come first, with one card of each in turn. Every grade can be taken back.
- A learner's memory is never deleted because a lesson can't be found. Ids of lessons, steps and cards never change once they are on `main`.
- Everything stays in the browser, under the key `nemwer`. There is no account, no counting of visitors, and nothing is sent anywhere.
- Nothing is locked, and there are no lives, leagues, streaks or adverts. A wrong answer is "Not quite".
- Gold is only for what somebody knows, for a right answer, or for the one thing that a step is about. Blue is for what can be tapped.
- The cat is awake or asleep, never dead.
- The things to tap are at least 48 pixels high. Nothing moves on its own.
- Donations only on the website, only through Ko-fi and PayPal, and never in a lesson or a review. They unlock nothing. In the build for Android (`VITE_APP=1`) the links to them and to GitHub disappear, because Google Play has refused another app for such a link.
- The website and Android only. Mario has postponed iOS.

## Known faults, and what nobody has checked

**Known faults**

- Large pictures of the stone animals are a little soft on sharp screens, because their originals are only 400 × 500 pixels.
- `box.tsx` still shows three pictures of Schrödinger's box. The new 3D box is in `assets/models/schrodinger-cat`, about 1 MB, and isn't used yet.

Fixed in PR #32 and tested automatically in `web/tests/e2e/site.spec.ts`: the narrow 760px header counter stays on one line without overflow, `@google/model-viewer` loads cleanly under the page security policy, and `axe-core` WCAG 2.1 AA checks run on home and every app page in both dark and light looks.

**Looked at on pictures, and fine:** all steps of the lesson, its end and the map, on a computer and on a phone, in the dark look. The reviews from 360 to 1280 pixels wide, in both looks. Hero screenshots at phone (`390×844`) and desktop (`1280×800`, `1440×900`) are checked in this PR.

**Not checked at all, or only in part**

- The way through "I already know this", and the screen for somebody who doesn't know it yet
- Going on with a lesson that was left half way
- Manual keyboard-only and screen-reader testing
- Reading aloud on real phones, and any browser other than Chromium
- A round with more than 20 cards, a full storage, and files that fail to load half way

**When there are many lessons.** The plans of all subjects add up to more than 700 chapters, which would mean about 6,000 pages. Three things will need care then. `works.json` holds all sources in one file and should be split by subject. `search.json` already has 1.2 MB (260 KB compressed) with the maps that exist today, and it loads when somebody starts to search. And each animal adds about 2 MB to the repository.

## Hosting, publishing and the domain

| | |
| --- | --- |
| Host | Firebase Hosting, project `nemwer`, site `nemwer`, in Mario's Google account |
| Address | https://nemwer.web.app and https://nemwer.com |
| Plan | Free: 10 GB of storage and [10 GB of downloads a month](https://firebase.google.com/docs/hosting/usage-quotas-pricing). Beyond that the site is soon switched off until the next month, so pages have to stay light |
| Domain | `nemwer.com`, connected and showing the being-built page hidden from search engines |

There are no keys in this repository, and none are needed to build. Publishing needs somebody who is signed in to the Google account.

The small page that is online now is in [`website/being-built/`](website/being-built/), in case you ever need it again.

`web/firebase.json` is on `main` (added in PR #32). It uses `cleanUrls: true`, `trailingSlash: false`, `no-cache` headers by default, and one-year immutable caching for `/assets/**` and `/models/**`.

Files in `/assets` and `/models` can stay in a browser for a year, because their names change with their content. Check with the network tools of a browser that they really get the long time, and pages the short one.

**To publish by hand**, with the [Firebase tools](https://firebase.google.com/docs/cli):

```sh
uv run nemwer build                                                # from the main folder
cd web && npm run build
firebase login                                                     # opens a browser, where Mario signs in
firebase hosting:channel:deploy try --project nemwer               # a separate address, to show it first
firebase deploy --only hosting --project nemwer                    # the real one, after Mario's yes
```

**Search engines** stay out of every build until you set `NEMWER_LAUNCHED=1` for it. With it, `npm run build` writes canonical addresses for nemwer.com, a sitemap, and an open `robots.txt`.

**To publish automatically later.** The plan is a GitHub Action that builds and publishes after each merge into `main`, without a stored key. Google calls this Workload Identity Federation. It needs a service account with the role `roles/firebasehosting.admin`, and an identity pool that trusts only the repository `onyxtide/nemwer` and its branch `main`. Mario would run one script in the Google Cloud Shell to set that up. The script isn't written yet.

## What waits for Mario

1. Look at the website after the homepage hero stacking fix merges, and say yes before publishing.
2. Later, run the script for automatic publishing.

## Next steps, in order

1. **Done (PRs #32, #34):** lesson browser tests, profile (`progress`, `hints`, `saved`, `animals`, `settings`), home page, small pages (`sources`, `licences`, `privacy`, `support`, 404), confirmed Support wording and donation links (`design/donations.md`), `web/firebase.json`, `.github/workflows/web.yml`, `web/README.md`, main `README.md`, `axe-core` audit, and `model-viewer` CSP check.
2. **Merge the homepage hero layering and mobile sun position fix** (this PR), and verify hero screenshots on phone and desktop.
3. **Show the new 3D box** in the lesson (currently still uses pictures in `box.tsx`).
4. **Manual checks:** keyboard only, screen reader, Firefox and Safari, and load speed on a slow phone.
5. **Publish it, still hidden from search engines,** and show Mario. One finished lesson is enough for a first look.
6. **Launch** with `NEMWER_LAUNCHED=1`, once Mario says yes.
7. **Android**: wrap the same code with [Capacitor](https://capacitorjs.com/), built with `VITE_APP=1`, starting at `/today`. [`design/screens.md`](../design/screens.md#on-android) says what differs there.

## For the other parts of the project

- [`docs/app-data.md`](../docs/app-data.md) polishes an animal by the share of *concepts* that somebody knows, and wakes it with the last one. The website counts *lessons*, and the checkpoint wakes it. The words on the screen say "ideas", which means lessons. One of the two should change.
- The heights of the sun in [`design/figures.md`](../design/figures.md) belong to a bull that is 269 pixels wide.
- An animal shows its stages only if its folder has a file `stages.webp`, with six pictures in a row, each 400 × 500 pixels. Without it, the map shows the name and the story only. [docs/format.md](../docs/format.md) describes the file.
