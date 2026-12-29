/** What can go wrong, and what has to work without a mouse. */
import type { Locator, Page } from '@playwright/test';
import { CAT, EVENING, learner } from './example.ts';
import { expect, memory, onPhone, test } from './nemwer.ts';

/** Goes to it with the tab key, as somebody without a mouse does, or back with shift and tab. The focus has to be visible there. */
async function reach(page: Page, goal: Locator) {
  await expect(goal).toBeVisible();
  for (let n = 0; n < 60; n++) {
    if (await goal.evaluate((one) => one === document.activeElement)) {
      const seen = await goal.evaluate((one) => {
        const around = [one, one.closest('label, .option, .arrow, .slider')].filter((it): it is Element => it !== null);
        return one.matches(':focus-visible') && around.some((it) => getComputedStyle(it).outlineStyle !== 'none' || getComputedStyle(it).boxShadow !== 'none');
      });
      expect(seen, 'the focus can be seen').toBe(true);
      return;
    }
    const back = await goal.evaluate((one) => document.activeElement !== document.body && Boolean(one.compareDocumentPosition(document.activeElement!) & Node.DOCUMENT_POSITION_FOLLOWING));
    await page.keyboard.press(back ? 'Shift+Tab' : 'Tab');
  }
  throw new Error(`The tab key never reaches ${goal}`);
}

test('the cat lesson can be played with the keyboard alone', async ({ page }) => {
  test.skip(onPhone());
  test.setTimeout(90_000);
  const press = async (goal: Locator, key = 'Enter') => {
    await reach(page, goal);
    await page.keyboard.press(key);
  };
  const button = (name: string | RegExp) => page.getByRole('button', { name, exact: typeof name === 'string' });
  const forward = () => press(page.locator('.step-foot .main'));
  const check = async () => {
    await press(button('Check'));
    await expect(page.locator('.answer-title')).toHaveText('Right');
    await forward();
  };
  const tiles = async (words: string[]) => {
    for (const text of words) {
      await press(page.locator('.tiles .tile', { hasText: text }));
      await expect(page.locator('.tiles .tile:focus, .step-foot .main:focus'), 'the focus goes on to the next tile, or to the button below').toHaveCount(1);
    }
  };

  await page.goto(`/learn/${CAT}`, { waitUntil: 'networkidle' });
  await press(button(/Shut the box/));
  await expect(button('Open the box')).toBeVisible();
  await forward();
  await tiles(['The detector clicks', 'The hammer falls', 'The flask breaks', 'Sleepy fumes fill the box', 'The cat falls asleep']);
  await check();
  await forward();
  await tiles(['combines', 'number', 'one']);
  await check();
  await reach(page, page.locator('.field'));
  await page.keyboard.type('36');
  await check();
  const slider = page.locator('.slider input');
  await reach(page, slider);
  for (let n = 0; n < 40 && Number(await slider.inputValue()) !== 2; n++) await page.keyboard.press(Number(await slider.inputValue()) < 2 ? 'ArrowRight' : 'ArrowLeft');
  await check();
  await reach(page, page.locator('.field'));
  await page.keyboard.type('2^(-t)');
  await check();
  await choose(page, page.locator('.option').filter({ hasText: 'Heads half' }).locator('input'));
  await check();
  for (const [row, way] of [2, 1, 0].entries()) await choose(page, page.locator('.row').nth(row).locator('.arrow input').nth(way));
  await check();
  for (let n = 0; n < 9; n++) {
    const groups = page.locator('.groups .button');
    if (!(await groups.count())) break;
    await press(groups.nth(/only one|limit/.test(await page.locator('.card-words').innerText()) ? 1 : 0));
  }
  await check();
  await choose(page, page.locator('.option input').nth(2));
  await check();
  await expect(page.getByRole('heading', { level: 1 })).toContainText('One more idea is yours');
});

/** In a group of circles, tab goes to the group and the arrow keys go through it. */
async function choose(page: Page, goal: Locator) {
  const group = await goal.getAttribute('name');
  for (let n = 0; n < 60 && !(await page.evaluate((name) => (document.activeElement as HTMLInputElement)?.name === name, group)); n++) await page.keyboard.press('Tab');
  await page.keyboard.press('Space');
  for (let n = 0; n < 8 && !(await goal.isChecked()); n++) await page.keyboard.press('ArrowDown');
  await expect(goal).toBeChecked();
}

test('an explanation closes with the Escape key and gives the focus back', async ({ page }) => {
  test.skip(onPhone());
  await page.goto(`/learn/${CAT}`, { waitUntil: 'networkidle' });
  const term = page.locator('.term', { hasText: 'thought experiment' }).first();
  await reach(page, term);
  await page.keyboard.press('Enter');
  await expect(page.getByRole('dialog')).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(page.getByRole('dialog')).toHaveCount(0);
  await expect(term).toBeFocused();
});

test('a browser that cannot draw in 3D shows the pictures, offers no more than that, and loads nothing in vain', async ({ page }) => {
  await page.addInitScript(() => {
    const own = HTMLCanvasElement.prototype.getContext;
    HTMLCanvasElement.prototype.getContext = function (this: HTMLCanvasElement, kind: string, ...more: unknown[]) {
      return kind.startsWith('webgl') ? null : own.call(this, kind as '2d', ...(more as []));
    } as typeof own;
  });
  const asked: string[] = [];
  page.on('request', (request) => asked.push(request.url()));
  await page.goto(`/learn/${CAT}`, { waitUntil: 'networkidle' });
  await expect(page.getByRole('button', { name: 'Turn it in 3D' })).toHaveCount(0);
  await page.getByRole('button', { name: /Shut the box/ }).click();
  await expect(page.getByRole('img', { name: /The closed box/ })).toBeVisible();
  expect(asked.filter((address) => /model-viewer|\.glb/.test(address))).toEqual([]);

  // On the home page nothing is loaded early, so the button is there until somebody asks.
  await page.goto('/', { waitUntil: 'networkidle' });
  await page.getByRole('button', { name: 'Turn it in 3D' }).click();
  await expect(page.getByText('This browser can’t show figures in 3D')).toBeVisible();
  await expect(page.getByRole('button', { name: 'Turn it in 3D' })).toHaveCount(0);
});

test('a full storage stops nobody, and says so at the end', async ({ page }) => {
  await page.addInitScript(() => {
    Storage.prototype.setItem = () => {
      throw new DOMException('full', 'QuotaExceededError');
    };
  });
  const said = page.getByText('This browser does not let Nemwer save your progress');
  await page.goto(`/learn/${CAT}#find-the-slip`, { waitUntil: 'networkidle' });
  await page.locator('.option').nth(2).click();
  await page.getByRole('button', { name: 'Check', exact: true }).click();
  await page.locator('.step-foot .main').click();
  await expect(page.locator('.done')).toBeVisible();
  await expect(said).toBeVisible();
});

test('when the file of a page does not arrive, the whole page is loaded instead', async ({ page }) => {
  await page.goto('/subjects', { waitUntil: 'networkidle' });
  await page.route('**/data/subjects/**', (route) => route.fulfill({ contentType: 'application/json', body: '{"id": "quan' })); // the line broke
  const whole = page.waitForRequest((request) => request.isNavigationRequest() && request.url().endsWith('/subjects/quantum-mechanics'));
  await page.locator('a[href="/subjects/quantum-mechanics"]').first().click();
  await whole;
  await page.waitForLoadState('networkidle');
  await expect(page.getByRole('heading', { level: 1, name: 'Quantum mechanics' })).toBeVisible();
});

test('a round has at most twenty cards, and the rest waits', async ({ page, open }) => {
  test.setTimeout(90_000); // twenty cards take almost half a minute
  const titles = ['The cat in the box', 'Electrons make waves', 'Vectors', 'Slopes', 'Cell membranes', 'Light comes in packets', 'How leaves catch light', 'Atoms and elements'];
  await open('/review', learner(titles.map((title) => [title, 0, 3])));
  if (onPhone()) await page.getByRole('button', { name: /Lift them, 20 cards/ }).click();
  await expect(page.getByText('Card 1 of 20')).toBeVisible();
  for (let n = 1; n <= 20; n++) {
    await expect(page.getByText(`Card ${n} of 20`)).toBeVisible();
    await page.getByRole('button', { name: 'Show the answer' }).click();
    await page.keyboard.press('3');
  }
  const { cards } = await memory(page);
  expect(Object.values(cards).filter(({ due }: any) => due < EVENING)).toHaveLength(4);
});
