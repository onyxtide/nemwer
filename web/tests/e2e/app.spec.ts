/** The build for Android: the same pages, at home on a phone. */
import { CAT } from './example.ts';
import { expect, memory, test } from './nemwer.ts';

test('opens at today, and goes on from there without a network', async ({ page, baseURL }) => {
  const outside: string[] = [];
  page.on('request', (request) => {
    const url = request.url();
    if (!url.startsWith(baseURL!) && !/^(blob|data):/.test(url)) outside.push(url);
  });
  await page.goto('/', { waitUntil: 'networkidle' });
  await expect(page.locator('main')).toHaveClass('page-today');
  await page.getByRole('link', { name: 'Subjects', exact: true }).last().click();
  await page.locator('a[href="/subjects/quantum-mechanics"]').first().click();
  await expect(page.getByRole('heading', { level: 1, name: 'Quantum mechanics' })).toBeVisible();
  expect(outside).toEqual([]);
});

test('an address in the middle of the app works by itself, and progress is kept', async ({ page }) => {
  await page.goto(`/learn/${CAT}`, { waitUntil: 'networkidle' });
  await page.getByRole('button', { name: /Shut the box/ }).click();
  await page.locator('.step-foot .main').click();
  await expect(page).toHaveURL(/#one-atom$/);
  await page.reload({ waitUntil: 'networkidle' });
  await expect(page).toHaveURL(/#one-atom$/);
  expect((await memory(page)).lessons[CAT].started).toEqual(expect.any(Number));
});

test('nothing leads to donations or to the code, because the store does not allow it', async ({ page }) => {
  for (const path of ['/today', '/subjects', '/review', '/profile', '/settings', '/sources', '/licences', '/privacy', '/support', `/learn/${CAT}/sources`]) {
    await page.goto(path, { waitUntil: 'networkidle' });
    const links = await page.locator('a[href]').evaluateAll((all) => all.map((one) => (one as HTMLAnchorElement).href));
    expect(links.filter((link) => /ko-fi|paypal|\/support$|github\.com\/onyxtide/.test(link)), path).toEqual([]);
  }
});
