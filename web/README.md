# Nemwer website

The website of Nemwer, built with Preact, TypeScript and Vite. Every page is also written as plain HTML at build time, and the Android app will wrap this same code with Capacitor (`VITE_APP=1`).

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
node scripts/serve.mjs       # preview web/dist on http://localhost:4173
npm run e2e -- --trace off   # browser and accessibility tests (Playwright + axe-core)
```

## Publishing

Builds keep search engines out (`robots.txt` disallows crawling and pages include `noindex`) until `NEMWER_LAUNCHED=1` is set for `npm run build`. Firebase Hosting configuration lives in [`firebase.json`](firebase.json).
