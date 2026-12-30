# Handoff: the website

The state is that of 30 December 2026. All code is in [`web/`](../web/). Its first complete version came with pull requests 29, 32, 34 and 36, [pull request 43](https://github.com/onyxtide/nemwer/pull/43) brought what Mario asked for after playing the first unit, and [pull request 69](https://github.com/onyxtide/nemwer/pull/69) upscaled UX/UI across navigation, subjects, lessons, reviews, sources, and settings (with pill focus-ring polish added on 30 December). It takes its colours, signs and pictures from [`design/`](../design/). Code is source-available under the [MIT + No Capture License (MITNC-1.1)](../LICENSE).

- [In short](#in-short)
- [Run, test and build it](#run-test-and-build-it)
- [What works and what is missing](#what-works-and-what-is-missing)
- [Where things are](#where-things-are)
- [One code base for the website and the app](#one-code-base-for-the-website-and-the-app)
- [Decisions to keep](#decisions-to-keep)
- [Known faults, and what nobody has checked](#known-faults-and-what-nobody-has-checked)
- [Hosting, publishing and the domain](#hosting-publishing-and-the-domain)
- [What waits for Mario](#what-waits-for-mario)
- [Next steps, in order](#next-steps-in-order)
- [For the other parts of the project](#for-the-other-parts-of-the-project)

## In short

The whole first version of the website works across all 27 mapped subjects (1,085 units, 6,713 concepts, 4,177 planned lessons, 39 finished lessons): home page, subjects with search and filter pills, map, lesson player with hints, sources and celebratory completion, reviews with keyboard shortcuts, profile with progress/hints/saved items/animals, settings with backup summary, sources with PMC mirror links and citation copy, licences, privacy, support and the 404 page. It fits phones and computers, and progress stays in the browser. Medicine and pharmacology remain gated by `expert_review: true` in [`curriculum/subjects.yaml`](../curriculum/subjects.yaml).

**It is online at https://nemwer.com since 25 December 2026,** and open to search engines since Mario's yes on the same day (PR #44). Every merge into `main` [publishes it by itself](#hosting-publishing-and-the-domain).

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
npm run app                  # the same pages for the Android app, in web/dist-app
```

Run `uv run nemwer build` again after a lesson, a map or a 3D model has changed. With `--drafts` it also takes lessons that still wait for a review.

| Check | Command, in `web/` | Result on 25 December |
| --- | --- | --- |
| Types | `npm run check` | clean |
| Logic | `npm test` | 400 tests passed, in three seconds |
| Build | `npm run build` | 206 pages |
| Browser and accessibility | `npm run e2e -- --trace off`, after a build | passed, on a phone and on a computer, in both looks, with the `axe-core` checks for WCAG 2.1 AA |
| Lessons and tools, from the main folder | `uv run nemwer check`, `uv run pytest` | passed |

The browser tests cover the home page, lessons, reviews, the profile, the settings, the small pages and the 3D figures. They also play a lesson with the keyboard alone, and try a full storage, a file that breaks off, and a round of 20 cards. Each test also fails when a page reports an error or is wider than its window.

On GitHub the same tests run in Firefox and in the browser of the iPhone too (`ALL_BROWSERS=1`). On your own computer those two need `npx playwright install firefox webkit` first.

I also tried it with the branches of all subjects joined by [join-branches.sh](join-branches.sh). The website then has 359 pages and builds in two seconds, and the maps of mathematics, chemistry and biology look right. The tests of the website pass there too.

## What works and what is missing

| Address | What is there | State |
| --- | --- | --- |
| `/today` | The sun of the day between the horns, the next lesson, and how many ideas are sinking | Works |
| `/subjects` | All 27 subjects by area, and a search through subjects, chapters, lessons and ideas | Works |
| `/subjects/<subject>`, `/subjects/<subject>/<chapter>` | The map: suns above the horizon are known, blue circles can be started | Works |
| `/learn/<subject>/<lesson>` | The lesson: all ten kinds of exercise, a reply to every wrong answer, hints, sources, terms, bookmarks, reading aloud, 3D figures, the end with the sun and the animal | Works |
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
| Animals, and one of them | `WebCollection`, `Collection`, `Figure` | `src/parts/story.tsx`. The finished figurine can be turned in 3D, with `src/player/solid.tsx` |
| Support | `WebSupport` | [`design/donations.md`](../design/donations.md) (confirmed on 24 December 2026; `GIVE` is live in `src/app/site.ts`) |
| All sources, licences, privacy, wrong address | Not drawn | Built in PR #32 |

The rules behind the screens are in [`design/screens.md`](../design/screens.md) and [`design/look.md`](../design/look.md).

## Where things are

It is one set of pages for phones and computers, in Preact 11 and TypeScript, built with Vite 8. Every page is also written as a finished HTML file, so it can be read before any program runs. The Android app is meant to wrap this same code.

| Folder in `web/` | What is in it |
| --- | --- |
| `scripts/content.mjs` | Turns `build/app` into small files that a page can load one by one, in `public/data` and `public/models`. It also cuts the pictures of the animals. Git ignores both folders |
| `scripts/live.mjs` | Looks whether the published website is the one that was built |
| `scripts/allow-publishing.sh` | Mario runs it once, so that GitHub may publish |
| `scripts/prerender.mjs` | The last step of a build. Writes each page as HTML, with its title, its security rules, `robots.txt` and, after the launch, the sitemap |
| `src/lib/` | The logic without any page: what somebody knows, reviews, marking, the sky, the map, search. Every file has tests |
| `src/app/` | Addresses, loading, what the browser remembers, the menu and the foot |
| `src/pages/` | One file for each address |
| `src/player/` | The lesson, with one file for each kind of exercise |
| `src/review/` | The sky, the card and the four grades |
| `src/parts/` | What several pages share: words with formulas and sources, suns, animals, signs, sheets |
| `src/styles/` | All styles. They end up in one file, so every class name can be used only once |
| `tests/unit/`, `tests/e2e/` | The tests. `tests/e2e/example.ts` makes up a fuller Nemwer with more lessons, and a learner called Alex. A test with a learner always begins on the same evening, because what the pages say depends on the day |

Some things come from outside `web/`, so that the website, the app, the test page and the checks always agree: `tools/runtime/mark.js` marks the answers, `tools/player/replies.js` chooses what to say to a wrong one, `tools/player/graph.js` draws the graphs, `tools/player/solid.js` lets a 3D figure take the place of its picture, and `design/tokens/nemwer.css` holds the colours.

`node tests/e2e/example.ts some/folder` writes the made-up data as files. `alex.json` in there is what the browser of somebody with 15 ideas remembers. To see a page through their eyes, put that text into the browser's storage under the key `nemwer`.

A page is one file with three parts: `head` for its title, `load` for its data, and the page itself. `frame` says what stands around it: `app` for the menu and the foot, `site` for pages about Nemwer, `menu` for the menu alone, `head` for a menu on computers only, and `none` for a lesson.

**The first drawing** has to be the same in the browser as in the finished HTML. So a page is first drawn as if nobody had learned anything, and what the browser remembers comes right after it. Give a part that would jump then the class `wait`. The small program at the top of `index.html` sets the look before anything is visible, and sends somebody who comes back from `/` to `/today`.

**Preact 11** gives no `px` to plain numbers in a `style`, and passes `ref` on like any other property.

## One code base for the website and the app

The website and the Android app grow together. Every page is written once, in `web/src/`, and works in both. So a change for one is a change for the other, and GitHub builds and tests both for each pull request.

| | Website | Android app |
| --- | --- | --- |
| Build | `npm run build`, into `dist` | `npm run app`, into `dist-app` |
| Pages | Each one is a finished HTML file | One empty page. The program in it draws the rest by the address |
| Begins at | `/`, or `/today` for somebody who has learned before | `/today` |
| Files of the lessons | From the server, one by one | All of them are in the app, so it works without a network |
| Left out | Nothing | Donations and links to the code, because of the rules of the store |

What to keep in mind for every change:

- **Only `src/app/site.ts` knows where the code runs.** Ask `IN_APP` there, and only for what the store or the phone demands. A page that is different "because it is the app" is a sign of a mistake.
- **Nothing may need our server.** No page fetches anything but its own files. `tests/e2e/app.spec.ts` fails when the app asks for something from outside.
- **What is kept on the device goes through `src/app/store.ts`.** The app can put another place there without any page noticing.
- **Fingers first.** Things to tap are at least 48 pixels high, everything works at a width of 360, and nothing needs a mouse over it.
- **Slow phones count.** `howReady` in `tools/player/solid.js` decides how much a device gets ready before anybody asks. Files of 3D figures stay at about 1 MB.
- **New lessons need no new code.** Both builds take them from `nemwer build`.

**What is still missing for the app:** the shell around `dist-app`, with [Capacitor](https://capacitorjs.com/), its icon and first screen, the way back with a swipe, and an account for the Play Store, which only Mario can open. Capacitor shows `index.html` for every address without an ending, and `node scripts/serve.mjs --app` does the same on a computer.

## Decisions to keep

These follow from the design and from what Mario wants. Change them only on purpose, because people's progress hangs on some of them.

- One lesson is one idea and one sun. A checkpoint isn't an idea, but it counts for the goal of the day.
- The goal of a day is never more than what can still be learned.
- The animal of a chapter is polished by the share of ideas that somebody knows, rounded down. When all of them are known and the checkpoint is passed, its eyes light up. It stays a figurine of glass, and can then be turned in 3D.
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

- The half polished stages of an animal are a little soft where they stand large on a sharp screen, because their originals are only 400 × 500 pixels. The finished figurine comes from its larger poster and is sharp.

Fixed in PR #32 and tested automatically in `web/tests/e2e/site.spec.ts`: the narrow 760px header counter stays on one line without overflow, `@google/model-viewer` loads cleanly under the page security policy, and `axe-core` WCAG 2.1 AA checks run on home and every app page in both dark and light looks.

**Looked at on pictures, and fine:** all steps of the lesson, its end and the map, on a computer and on a phone, in the dark look. The reviews from 360 to 1280 pixels wide, in both looks. The box of the cat and its 3D figure in every state, on a phone and on a computer. All graphs, with their sliders at five places.

**Nobody has checked yet**

- A screen reader, used by somebody who knows one
- Reading aloud on real phones
- How fast the 3D figures are on a cheap phone

**When there are many lessons.** The plans of all subjects add up to more than 700 chapters, which would mean about 6,000 pages. Four things will need care then. The app can't carry all lessons and has to fetch a chapter when somebody opens it. `works.json` holds all sources in one file and should be split by subject. `search.json` already has 1.2 MB (260 KB compressed) with the maps that exist today, and it loads when somebody starts to search. And each animal adds about 2 MB to the repository.

## Hosting, publishing and the domain

| | |
| --- | --- |
| Host | Firebase Hosting, project `nemwer`, site `nemwer`, in Mario's Google account |
| Address | https://nemwer.web.app and https://nemwer.com |
| Plan | Free: 10 GB of storage and [10 GB of downloads a month](https://firebase.google.com/docs/hosting/usage-quotas-pricing). Beyond that the site is soon switched off until the next month, so pages have to stay light |
| Domain | `nemwer.com`, online and open to search engines. `www.nemwer.com` leads to it |

The small page that was there before is in [`website/being-built/`](website/being-built/), in case you ever need it again.

`web/firebase.json` is on `main` (added in PR #32). It uses `cleanUrls: true`, `trailingSlash: false`, `no-cache` headers by default, and one-year immutable caching for `/assets/**` and `/models/**`.

Files in `/assets` and `/models` can stay in a browser for a year, because their names change with their content. `live.mjs` checks that they really get the long time, and pages the short one.

**Publishing goes by itself.** After every merge into `main` that touches the website or its lessons, the workflow [`web.yml`](../.github/workflows/web.yml) runs all tests, and then publishes exactly the files that passed them. If a test fails, the old website stays. At the end, [`web/scripts/live.mjs`](../web/scripts/live.mjs) reads every page at nemwer.com and compares it with the one that was built.

No password and no key is stored anywhere. GitHub proves with every run who it is, and Google lets in only this repository, this branch and this workflow. Google calls this Workload Identity Federation. The account it uses may publish to Hosting, and change nothing else. **Mario set this up on 25 December with the script below.** It is only needed again if the workflow file gets another name (change it in the script too), or if somebody took the permission back:

1. Open the [Google Cloud Shell](https://shell.cloud.google.com/?project=nemwer&show=terminal), signed in with the account that owns the Firebase project. It is a terminal in the browser, so there is nothing to install.
2. Paste this line, press Enter, and click "Authorize" if it asks:

   ```sh
   curl -fsSL https://raw.githubusercontent.com/onyxtide/nemwer/main/web/scripts/allow-publishing.sh | bash
   ```

3. After about a minute it says "Done". A publishing that failed before can now be started again on the [page of the workflow](https://github.com/onyxtide/nemwer/actions/workflows/web.yml).

[The script](../web/scripts/allow-publishing.sh) says at its top what it does and how to take the permission back.

**To publish by hand**, for example to show something before it is merged, with the [Firebase tools](https://firebase.google.com/docs/cli):

```sh
uv run nemwer build                                                # from the main folder
cd web && NEMWER_LAUNCHED=1 npm run build
firebase login                                                     # opens a browser, where Mario signs in
firebase hosting:channel:deploy try --project nemwer               # a separate address, to show it first
firebase deploy --only hosting --project nemwer                    # the real one, after Mario's yes
```

**Search engines** stay out of every build that you make by hand, unless you set `NEMWER_LAUNCHED=1` for it. With it, `npm run build` writes canonical addresses for nemwer.com, a sitemap, and an open `robots.txt`. A subject or a chapter without a finished lesson stays out of the sitemap and keeps its `noindex`, because whoever comes for it would find only a plan. It is listed by itself with its first finished lesson.

What gets published is decided by the line `NEMWER_LAUNCHED: "1"` in `web.yml`. With `""` there, the next published website asks search engines to leave again, which can take them weeks. If you ever publish by hand, set it for the build too, or the website disappears from the search.

**Before many people come,** look at the downloads. On a phone the home page takes 0.7 MB the first time, a lesson 0.3 MB, and a model in 3D 0.5 to 1 MB. So the free 10 GB are used up by roughly 4,000 to 10,000 new visitors in a month, and then the site is off until the next month. Two ways out: the [Blaze plan](https://firebase.google.com/docs/hosting/usage-quotas-pricing) with a budget alert ($0.15 for each further GB), or Cloudflare as a cache in front of it. Also set a limit for [old releases](https://firebase.google.com/docs/hosting/manage-hosting-resources#release-storage-settings), for example 20, because each keeps its 20 MB.

## What waits for Mario

1. Decide how to pay for downloads before many people come (above).
2. Tell Google about the website in the [Search Console](https://search.google.com/search-console), if it should be found sooner: add the domain `nemwer.com`, put the line that Google shows into the DNS settings at Cloudflare, and hand in `https://nemwer.com/sitemap.xml`.
3. Open an account for the Play Store, once the app is ready to be tried.

## Next steps, in order

1. **Done (PRs #32, #34):** lesson browser tests, profile (`progress`, `hints`, `saved`, `animals`, `settings`), home page, small pages (`sources`, `licences`, `privacy`, `support`, 404), confirmed Support wording and donation links (`design/donations.md`), `web/firebase.json`, `.github/workflows/web.yml`, `web/README.md`, main `README.md`, `axe-core` audit, and `model-viewer` CSP check.
2. **Done (PR #36):** the title and the buttons of the home page stay uncovered, on phone and desktop.
3. **Done (PR #43):** a reply to every wrong answer, the box and the finished figurines in 3D without a freeze, the dotted line under terms, names of curves above a graph, tests with the keyboard alone and in Firefox and the iPhone's browser, pictures without a 3D button in browsers that can't draw in 3D, the build for the app, and publishing from GitHub.
4. **Done (25 December):** published at nemwer.com, first hidden from search engines. All 219 addresses were compared with the build.
5. **Done (PR #44):** the launch. Search engines may list every page with a finished lesson, and the general pages.
6. **Done (PRs #68, #69, 30 December):** source integrity screening (Retraction Watch, Blacklight, PublicPaper, PMC mirrors for Springer prefixes), website UX/UI upscale with pill focus-ring polish, and all 27 curriculum maps merged and independently reviewed (1,085 units, 6,713 concepts, 4,177 planned lessons, 39 finished lessons; `medicine` and `pharmacology` remain gated by `expert_review: true` in `curriculum/subjects.yaml`).
7. **Android**: put [Capacitor](https://capacitorjs.com/) around `dist-app`. [One code base](#one-code-base-for-the-website-and-the-app) says what is ready, and [`design/screens.md`](../design/screens.md#on-android) what differs there.

## For the other parts of the project

- The heights of the sun in [`design/figures.md`](../design/figures.md) belong to a bull that is 269 pixels wide.
- An animal shows its stages only if its folder has a file `stages.webp`, with six pictures in a row, each 400 × 500 pixels. Without it, the map shows the name and the story only. [docs/format.md](../docs/format.md) describes the file.
