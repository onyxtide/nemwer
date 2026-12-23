/** Draws a page as plain HTML. scripts/prerender.mjs calls it once for every address. */
import { renderToString } from 'preact-render-to-string';
import { App } from './app/app';
import { createSource } from './app/data';
import { Missing } from './app/data';
import { prepare, view } from './app/router';
import { SITE, SUPPORT_IS_OPEN } from './app/site';

export { Missing, SITE, SUPPORT_IS_OPEN };

export async function draw(path: string, read: (name: string) => Promise<unknown>) {
  const used: Record<string, unknown> = {};
  const source = createSource(async (name) => (used[name] = await read(name)));
  const next = await prepare(path, source.get);
  view.value = next;
  return { html: renderToString(<App />), data: used, head: next.page.head(next.data, next.route.params), found: next.route.name !== 'lost' };
}
