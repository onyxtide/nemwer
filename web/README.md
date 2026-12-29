# Nemwer website

The website of Nemwer, built with Preact, TypeScript and Vite. Every page is also written as plain HTML at build time, and the Android app will wrap this same code with Capacitor. [One code base for the website and the app](../handoff/website.md#one-code-base-for-the-website-and-the-app) says what that asks of every change.

## Run locally

You need [uv](https://docs.astral.sh/uv/) and Node 22.18 or newer. From the repository root:

```sh
uv sync
npm ci --prefix tools/runtime
npm ci --prefix web
uv run nemwer build

cd web
npm run dev                  # development server on http://localhost:5173
```

## Check, test and build

Run inside `web/`:

```sh
npm run check                # TypeScript type check
npm test                     # unit tests (Vitest)
npm run build                # production build and prerender into web/dist
npm run app                  # the same pages for the Android app, into web/dist-app
node scripts/serve.mjs       # preview web/dist on http://localhost:4173
npm run e2e -- --trace off   # browser and accessibility tests (Playwright + axe-core), of the app too once it is built
```

## Publishing

GitHub publishes to https://nemwer.com after every merge into `main` whose tests pass ([`web.yml`](../.github/workflows/web.yml)). [How it is set up](../handoff/website.md#hosting-publishing-and-the-domain) is in the handoff. `node scripts/live.mjs https://nemwer.com` compares the published website with the one in `dist`.

Builds keep search engines out (`robots.txt` disallows crawling and pages include `noindex`) unless `NEMWER_LAUNCHED=1` is set for `npm run build`, as it is in `web.yml`. Firebase Hosting configuration lives in [`firebase.json`](firebase.json).
