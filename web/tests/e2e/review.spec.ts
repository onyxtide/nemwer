import { alex, EVENING, learner } from './example.ts';
import { expect, memory, onPhone, test } from './nemwer.ts';

const DAY = 86_400_000;

test('a round lifts the ideas that are sinking', async ({ page, open }) => {
  await open('/review', alex());
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Three ideas are sinking');
  if (onPhone()) await page.getByRole('button', { name: 'Lift them, 5 cards' }).click();
  for (const [n, ask] of ['Why did Schrödinger', 'Electrons go through', 'An arrow goes', 'What is a superposition?', 'A state has the amplitude'].entries()) {
    await expect(page.getByText(`Card ${n + 1} of 5`)).toBeVisible();
    await expect(page.getByRole('heading', { level: 2 })).toContainText(ask);
    await page.getByRole('button', { name: 'Show the answer' }).click();
    await page.keyboard.press('3');
  }
  await expect(page.getByRole('link', { name: 'Back to today' })).toBeVisible();
  await expect(page.getByRole('heading', { name: onPhone() ? 'Three suns are back up' : 'Every sun is up again' })).toBeVisible();
  const { cards, days } = await memory(page);
  expect(Object.values(cards).filter(({ due }: any) => due < EVENING + DAY / 2)).toEqual([]);
  expect((Object.values(days) as any[]).some(({ reviews }) => reviews === 17)).toBe(true);
});

test('the last grade can be taken back', async ({ page, open }) => {
  await open('/review', alex());
  if (onPhone()) await page.getByRole('button', { name: 'Lift them, 5 cards' }).click();
  const before = (await memory(page)).cards;
  await page.getByRole('button', { name: 'Show the answer' }).click();
  await page.getByRole('button', { name: /^Easy/ }).click();
  await expect(page.getByText('Card 2 of 5')).toBeVisible();
  await page.getByRole('button', { name: 'Undo' }).click();
  await expect(page.getByText('Card 1 of 5')).toBeVisible();
  await expect(page.getByRole('button', { name: /^Good/ })).toBeVisible();
  expect((await memory(page)).cards).toEqual(before);
  await expect(page.getByRole('button', { name: 'Undo' })).toHaveCount(0);
});

for (const time of ['18:30', '23:55']) {
  test(`a forgotten card is not up yet, at ${time}`, async ({ page, open }) => {
    const now = new Date(`2026-12-23T${time}:00`).getTime();
    await open('/review', learner([['Vectors', 0, 1], ['Slopes', 3, 1]], now), now);
    if (onPhone()) await page.getByRole('button', { name: 'Lift it, 1 card' }).click();
    await page.getByRole('button', { name: 'Show the answer' }).click();
    await page.getByRole('button', { name: /^Forgot/ }).click();
    await expect(page.getByText('One card comes back in 10 minutes.')).toBeVisible();
    await expect(page.getByRole('heading', { name: onPhone() ? 'Not up yet' : 'One idea is sinking' })).toBeVisible();
  });
}

test('two ideas that somebody takes for each other can be told apart', async ({ page, open }) => {
  const state = alex();
  state.mixups = { 'mathematics/idea-slopes|mathematics/idea-vectors': { ideas: ['mathematics/idea-slopes', 'mathematics/idea-vectors'], times: 2, at: EVENING } };
  await open('/review?apart=mathematics/idea-slopes&apart=mathematics/idea-vectors', state);
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Two ideas, side by side');
  if (onPhone()) await page.getByRole('button', { name: 'Tell them apart, 3 cards' }).click();
  for (let n = 1; n <= 3; n++) {
    await expect(page.getByText(`Card ${n} of 3`)).toBeVisible();
    await page.getByRole('button', { name: 'Show the answer' }).click();
    await page.getByRole('button', { name: /^Good/ }).click();
  }
  await expect(page.getByRole('heading', { name: 'You can tell them apart' })).toBeVisible();
  await expect(page.getByRole('link', { name: 'Back to your hints' })).toHaveAttribute('href', '/profile/hints');
  expect(Object.values((await memory(page)).mixups)[0]).toMatchObject({ cleared: expect.any(Number) });
});

test('says when nothing is sinking', async ({ page, open }) => {
  await open('/review', learner([['Vectors', 1, 1], ['Slopes', 3, 1]]));
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Every sun is up');
  if (!onPhone()) await expect(page.getByText('The next to touch the horizon is Vectors, tomorrow.')).toBeVisible();
});

test('shows somebody new an empty sky and where to begin', async ({ page, open }) => {
  await open('/review');
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Your sky is still empty');
  await expect(page.getByRole('link', { name: 'Learn your first idea' })).toBeVisible();
});

test('on a phone the cards have a screen of their own, and the way back leads to the sky', async ({ page, open }) => {
  test.skip(!onPhone());
  await open('/review', alex());
  await page.getByRole('button', { name: 'Lift them, 5 cards' }).click();
  await expect(page.getByRole('navigation')).toHaveCount(0);
  await page.goBack();
  await expect(page.getByRole('heading', { name: 'Three ideas are sinking' })).toBeVisible();
  await page.goForward();
  await expect(page.getByText('Card 1 of 5')).toBeVisible();
  await page.getByRole('link', { name: 'Back to the sky' }).click();
  await expect(page.getByRole('button', { name: 'Lift them, 5 cards' })).toBeVisible();
});
