# Handoff: the website

The state is that of 23 December 2026. All code is in [`web/`](../web/), on the branch `claude/project-thread-jj3uow`. It builds on the design of [pull request 5](https://github.com/onyxtide/nemwer/pull/5), which this branch already contains up to its commit `bca2a76`.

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

Started on your own computer, the website already lets somebody look for a subject, open its map, play the finished lesson from start to end, see its sources, and review the ideas later. It fits phones and computers, and progress stays in the browser.

Still missing are the home page, the profile with its settings, the animals, and the small pages. They exist as addresses with nothing but a heading on them.

**Nothing of this is online.** https://nemwer.web.app shows one small page that says Nemwer is being built. nemwer.com isn't connected yet.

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

| Check | Command, in `web/` | Result on 23 December |
| --- | --- | --- |
| Types | `npm run check` | clean |
| Logic | `npm test` | 358 tests passed, in one second |
| Browser | `npm run e2e -- --trace off`, after a build | 13 passed, 1 skipped because it is only for phones |
| The whole lesson, to look at | `node tests/e2e/play.mjs build/play/wide`, with the server running | no errors, on a computer and on a phone |
| Lessons and tools, from the main folder | `uv run nemwer check`, `uv run pytest` | passed |

The browser tests cover the reviews only. Each of them also fails when a page reports an error or is wider than its window. `play.mjs` plays the lesson of the cat with wrong and right answers and takes a picture of every state. It isn't an automatic test yet.

I also tried it in two separate copies. With pull requests 5 and [6](https://github.com/onyxtide/nemwer/pull/6) joined, the changed lesson of pull request 6 plays well. With all open branches joined by `handoff/join-branches.sh` (pull request 24), the website has 359 pages and builds in two seconds, and the maps of mathematics, chemistry and biology look right. The tests of the website pass in both.

## What works and what is missing

| Address | What is there | State |
| --- | --- | --- |
| `/today` | The sun of the day between the horns, the next lesson, and how many ideas are sinking | Works |
| `/subjects` | All 21 subjects by area, and a search through subjects, chapters, lessons and ideas | Works |
| `/subjects/<subject>`, `/subjects/<subject>/<chapter>` | The map: suns above the horizon are known, blue circles can be started | Works |
| `/learn/<subject>/<lesson>` | The lesson: all ten kinds of exercise, hints, sources, terms, bookmarks, reading aloud, the end with the sun and the animal | Works |
| `/learn/<subject>/<lesson>/sources` | Every fact with the work behind it | Works |
| `/review` | The sky with every known idea, a round of cards, practice for two ideas that somebody mixes up | Works |
| `/` | The home page | **Only a heading** |
| `/profile`, and `/profile/` with `progress`, `hints`, `saved`, `animals` | The profile | **Only a heading**, but its logic is written and tested |
| `/settings` | Goal of the day, look, text size, reading aloud, less movement, own data | **Only a heading**. The look can be changed in the header |
| `/sources`, `/licences`, `/privacy`, `/support`, and the page for a wrong address | | **Only a heading** |

Everything that the missing pages say and show is designed. On the branch of pull request 5, open `design/screens/pages/index.html` in a browser. It leads to every screen in both looks:

| Page to write | Its design in `design/screens/pages/` | What helps you |
| --- | --- | --- |
| Home | `WebHome` | The box of the cat is `src/player/box.tsx`, the stages of the animal are `src/parts/animal.tsx` |
| Profile on a computer, one long page | `WebProfile` | `src/lib/learn.ts` has `numbers`, `mixUps`, `secondTries`, `keep`, `drop`, `putBack`, `note` and `remember`. `monthOf` in `src/lib/day.ts` makes the calendar, `src/lib/kept.ts` finds the question for a saved thing |
| Profile on a phone, one screen each | `Profile`, `Progress`, `Hints`, `Saved`, `Settings` | The same. "Practise the difference" leads to `/review?apart=<idea>&apart=<idea>` |
| Animals, and one of them | `WebCollection`, `Collection`, `Figure` | `src/parts/story.tsx`, and `alive-turn.webp` in the folder of the animal with its 24 sides |
| Support | `WebSupport` | [`design/donations.md`](../design/donations.md). It stays hidden until `GIVE` in `src/app/site.ts` has both addresses |
| All sources, licences, privacy, wrong address | Not drawn | See [Next steps](#next-steps-in-order) |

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

- In a window of 760 to 800 pixels, "2 of 2 today" in the header breaks into two lines. At 900 it fits. `white-space: nowrap` alone makes the page 13 pixels too wide at 760, so the gaps in the menu have to shrink there too.
- Large pictures of the stone animals are a little soft on sharp screens, because their originals are only 400 × 500 pixels.
- `box.tsx` still shows three pictures of Schrödinger's box. The new 3D box is in `assets/models/schrodinger-cat`, about 1 MB, and isn't used yet.
- Other 3D models open with `@google/model-viewer`, another 1 MB that loads only after a tap. Nobody has tried it together with the page's security rules.

**Looked at on pictures, and fine:** all steps of the lesson, its end and the map, on a computer and on a phone, in the dark look. The reviews from 360 to 1280 pixels wide, in both looks.

**Not checked at all, or only in part**

- The way through "I already know this", and the screen for somebody who doesn't know it yet
- Going on with a lesson that was left half way
- Using everything with the keyboard alone, or with a screen reader. `axe-core` is installed for an automatic check, but no test uses it yet
- Contrast in the light look, and all pages in the light look on a wide screen
- Reading aloud on real phones, and any browser other than Chromium
- A round with more than 20 cards, a full storage, and files that fail to load half way

**When there are many lessons.** The plans of all subjects add up to more than 700 chapters, which would mean about 6,000 pages. Three things will need care then. `works.json` holds all sources in one file and should be split by subject. `search.json` already has 1.2 MB (260 KB compressed) with the maps that exist today, and it loads when somebody starts to search. And each animal adds about 2 MB to the repository.

## Hosting, publishing and the domain

| | |
| --- | --- |
| Host | Firebase Hosting, project `nemwer`, site `nemwer`, in Mario's Google account |
| Address | https://nemwer.web.app |
| Plan | Free: 10 GB of storage and [10 GB of downloads a month](https://firebase.google.com/docs/hosting/usage-quotas-pricing). Beyond that the site is soon switched off until the next month, so pages have to stay light |
| Domain | nemwer.com, bought by Mario. Its name servers are Cloudflare's, and it had no DNS records on 23 December |

There are no keys in this repository, and none are needed to build. Publishing needs somebody who is signed in to the Google account.

The small page that is online now is in [`website/being-built/`](website/being-built/), in case you ever need it again.

**Before the first real release** write `web/firebase.json`. It doesn't exist yet. This is what I planned. The lines for addresses and the two security lines are in use on the small page. The rest hasn't been tried.

```json
{
  "hosting": {
    "site": "nemwer",
    "public": "dist",
    "ignore": ["firebase.json", "**/.*"],
    "cleanUrls": true,
    "trailingSlash": false,
    "headers": [
      {
        "source": "**",
        "headers": [
          { "key": "Cache-Control", "value": "no-cache" },
          { "key": "X-Content-Type-Options", "value": "nosniff" },
          { "key": "Referrer-Policy", "value": "strict-origin-when-cross-origin" }
        ]
      },
      {
        "source": "/@(assets|models)/**",
        "headers": [{ "key": "Cache-Control", "value": "public, max-age=31536000, immutable" }]
      }
    ]
  }
}
```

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

**To connect nemwer.com**, Mario needs both accounts:

1. In the [Firebase console](https://console.firebase.google.com/project/nemwer/hosting/sites) choose "Add custom domain" and enter `nemwer.com`.
2. Copy the records that it shows into the DNS page of Cloudflare. Set the cloud of each one to grey, "DNS only", so that Firebase can issue the certificate. That can take up to a day.
3. Press Verify in Firebase. Then do the same for `www.nemwer.com`, with a redirect to `nemwer.com`.

**To publish automatically later.** The plan is a GitHub Action that builds and publishes after each merge into `main`, without a stored key. Google calls this Workload Identity Federation. It needs a service account with the role `roles/firebasehosting.admin`, and an identity pool that trusts only the repository `onyxtide/nemwer` and its branch `main`. Mario would run one script in the Google Cloud Shell to set that up. The script isn't written yet.

## What waits for Mario

1. Connect nemwer.com, as described above.
2. Send the addresses of Ko-fi and PayPal, and read the text of the Support page. Where the money goes, and that Nemwer isn't a registered charity, are drafts.
3. Look at the website before it goes online, and say yes to it.
4. Merge the pull requests. This one comes after 6 and 5.
5. Later, run the script for automatic publishing.

## Next steps, in order

1. **Merge** pull requests 6 and 5, then this one. Run `uv run nemwer build` again afterwards.
2. **Turn `play.mjs` into real browser tests** for the lesson, before you change anything in the player.
3. **Write the profile**, with progress, hints, saved things, animals and settings. Mario asked for it in particular.
4. **Write the home page.**
5. **Write the small pages.**
   - All sources: every work that a finished lesson uses, with its licence and the lessons that use it.
   - Licences: lessons under CC BY-SA 4.0, or CC BY-NC-SA 4.0 when a source asks for it. Code under Apache 2.0. The fonts Commissioner and STIX Two under the Open Font License. The name and the logo aren't covered, as the [README](../README.md#licences) says. The design leaves out the figure of the bull too, and Mario still has to confirm that.
   - Privacy: nothing leaves the browser, there is no account, no cookie and no counting. Firebase, as the host, sees the network address of each visitor. Mario should read this page before the launch, and say which address people can write to.
   - Wrong address: one line, the search, and a way back.
6. **Show the new 3D box** in the lesson, and try the 3D viewer with the security rules of the page.
7. **Check it as a whole**: `axe-core` on every page, keyboard only, both looks, 360 to 1600 pixels, Firefox and Safari, and how fast it opens on a slow phone.
8. **Add a workflow for `web/`** to `.github/workflows/` with types, unit tests, build and browser tests. The one that is there checks the lessons only. Add a short `web/README.md` as well.
9. **Update the main README.** It still says that the code for the website will get its folder later, and that there is nothing to play yet.
10. **Publish it, still hidden from search engines,** and show Mario. One finished lesson is enough for a first look.
11. **Launch** with the domain and `NEMWER_LAUNCHED=1`, once Mario says yes.
12. **Android**: wrap the same code with [Capacitor](https://capacitorjs.com/), built with `VITE_APP=1`, starting at `/today`. [`design/screens.md`](../design/screens.md#on-android) says what differs there.

## For the other parts of the project

- [`docs/app-data.md`](../docs/app-data.md) polishes an animal by the share of *concepts* that somebody knows, and wakes it with the last one. The website counts *lessons*, and the checkpoint wakes it. The words on the screen say "ideas", which means lessons. One of the two should change.
- The heights of the sun in [`design/figures.md`](../design/figures.md) belong to a bull that is 269 pixels wide.
- An animal shows its stages only if its folder has a file `stages.webp`, with six pictures in a row, each 400 × 500 pixels. Without it, the map shows the name and the story only. The branch `handoff/lesson-format` adds that file to the format.
