// The last step of the build: writes every page as a finished HTML file.
//
// A page is readable before any program runs, search engines can read all of it, and it opens at once on a slow phone.
// src/server.tsx draws the pages with the same code that runs in the browser.

import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const web = join(dirname(fileURLToPath(import.meta.url)), '..');
/** In the app every address shows the same empty page, and the program in it draws the rest (scripts/app.mjs). */
const APP = process.env.VITE_APP === '1';
const dist = join(web, APP ? 'dist-app' : 'dist');
const { draw, Missing, SITE, SUPPORT_IS_OPEN } = await import(pathToFileURL(join(web, 'build', 'server', 'server.js')).href); // Windows needs an address, not a path

/** While the site is not open to everybody yet, search engines stay out. */
const LAUNCHED = process.env.NEMWER_LAUNCHED === '1';

const escape = (text) => String(text).replace(/[&<>"]/g, (sign) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[sign]);
const asScript = (value) => JSON.stringify(value).replace(/</g, '\\u003c');

const read = async (name) => {
  try {
    return JSON.parse(readFileSync(join(dist, 'data', `${name}.json`), 'utf8'));
  } catch (error) {
    if (error.code === 'ENOENT') throw new Missing(name);
    throw error;
  }
};

/** Every address. A new lesson or subject needs no change here. */
async function addresses() {
  const { subjects } = await read('shelf');
  const maps = await Promise.all(subjects.map(({ id }) => read(`subjects/${id}`)));
  const pages = ['/', '/today', '/subjects', '/review', '/profile', '/profile/progress', '/profile/hints', '/profile/saved', '/profile/animals', '/settings', '/sources', '/privacy', '/licences'];
  if (SUPPORT_IS_OPEN) pages.push('/support');
  for (const { id, units } of maps) {
    pages.push(`/subjects/${id}`);
    for (const unit of units) {
      pages.push(`/subjects/${id}/${unit.id}`);
      for (const lesson of [...unit.lessons, unit.checkpoint]) {
        if (lesson?.state === 'ready') pages.push(`/learn/${lesson.id}`, `/learn/${lesson.id}/sources`);
      }
    }
  }
  return pages;
}

const template = readFileSync(join(dist, 'index.html'), 'utf8');

/** What a page may load. Scripts come from this site only, and the one inside the page is known by its fingerprint. */
function policy() {
  const inside = [...template.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(([, code]) => `'sha256-${createHash('sha256').update(code).digest('base64')}'`);
  const rules = {
    'default-src': "'self'",
    'script-src': ["'self'", "'wasm-unsafe-eval'", ...inside].join(' '),
    'style-src': "'self' 'unsafe-inline'",
    'img-src': "'self' data: blob:",
    'connect-src': "'self' blob: data:",
    'object-src': "'none'",
    'base-uri': "'none'",
    'form-action': "'self'",
  };
  return Object.entries(rules).map(([name, value]) => `${name} ${value}`).join('; ');
}

function fill({ html, data, head }, path) {
  const address = `${SITE}${path === '/' ? '/' : path}`;
  const listed = LAUNCHED && head.listed !== false;
  const tags = [
    `<title>${escape(head.title)}</title>`,
    `<meta name="description" content="${escape(head.about)}" />`,
    `<meta http-equiv="Content-Security-Policy" content="${escape(policy())}" />`,
    listed ? `<link rel="canonical" href="${escape(address)}" />` : '<meta name="robots" content="noindex" />',
    `<meta property="og:site_name" content="Nemwer" />`,
    `<meta property="og:title" content="${escape(head.title)}" />`,
    `<meta property="og:description" content="${escape(head.about)}" />`,
    `<meta property="og:type" content="website" />`,
    `<meta property="og:url" content="${escape(address)}" />`,
    `<meta property="og:image" content="${SITE}/icons/app-icon-512.png" />`,
    `<meta name="twitter:card" content="summary" />`,
    ...(head.facts ? [`<script type="application/ld+json">${asScript(head.facts)}</script>`] : []),
  ];
  return template
    .replace('<!--head-->', () => tags.join('\n    '))
    .replace('<!--app-->', () => html)
    .replace('<!--data-->', () => `<script type="application/json" id="data">${asScript(data)}</script>`);
}

const write = (name, text) => {
  mkdirSync(dirname(join(dist, name)), { recursive: true });
  writeFileSync(join(dist, name), text);
};

if (APP) {
  const { head } = await draw('/today', read);
  write('index.html', fill({ html: '', data: {}, head }, '/today'));
  console.log('one page for the app');
  process.exit();
}

const listed = [];
const pages = await addresses();
for (const path of pages) {
  const page = await draw(path, read);
  if (!page.found) throw new Error(`There is no page for ${path}`);
  if (page.head.listed !== false) listed.push(path);
  write(path === '/' ? 'index.html' : `${path.slice(1)}.html`, fill(page, path));
}
write('404.html', fill(await draw('/nothing-is-here', read), '/404'));

write('robots.txt', LAUNCHED ? `User-agent: *\nAllow: /\nSitemap: ${SITE}/sitemap.xml\n` : 'User-agent: *\nDisallow: /\n');
if (LAUNCHED) {
  const urls = listed.map((path) => `  <url><loc>${escape(SITE + path)}</loc></url>`).join('\n');
  write('sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls}\n</urlset>\n`);
}
console.log(`${pages.length + 1} pages${LAUNCHED ? '' : ', hidden from search engines'}`);
