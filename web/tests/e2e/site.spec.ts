import { mkdirSync, readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { join } from 'node:path';
import { alex, CAT } from './example.ts';
import { expect, memory, onPhone, test } from './nemwer.ts';

const require = createRequire(import.meta.url);
const AXE_SOURCE = readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');

async function checkAccessibility(page: import('@playwright/test').Page) {
  await page.addScriptTag({ content: AXE_SOURCE });
  const result = await page.evaluate(async () => {
    const axe = (window as unknown as { axe: { run: (opts: object) => Promise<{ violations: { id: string; impact: string; help: string; nodes: { target: string[] }[] }[] }> } }).axe;
    return axe.run({ runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] } });
  });
  expect(
    result.violations.map((v) => `${v.id} (${v.impact}): ${v.help} -> ${v.nodes.map((n) => n.target.join(' ')).join(', ')}`),
  ).toEqual([]);
}

async function assertHeroControlsUncovered(page: import('@playwright/test').Page, label: string) {
  const selectors = ['.home-title', '.home-cta a >> nth=0', '.home-cta a >> nth=1', '.home-try-sources'];
  for (const selector of selectors) {
    const locator = page.locator(selector);
    await locator.scrollIntoViewIfNeeded();
    const box = await locator.boundingBox();
    expect(box, `${label}: missing box for ${selector}`).not.toBeNull();
    const cx = box!.x + box!.width / 2;
    const cy = box!.y + box!.height / 2;
    const hit = await page.evaluate(
      ({ x, y, sel }) => {
        const el = document.elementFromPoint(x, y);
        const index = sel.includes('>> nth=') ? Number(sel.split('>> nth=')[1]) : 0;
        const base = sel.split(' >> nth=')[0]!;
        const target = document.querySelectorAll(base)[index];
        return {
          ok: Boolean(el && target && (el === target || target.contains(el))),
          hitTag: el?.tagName ?? null,
          hitClass: el?.getAttribute('class') ?? null,
          coveredByScene: Boolean(el?.closest('.home-ring, .home-sun-disc, .home-scene')),
        };
      },
      { x: cx, y: cy, sel: selector },
    );
    expect(hit.coveredByScene, `${label}: ${selector} covered by ${hit.hitTag}.${hit.hitClass}`).toBe(false);
    expect(hit.ok, `${label}: ${selector} center hit ${hit.hitTag}.${hit.hitClass}`).toBe(true);
  }
}

test('home hero text and buttons stay uncovered and mobile sun sits below sources', async ({ page }) => {
  mkdirSync(join('build', 'e2e'), { recursive: true });
  if (onPhone()) {
    await page.goto('/', { waitUntil: 'networkidle' });
    await assertHeroControlsUncovered(page, 'phone 390x844');
    const sourcesBox = await page.locator('.home-try-sources').boundingBox();
    const sunBox = await page.locator('.home-sun-disc').boundingBox();
    expect(sourcesBox).not.toBeNull();
    expect(sunBox).not.toBeNull();
    expect(sunBox!.y, 'mobile sun disc must sit below .home-try-sources').toBeGreaterThan(sourcesBox!.y + sourcesBox!.height);
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.screenshot({ path: join('build', 'e2e', 'home-hero-phone.png') });
    return;
  }

  for (const size of [
    { width: 1280, height: 800, file: 'home-hero-desktop1280.png' },
    { width: 1440, height: 900, file: 'home-hero-desktop1440.png' },
  ]) {
    await page.setViewportSize({ width: size.width, height: size.height });
    await page.goto('/', { waitUntil: 'networkidle' });
    await assertHeroControlsUncovered(page, `desktop ${size.width}x${size.height}`);
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.screenshot({ path: join('build', 'e2e', size.file) });
  }
});

test('the home page promises the lessons that are there', async ({ page }) => {
  await page.goto('/', { waitUntil: 'networkidle' });
  const { subjects } = (await (await page.request.get('/data/shelf.json')).json()) as { subjects: { title: string; ready: number }[] };
  const begun = subjects.filter((one) => one.ready);
  const lessons = begun.reduce((sum, one) => sum + one.ready, 0);
  await expect(page.locator('.home-intro .lead')).toContainText(`The first ${lessons} are ready.`);
  await expect(page.locator('.home-subject')).toHaveCount(subjects.length);
  for (const one of begun) await expect(page.locator('.home-subject', { hasText: one.title })).toContainText(`${one.ready} lesson`);
  await expect(page.locator('.home-subject.later')).toHaveCount(subjects.length - begun.length);
  await expect(page.getByText(`of ${subjects.length} subjects have lessons so far. The others are being written.`)).toBeVisible();
});

test('search engines get every page with something to learn or to read, or nothing at all', async ({ page }) => {
  const hidden = (html: string) => html.includes('<meta name="robots" content="noindex" />');
  const read = async (path: string) => (await page.request.get(path)).text();
  // the pages that belong to one person, and a subject that has no lesson yet
  const { subjects } = JSON.parse(await read('/data/shelf.json')) as { subjects: { id: string; ready: number }[] };
  const plans = subjects.filter((one) => !one.ready).map((one) => `/subjects/${one.id}`);
  for (const path of ['/today', '/review', '/profile', '/settings', ...plans]) expect(hidden(await read(path)), path).toBe(true);

  const robots = await read('/robots.txt');
  if (robots.includes('Disallow: /')) {
    expect(hidden(await read('/'))).toBe(true);
    return;
  }
  expect(robots).toContain('Sitemap: https://nemwer.com/sitemap.xml');
  const listed = [...(await read('/sitemap.xml')).matchAll(/<loc>https:\/\/nemwer\.com(.*?)<\/loc>/g)].map(([, path]) => path!);
  expect(listed).toEqual(expect.arrayContaining(['/', '/subjects', `/learn/${CAT}`]));
  for (const path of listed) {
    const answer = await page.request.get(path);
    expect(answer.status(), path).toBe(200);
    const html = await answer.text();
    expect(hidden(html), path).toBe(false);
    expect(html, path).toContain(`<link rel="canonical" href="https://nemwer.com${path}" />`);
  }
});

test('home page interactive demos work end to end', async ({ page }) => {
  await page.goto('/', { waitUntil: 'networkidle' });
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Real knowledge, free for everyone');

  // Lower the sun to the horizon and answer the Rayleigh scattering question
  await page.locator('#home-sun').fill('30');
  await expect(page.getByText('Where did the blue go?')).toBeVisible();
  await page.getByRole('button', { name: 'Air scattered it in other directions' }).click();
  await expect(page.getByText('Right.')).toBeVisible();

  // Shut and open the box
  await page.getByRole('button', { name: 'Shut the box for an hour' }).click();
  await expect(page.getByRole('button', { name: 'Open the box' })).toBeVisible();

  // Switch source citations
  await page.getByRole('button', { name: 'Source 2' }).click();
  await expect(page.getByText('What does it take to solve the measurement problem?')).toBeVisible();

  // Slide the 8 ideas to polish the cat
  await page.locator('#home-ideas').fill('8');
  await expect(page.getByText('All 8 ideas.')).toBeVisible();
});

test('profile shows progress, hints, saved items, notes, undo, and animals', async ({ page, open }) => {
  await open('/profile', alex());
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Alex');

  if (onPhone()) {
    await page.getByRole('link', { name: /^Progress/ }).click();
    await expect(page).toHaveURL(/\/profile\/progress$/);
  }
  await expect(page.getByText('of your reviews were right')).toBeVisible();
  await expect(page.getByText('By subject')).toBeVisible();

  if (onPhone()) {
    await page.getByRole('link', { name: 'Your profile' }).click();
    await page.getByRole('link', { name: /^Hints/ }).click();
    await expect(page).toHaveURL(/\/profile\/hints$/);
  }
  await expect(page.getByRole('link', { name: 'Practise the difference, 1 minute' })).toHaveAttribute('href', /\/review\?apart=/);

  if (onPhone()) {
    await page.getByRole('link', { name: 'Your profile' }).click();
    await page.getByRole('link', { name: /^Saved/ }).click();
    await expect(page).toHaveURL(/\/profile\/saved$/);
  }
  await page.getByRole('button', { name: 'Formulas', exact: true }).click();
  await expect(page.locator('.saved-open', { hasText: 'The square rule' })).toBeVisible();
  await page.getByRole('button', { name: 'All', exact: true }).click();

  // Open a saved item, edit its note, and remove + undo
  await page.locator('.saved-open', { hasText: 'The square rule' }).click();
  await page.getByLabel('Your note').fill('Remember to square the amplitude.');
  await page.getByRole('button', { name: 'Remove from saved' }).click();
  await expect(page.getByText('Removed: The square rule')).toBeVisible();
  await page.getByRole('button', { name: 'Undo' }).click();
  await expect(page.locator('.saved-open', { hasText: 'The square rule' })).toBeVisible();
  const saved = await memory(page);
  expect(saved.kept.find((item: { words: string }) => item.words === 'The square rule')?.note).toBe('Remember to square the amplitude.');

  // Open animals collection and inspect the cat
  await open('/profile/animals', alex());
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Your animals');
  await page.getByRole('button', { name: /Cat/ }).click();
  await expect(page.getByRole('link', { name: 'Open the chapter' })).toBeVisible();
});

test('settings updates goal, look, text size, switches, and confirms before deleting data', async ({ page, open }) => {
  await open('/settings', alex());
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Settings');

  await page.getByRole('button', { name: 'More ideas' }).click();
  expect((await memory(page)).settings.goal).toBe(4);

  await page.getByRole('button', { name: 'Light', exact: true }).click();
  await expect(page.locator('html')).toHaveAttribute('data-look', 'light');
  await page.getByRole('button', { name: 'Dark', exact: true }).click();

  await page.locator('#set-size').fill('22');
  expect((await memory(page)).settings.size).toBe(22);

  await page.getByLabel(/Less movement/).click();
  await expect(page.locator('html')).toHaveAttribute('data-still', '');

  // Confirm delete dialog keeps safe button focused and requires confirmation
  await page.getByRole('button', { name: 'Delete it all' }).click();
  await expect(page.getByRole('heading', { name: 'Delete everything stored here?' })).toBeVisible();
  await page.getByRole('button', { name: 'Keep my data' }).click();
  expect(Object.keys((await memory(page)).lessons).length).toBeGreaterThan(0);

  await page.getByRole('button', { name: 'Delete it all' }).click();
  await page.getByRole('button', { name: 'Yes, delete it all' }).click();
  await expect(page.getByText('Everything stored in this browser has been deleted.')).toBeVisible();
  expect(await page.evaluate(() => localStorage.getItem('nemwer'))).toBeNull();
});

test('small pages render real content and 404 search works', async ({ page, open }) => {
  await page.goto('/sources', { waitUntil: 'networkidle' });
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Sources');
  await expect(page.getByRole('link', { name: 'The cat in the box' }).first()).toBeVisible();

  await page.goto('/licences', { waitUntil: 'networkidle' });
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Licences');
  await expect(page.getByText('MIT + No Capture License (MITNC-1.1)')).toBeVisible();

  await page.goto('/privacy', { waitUntil: 'networkidle' });
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Privacy');
  await expect(page.getByText('Nothing you learn leaves your device.')).toBeVisible();
  const contact = page.getByRole('link', { name: 'contact@mariokade.com' });
  await expect(contact).toBeVisible();
  await expect(contact).toHaveAttribute('href', 'mailto:contact@mariokade.com');
  await expect(page.locator('footer').getByRole('link', { name: 'Support Nemwer' })).toHaveAttribute('href', '/support');

  expect((await page.request.get('/does-not-exist')).status()).toBe(404);
  await open('/does-not-exist');
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('There is nothing at this address');
  await page.locator('#lost-search').fill('quantum');
  await expect(page.getByText(/result/)).toBeVisible();
});

test('support page shows plain donation links and interactive gift slider', async ({ page }) => {
  await page.goto('/support', { waitUntil: 'networkidle' });
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Nemwer is free. Help it stay that way.');

  const kofi = page.getByRole('link', { name: /Give on Ko-fi/ });
  await expect(kofi).toBeVisible();
  await expect(kofi).toHaveAttribute('href', 'https://ko-fi.com/mariokade');
  await expect(kofi).toHaveAttribute('target', '_blank');
  await expect(kofi).toHaveAttribute('rel', 'noopener');

  const paypal = page.getByRole('link', { name: /Give with PayPal/ });
  await expect(paypal).toBeVisible();
  await expect(paypal).toHaveAttribute('href', 'https://www.paypal.com/donate/?hosted_button_id=WET87U6YLULZG');
  await expect(paypal).toHaveAttribute('target', '_blank');
  await expect(paypal).toHaveAttribute('rel', 'noopener');

  // Never embed Ko-fi scripts or PayPal tracking pixels
  await expect(page.locator('script[src*="ko-fi"], img[src*="paypal"]')).toHaveCount(0);

  // Interactive gift slider updates dollar label and lesson estimate
  await expect(page.getByText('Try it: a gift of 5 US dollars')).toBeVisible();
  await expect(page.getByText('16,700 lessons')).toBeVisible();
  await page.locator('#support-gift').fill('1');
  await expect(page.getByText('Try it: a gift of 1 US dollar')).toBeVisible();
  await expect(page.getByText('3,300 lessons')).toBeVisible();
  await page.locator('#support-gift').fill('10');
  await expect(page.getByText('Try it: a gift of 10 US dollars')).toBeVisible();
  await expect(page.getByText('33,300 lessons')).toBeVisible();
});

test('3D box viewer loads cleanly under the page security policy', async ({ page }) => {
  await page.goto(`/learn/${CAT}`, { waitUntil: 'networkidle' });
  test.skip(!(await page.evaluate(() => Boolean(document.createElement('canvas').getContext('webgl2')))), 'this browser has no 3D on this computer, as Firefox on GitHub');
  const picture = await page.locator('.box').boundingBox();
  await page.getByRole('button', { name: 'Turn it in 3D' }).click();
  await expect(page.getByRole('button', { name: 'Show the picture' })).toBeVisible({ timeout: 25_000 });
  await expect(page.locator('model-viewer')).toBeVisible();
  // the figure stands exactly where its picture was, and nothing on the page jumps
  expect(await page.locator('model-viewer').boundingBox()).toEqual(picture);
  const [hint, buttons] = await Promise.all([page.getByText('Drag it to turn it').boundingBox(), page.locator('.box-actions').boundingBox()]);
  expect(hint!.y + hint!.height <= buttons!.y || buttons!.y + buttons!.height <= hint!.y, 'the buttons lie on the words under the figure').toBe(true);
  // the lid follows the button in 3D too
  const moment = () => page.locator('model-viewer').evaluate((one) => (one as HTMLElement & { currentTime: number }).currentTime);
  expect(await moment()).toBe(0);
  await page.getByRole('button', { name: 'Shut the box for an hour' }).click();
  await expect.poll(moment, { timeout: 25_000 }).toBeCloseTo(2.1);
  await page.getByRole('button', { name: 'Open the box' }).click();
  await expect.poll(async () => ['0.0', '5.2'].includes((await moment()).toFixed(1)), { timeout: 25_000 }).toBe(true); // awake or asleep
  await page.getByRole('button', { name: 'Show the picture' }).click();
  await expect(page.getByRole('button', { name: 'Shut the box for an hour' })).toBeVisible();
  await expect(page.locator('model-viewer'), 'it is kept for the next time').toHaveCount(1);
});

test('the dots under a term with two words have no gap', async ({ page }) => {
  await page.goto(`/learn/${CAT}`, { waitUntil: 'networkidle' });
  const term = page.locator('.term', { hasText: 'thought experiment' }).first();
  await expect(term).toBeVisible();
  expect(await term.evaluate((one) => getComputedStyle(one).textDecorationSkipInk)).toBe('none');
});

test('narrow desktop header at 760px keeps today counter on one line with no overflow', async ({ page }) => {
  test.skip(onPhone());
  await page.setViewportSize({ width: 760, height: 900 });
  await page.goto('/today', { waitUntil: 'networkidle' });
  const box = await page.locator('.header-day').boundingBox();
  expect(box).not.toBeNull();
  expect(box!.height).toBeLessThanOrEqual(52);
});

const AUDIT_PATHS = [
  '/today',
  '/subjects',
  '/subjects/quantum-mechanics',
  '/subjects/astrophysics/universe-in-equations', // with tools of other scientists
  `/learn/${CAT}`,
  `/learn/${CAT}/sources`,
  '/review',
  '/profile',
  '/profile/progress',
  '/profile/hints',
  '/profile/saved',
  '/profile/animals',
  '/settings',
  '/sources',
  '/licences',
  '/privacy',
  '/support',
];

test.describe('axe-core accessibility audit', () => {
  test.use({ bypassCSP: true });

  for (const look of ['dark', 'light'] as const) {
    test(`passes axe-core WCAG 2.1 AA checks on home and every app page in ${look} look`, async ({ page, open }) => {
      test.setTimeout(60_000);
      // Audit Home as a first-time visitor (returning learners redirect from / to /today)
      await page.addInitScript((chosen) => {
        localStorage.setItem('nemwer', JSON.stringify({ app: 'nemwer', version: 1, state: { settings: { name: '', goal: 3, look: chosen, size: 19, aloud: false, still: false }, lessons: {}, concepts: {}, cards: {}, hints: [], mixups: {}, kept: [], days: {} } }));
      }, look);
      await page.goto('/', { waitUntil: 'networkidle' });
      await checkAccessibility(page);
      expect(await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth), `/ (${look}) overflow`).toBe(0);

      // Audit all learner and site pages with Alex's saved progress
      const state = alex();
      state.settings.look = look;
      await open('/today', state);
      await checkAccessibility(page);
      for (const path of [...AUDIT_PATHS.slice(1), '/does-not-exist']) {
        await page.evaluate((href) => {
          const link = Object.assign(document.createElement('a'), { href });
          document.body.append(link);
          link.click();
          link.remove();
        }, path);
        await page.waitForURL(`**${path}`);
        await page.waitForLoadState('networkidle');
        await checkAccessibility(page);
        expect(await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth), `${path} (${look}) overflow`).toBe(0);
      }
    });
  }
});

test('a chapter leads to the tools of other scientists that show its ideas, and credits them', async ({ page }) => {
  await page.goto('/subjects/mathematics/curved-surfaces', { waitUntil: 'networkidle' });
  const tools = page.locator('.map-tools');
  await expect(tools.getByRole('heading', { name: 'Try it yourself' })).toBeVisible();
  const link = tools.getByRole('link', { name: 'Minimal surfaces' });
  await expect(link).toHaveAttribute('href', 'https://samwhittington.github.io/topological-space/#/minimal');
  await expect(link).toHaveAttribute('target', '_blank');
  await expect(tools).toContainText('Topological Space by Sam Whittington, AGPL-3.0');

  await page.goto('/subjects/quantum-mechanics/first-look', { waitUntil: 'networkidle' });
  await expect(page.locator('.map-tools')).toHaveCount(0);
});
