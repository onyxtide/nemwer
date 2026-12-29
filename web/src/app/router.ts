/** Goes from page to page without loading everything again. */
import { batch, computed, signal } from '@preact/signals';
import type { Shelf } from '../lib/content';
import { match, type Route } from '../lib/routes';
import { Missing, source, type Get } from './data';
import { pages, type Page } from './pages';
import { IN_APP } from './site';

export interface View {
  route: Route;
  page: Page;
  data: unknown;
  shelf: Shelf;
}

export const view = signal<View | null>(null);
/** All subjects. Every page may use it. */
export const shelf = computed(() => view.value?.shelf);
/** The part of the address behind #, without the sign. */
export const place = signal('');
/** The part behind ?, with the sign. */
export const query = signal('');
export const busy = signal(false);

export async function prepare(path: string, get: Get = source.get): Promise<View> {
  const route = match(IN_APP && path === '/' ? '/today' : path); // the home page introduces Nemwer to those who don't have the app
  const [page, all] = await Promise.all([pages[route.name](), get<Shelf>('shelf')]);
  try {
    return { route, page, data: await page.load?.({ params: route.params, get }), shelf: all };
  } catch (error) {
    if (!(error instanceof Missing)) throw error;
    return { route: { name: 'lost', params: {} }, page: await pages.lost(), data: undefined, shelf: all };
  }
}

export type Direction = 'forward' | 'backward' | 'fade';

const ROUTE_DEPTH: Record<Route['name'], number> = {
  home: 0,
  today: 1,
  subjects: 1,
  review: 1,
  profile: 1,
  sources: 1,
  support: 1,
  privacy: 1,
  licences: 1,
  lost: 1,
  settings: 2,
  map: 2,
  lesson: 3,
  'lesson-sources': 4,
};

export function routeDepth(route: Route): number {
  if (route.name === 'profile' && route.params.part) return 2;
  return ROUTE_DEPTH[route.name];
}

export function directionBetween(from: Route | null, next: Route, viaPopstate = false): Direction {
  if (viaPopstate) return 'backward';
  if (!from) return 'fade';
  const before = routeDepth(from);
  const after = routeDepth(next);
  if (after > before) return 'forward';
  if (after < before) return 'backward';
  return 'fade';
}

const canTransition = () =>
  typeof document !== 'undefined' &&
  typeof document.startViewTransition === 'function' &&
  typeof CSS !== 'undefined' &&
  typeof CSS.supports === 'function' &&
  CSS.supports('selector(:active-view-transition-type(forward))') &&
  !document.documentElement.hasAttribute('data-still') &&
  !matchMedia('(prefers-reduced-motion: reduce)').matches;

const settleDom = () => new Promise<void>((resolve) => queueMicrotask(() => queueMicrotask(resolve)));

const POSITIONS = 'nemwer-positions';
let positions: Record<string, number> = {};
let key = '';
let turn = 0;

const write = () => {
  positions[key] = Math.round(scrollY);
  try {
    sessionStorage.setItem(POSITIONS, JSON.stringify(positions));
  } catch {
    // then going back starts at the top
  }
};

function arrive(next: View, url: URL, top: number | null, viaPopstate = false): void {
  const prev = view.value?.route ?? null;
  const dir = directionBetween(prev, next.route, viaPopstate);

  const updateDom = () => {
    batch(() => {
      view.value = next;
      place.value = decodeURIComponent(url.hash.slice(1));
      query.value = url.search;
      busy.value = false;
    });
    document.title = next.page.head(next.data, next.route.params).title;
  };

  const scrollAndFocus = () => {
    const goal = place.value && next.route.name !== 'lesson' ? document.getElementById(place.value) : null;
    if (top === null && goal) goal.scrollIntoView();
    else scrollTo(0, top ?? 0);
    // a screen reader starts to read the new page, unless somebody quick is in it already
    const main = document.querySelector<HTMLElement>('main');
    if (!main?.contains(document.activeElement)) main?.focus({ preventScroll: true });
  };

  if (!prev || !canTransition()) {
    updateDom();
    requestAnimationFrame(scrollAndFocus);
    return;
  }

  try {
    const vt = document.startViewTransition({
      update: async () => {
        updateDom();
        await settleDom();
        scrollAndFocus();
      },
      types: [dir],
    });
    vt.ready.catch(() => {});
    vt.finished.catch(() => {});
  } catch {
    updateDom();
    requestAnimationFrame(scrollAndFocus);
  }
}

export async function open(href: string, { replace = false } = {}): Promise<void> {
  const url = new URL(href, location.href);
  if (url.pathname === location.pathname && url.search === location.search && view.value) {
    if (url.hash !== location.hash) step(url.hash.slice(1), { replace });
    if (view.value.route.name !== 'lesson') document.getElementById(decodeURIComponent(url.hash.slice(1)))?.scrollIntoView();
    return;
  }
  const mine = ++turn;
  busy.value = true;
  try {
    const next = await prepare(url.pathname);
    if (mine !== turn) return; // somebody has gone elsewhere in the meantime
    write();
    if (!replace) key = String(Date.now());
    history[replace ? 'replaceState' : 'pushState']({ key }, '', url);
    arrive(next, url, null, false);
  } catch {
    location.assign(url); // a new version of the site is out, or there is no connection
  }
}

/** Moves on inside a page, such as from step to step in a lesson. */
export function step(name: string, { replace = false } = {}): void {
  const hash = name ? `#${name}` : location.pathname + location.search;
  if (!replace) {
    write();
    key = String(Date.now());
  }
  history[replace ? 'replaceState' : 'pushState']({ key }, '', hash);
  place.value = decodeURIComponent(name);
}

const inside = (link: HTMLAnchorElement) => link.origin === location.origin && !link.target && !link.hasAttribute('download') && !/\.\w+$/.test(link.pathname);
const linkOf = (event: Event) => (event.target as Element | null)?.closest?.('a[href]') as HTMLAnchorElement | null;

export function startRouter(): void {
  history.scrollRestoration = 'manual';
  try {
    positions = JSON.parse(sessionStorage.getItem(POSITIONS) ?? '{}');
  } catch {
    positions = {};
  }
  key = history.state?.key ?? String(Date.now());
  history.replaceState({ key }, '');
  batch(() => {
    place.value = decodeURIComponent(location.hash.slice(1));
    query.value = location.search;
  });
  const top = positions[key];
  if (top) scrollTo(0, top);
  addEventListener('pagehide', write);

  document.addEventListener('click', (event) => {
    const link = linkOf(event);
    if (!link || event.defaultPrevented || event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || !inside(link)) return;
    event.preventDefault();
    void open(link.href);
  });

  // a page is on its way before the finger is up again
  const soon = (event: Event) => {
    const link = linkOf(event);
    if (link && inside(link) && link.pathname !== location.pathname) prepare(link.pathname).catch(() => undefined);
  };
  document.addEventListener('pointerover', soon, { passive: true });
  document.addEventListener('focusin', soon);

  addEventListener('popstate', async (event) => {
    write();
    key = event.state?.key ?? String(Date.now());
    const top = positions[key] ?? 0;
    const url = new URL(location.href);
    const route = match(url.pathname);
    const now = view.value;
    if (now && url.search === query.value && now.route.name === route.name && JSON.stringify(now.route.params) === JSON.stringify(route.params)) {
      place.value = decodeURIComponent(url.hash.slice(1));
      requestAnimationFrame(() => scrollTo(0, top));
      return;
    }
    const mine = ++turn;
    try {
      const next = await prepare(url.pathname);
      if (mine === turn) arrive(next, url, top, true);
    } catch {
      location.reload();
    }
  });
}
