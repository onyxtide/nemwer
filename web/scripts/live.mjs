// Looks whether the published website is the one in dist:
//
//   node scripts/live.mjs https://nemwer.com
//
// It reads every page, one file of every kind, and an address that doesn't exist. After publishing, a new page can
// need a moment to arrive everywhere, so it asks again for up to a minute.

import { readdirSync, readFileSync } from 'node:fs';
import { extname, join, relative, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const dist = fileURLToPath(new URL('../dist', import.meta.url));
const YEAR = 'max-age=31536000';

/** What is wrong with one answer, in words. */
export function compare(address, built, { status, text, headers }, wanted = 200) {
  if (status !== wanted) return [`${address} answers ${status} instead of ${wanted}`];
  if (text !== built) return [`${address} is not the page that was built`];
  const stays = headers.get('cache-control') ?? 'nothing said';
  const lasting = /^\/(assets|models)\//.test(address);
  if (lasting && !stays.includes(YEAR)) return [`${address} may not stay in the browser: ${stays}`];
  if (!lasting && stays.includes(YEAR)) return [`${address} would stay in the browser: ${stays}`];
  return [];
}

const files = () =>
  readdirSync(dist, { recursive: true, withFileTypes: true })
    .filter((entry) => entry.isFile())
    .map((entry) => relative(dist, join(entry.parentPath, entry.name)).split(sep).join('/'));

const addressOf = (file) => `/${file.replace(/(^|\/)index\.html$/, '$1').replace(/\.html$/, '')}`;

/** Every page, and the smallest file of every other kind. */
function chosen() {
  const all = files().filter((file) => file !== '404.html');
  const size = (file) => readFileSync(join(dist, file)).length;
  const pages = all.filter((file) => file.endsWith('.html'));
  const kinds = Map.groupBy(all.filter((file) => !file.endsWith('.html')), (file) => file.split('/')[0] + extname(file));
  return [...pages, ...[...kinds.values()].map((same) => same.sort((a, b) => size(a) - size(b))[0])];
}

async function look(site) {
  const wanted = [...chosen().map((file) => [addressOf(file), file, 200]), ['/this-page-does-not-exist', '404.html', 404]];
  const wrong = [];
  const next = async () => {
    for (let item = wanted.pop(); item; item = wanted.pop()) {
      const [address, file, status] = item;
      try {
        const answer = await fetch(site + address, { redirect: 'manual', signal: AbortSignal.timeout(20_000) });
        const text = Buffer.from(await answer.arrayBuffer()).toString('latin1');
        wrong.push(...compare(address, readFileSync(join(dist, file)).toString('latin1'), { status: answer.status, text, headers: answer.headers }, status));
      } catch (error) {
        wrong.push(`${address} doesn't answer: ${error.message}`);
      }
    }
  };
  const count = wanted.length;
  await Promise.all(Array.from({ length: 8 }, next));
  return { count, wrong };
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const site = (process.argv[2] ?? 'https://nemwer.com').replace(/\/$/, '');
  let result = await look(site);
  for (let tries = 0; result.wrong.length && tries < 4; tries += 1) {
    await new Promise((done) => setTimeout(done, 12_000));
    result = await look(site);
  }
  const { count, wrong } = result;
  console.log(wrong.length ? `${site} is not the website in dist:\n  ${wrong.slice(0, 20).join('\n  ')}` : `${site} shows the website in dist (${count} addresses looked at)`);
  process.exit(wrong.length ? 1 : 0);
}
