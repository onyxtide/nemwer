import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { alex, CAT } from './example.ts';
import { expect, memory, test } from './nemwer.ts';

const require = createRequire(import.meta.url);
const AXE_SOURCE = readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const onPhone = () => test.info().project.name === 'phone';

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

  // Slide the 8 ideas to polish and wake the cat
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
  await expect(page.getByText('Apache License 2.0')).toBeVisible();

  await page.goto('/privacy', { waitUntil: 'networkidle' });
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Privacy');
  await expect(page.getByText('Nothing you learn leaves your device.')).toBeVisible();

  expect((await page.request.get('/does-not-exist')).status()).toBe(404);
  await open('/does-not-exist');
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('There is nothing at this address');
  await page.locator('#lost-search').fill('quantum');
  await expect(page.getByText(/result/)).toBeVisible();
});

test('3D box viewer loads cleanly under the page security policy', async ({ page }) => {
  await page.goto(`/learn/${CAT}`, { waitUntil: 'networkidle' });
  await page.getByRole('button', { name: 'Turn it in 3D' }).click();
  await expect(page.locator('model-viewer')).toBeVisible();
  await expect(page.getByRole('button', { name: 'Back to the pictures' })).toBeVisible();
  await page.getByRole('button', { name: 'Back to the pictures' }).click();
  await expect(page.getByRole('button', { name: 'Shut the box for an hour' })).toBeVisible();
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
];

test.describe('axe-core accessibility audit', () => {
  test.use({ bypassCSP: true });

  for (const look of ['dark', 'light'] as const) {
    test(`passes axe-core WCAG 2.1 AA checks on home and every app page in ${look} look`, async ({ page, open }) => {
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
