import { CAT } from './example.ts';
import { expect, memory, test } from './nemwer.ts';

/** For tests that play a whole lesson. They take 20 to 30 seconds on GitHub, as much as a test normally gets. */
const LONG = 90_000;
const ORDER = ['The detector clicks', 'The hammer falls', 'The flask breaks', 'Sleepy fumes fill the box', 'The cat falls asleep'];

async function solveAll(page: import('@playwright/test').Page, { wrong = false, known = false, skipMeet = false } = {}) {
  const press = (name: string) => page.getByRole('button', { name, exact: true }).click();
  const forward = () => page.locator('.step-foot .main').click();
  const checkWrong = async () => {
    await press('Check');
    await expect(page.locator('.answer-title')).toHaveText('Not quite');
    await press('Try again');
  };
  const checkRight = async () => {
    await press('Check');
    await expect(page.locator('.answer-title')).toHaveText('Right');
    await forward();
  };

  // 1. meet-the-cat (plain step with the box)
  if (!known && !skipMeet) {
    await page.getByRole('button', { name: /Shut the box/ }).click();
    await expect(page.getByRole('button', { name: 'Open the box' })).toBeVisible();
    await forward();
  }

  // 2. one-atom (order)
  if (wrong) {
    for (const text of [ORDER[1]!, ORDER[0]!, ...ORDER.slice(2)]) await page.locator('.tiles .tile', { hasText: text }).click();
    await checkWrong();
  }
  for (const text of ORDER) await page.locator('.tiles .tile', { hasText: text }).click();
  await checkRight();

  // 3. spinning-coin (plain step)
  if (!known) await forward();

  // 4. superposition (fill)
  if (wrong) {
    for (const text of ['combines', 'both', 'one']) await page.locator('.tiles .tile', { hasText: text }).click();
    await checkWrong();
    await page.locator('.tiles .tile', { hasText: 'number' }).click();
  } else {
    for (const text of ['combines', 'number', 'one']) await page.locator('.tiles .tile', { hasText: text }).click();
  }
  await checkRight();

  // 5. square-rule (number)
  if (wrong) {
    await page.locator('.field').fill('60');
    await checkWrong();
  }
  await page.locator('.field').fill('36');
  await checkRight();

  // 6. waiting (explore + hint)
  if (wrong) {
    await checkWrong();
    await press('Hint');
    await expect(page.locator('.hints')).toBeVisible();
  }
  await page.locator('.slider input').fill('2');
  await checkRight();

  // 7. halving (formula)
  if (wrong) {
    await page.locator('.field').fill('1/(2*t)');
    await checkWrong();
  }
  await page.locator('.field').fill('2^(-t)');
  await checkRight();

  // 8. only-hidden (choice)
  if (wrong) {
    await page.locator('.option').filter({ hasText: 'Tails every' }).click();
    await checkWrong();
  }
  await page.locator('.option').filter({ hasText: 'Heads half' }).click();
  await checkRight();

  // 9. blurred-cat (predict)
  const way = (row: number, which: number) => page.locator('.row').nth(row).locator('.arrow').nth(which).click();
  if (wrong) {
    await way(0, 2);
    await way(1, 2);
    await way(2, 0);
    await checkWrong();
    await way(1, 1);
  } else {
    await way(0, 2);
    await way(1, 1);
    await way(2, 0);
  }
  await checkRight();

  // 10. still-open (sort)
  const sort = async (right: boolean) => {
    for (let i = 0; i < 9; i++) {
      const groups = page.locator('.groups .button');
      if (!(await groups.count())) break;
      const words = await page.locator('.card-words').innerText();
      const open = /only one|limit/.test(words);
      await groups.nth(open === right ? 1 : 0).click();
    }
  };
  if (wrong) {
    await sort(false);
    await checkWrong();
  }
  await sort(true);
  await checkRight();

  // 11. find-the-slip (challenge step, skipped in ?known)
  if (!known) {
    if (wrong) {
      await page.locator('.option').nth(1).click();
      await checkWrong();
    }
    await page.locator('.option').nth(2).click();
    await checkRight();
  }
}

test('plays the whole cat lesson with wrong and right answers, hints and saving', async ({ page }) => {
  test.setTimeout(LONG);
  await page.goto(`/learn/${CAT}`, { waitUntil: 'networkidle' });
  await page.getByRole('button', { name: /Shut the box/ }).click();
  await expect(page.getByRole('button', { name: 'Open the box' })).toBeVisible();
  await page.getByRole('button', { name: 'Save this picture' }).click();
  await expect(page.getByText('Saved in')).toBeVisible();
  await page.locator('.step-foot .main').click();

  await solveAll(page, { wrong: true, skipMeet: true });

  await expect(page.getByRole('heading', { level: 1 })).toContainText('One more idea is yours');
  const saved = await memory(page);
  expect(saved.lessons[CAT].done).toEqual(expect.any(Number));
  expect(saved.hints.length).toBeGreaterThan(0);
  expect(saved.kept.length).toBe(1);
});

test('after a wrong answer somebody quick can type at once, even when the device is slow', async ({ page }) => {
  await page.addInitScript(() => {
    const own = window.requestAnimationFrame.bind(window);
    window.requestAnimationFrame = (work) => own(() => setTimeout(() => work(performance.now()), 150));
  });
  await page.goto(`/learn/${CAT}#square-rule`, { waitUntil: 'networkidle' });
  const field = page.locator('.field');
  await field.fill('60');
  await page.getByRole('button', { name: 'Check', exact: true }).click();
  await page.getByRole('button', { name: 'Try again' }).click();
  await field.click();
  await field.press('ControlOrMeta+a');
  await field.pressSequentially('36', { delay: 120 });
  await expect(field).toHaveValue('36');
  await page.getByRole('button', { name: 'Check', exact: true }).click();
  await expect(page.locator('.answer-title')).toHaveText('Right');
});

test('picks up a lesson where somebody left off', async ({ page }) => {
  await page.goto(`/learn/${CAT}`, { waitUntil: 'networkidle' });
  await page.locator('.step-foot .main').click();
  await expect(page).toHaveURL(/#one-atom$/);

  await page.goto(`/learn/${CAT}`, { waitUntil: 'networkidle' });
  await expect(page).toHaveURL(/#one-atom$/);
  await expect(page.getByText('You left off here')).toBeVisible();
});

test('I already know this passes when every question is answered right on the first try', async ({ page }) => {
  await page.goto(`/learn/${CAT}?known`, { waitUntil: 'networkidle' });
  await solveAll(page, { wrong: false, known: true });
  await expect(page.getByRole('heading', { level: 1 })).toContainText('You knew it already');
  const saved = await memory(page);
  expect(saved.lessons[CAT].done).toEqual(expect.any(Number));
});

test('I already know this offers the lesson when a question is missed', async ({ page }) => {
  test.setTimeout(LONG);
  await page.goto(`/learn/${CAT}?known`, { waitUntil: 'networkidle' });
  await solveAll(page, { wrong: true, known: true });
  await expect(page.getByRole('heading', { level: 1 })).toContainText('Some of it is still new to you');
  await expect(page.getByRole('button', { name: 'Start the lesson' })).toBeVisible();
});
