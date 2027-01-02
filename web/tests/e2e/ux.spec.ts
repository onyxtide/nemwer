import { alex, CAT } from './example.ts';
import { expect, onPhone, test } from './nemwer.ts';

test('homepage shows PubMed Central link alongside DOI for Pedalino et al.', async ({ page }) => {
  await page.goto('/', { waitUntil: 'networkidle' });
  const pmc = page.locator('.home-cite-card').getByRole('link', { name: /Read on PubMed Central/ });
  await expect(pmc).toBeVisible();
  await expect(pmc).toHaveAttribute('href', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12823444/');
});

test('/sources supports search, subject filtering, trust note, PMC fallback, and copy citation', async ({ page }) => {
  await page.goto('/sources', { waitUntil: 'networkidle' });
  await expect(page.getByText(/Retraction Watch, Blacklight, and PublicPaper/)).toBeVisible();

  const works = (await (await page.request.get('/data/works.json')).json()) as { title: string; subject: string; pmc?: string }[];
  expect(works.length).toBeGreaterThan(0);

  // Subject filter pill
  const qmPill = page.locator('.sources-pills').getByRole('button', { name: 'Quantum mechanics' });
  await qmPill.click();
  await expect(qmPill).toHaveAttribute('aria-pressed', 'true');
  const qmWorks = works.filter((one) => one.subject === 'quantum-mechanics');
  await expect(page.locator('.info-work')).toHaveCount(qmWorks.length);

  // Live search narrows further
  await page.locator('#sources-search').fill('Pedalino');
  await expect(page.locator('.info-work')).toHaveCount(1);
  await expect(page.locator('.info-work').first()).toContainText('Probing quantum mechanics');

  // PubMed Central fallback appears when PMC ID is enriched from CSV
  if (qmWorks.some((one) => one.pmc === 'PMC12823444')) {
    await expect(page.getByRole('link', { name: /Read on PubMed Central/ })).toHaveAttribute('href', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12823444/');
  }

  // Copy citation provides polite status feedback
  await page.getByRole('button', { name: 'Copy citation' }).click();
  await expect(page.locator('.copy-cite-tip')).toContainText(/Copied|Copy failed/);

  // No-match empty state resets cleanly
  await page.locator('#sources-search').fill('zzzz-no-such-source');
  await expect(page.getByRole('button', { name: 'Show all sources' })).toBeVisible();
  await page.getByRole('button', { name: 'Show all sources' }).click();
  await expect(page.locator('.info-work')).toHaveCount(works.length);
});

test('/subjects status filters and keyboard shortcuts work', async ({ page }) => {
  await page.goto('/subjects', { waitUntil: 'networkidle' });
  const { subjects } = (await (await page.request.get('/data/shelf.json')).json()) as { subjects: { ready: number; units: number }[] };
  const readyCount = subjects.filter((one) => one.ready > 0).length;
  const mappedCount = subjects.filter((one) => one.units > 0 && one.ready === 0).length;

  await page.locator('.subjects-status').getByRole('button', { name: 'Ready to learn' }).click();
  await expect(page.locator('.tile-of-subject')).toHaveCount(readyCount);

  await page.locator('.subjects-status').getByRole('button', { name: 'Mapped' }).click();
  await expect(page.locator('.tile-of-subject')).toHaveCount(mappedCount);
  await expect(page.locator('.tile-of-subject').first()).toContainText(/chapters? planned/);

  await page.locator('.subjects-status').getByRole('button', { name: 'All' }).click();
  await expect(page.locator('.tile-of-subject')).toHaveCount(subjects.length);

  // `/` focuses #search when not typing, and `Escape` clears it
  await page.keyboard.press('/');
  await expect(page.locator('#search')).toBeFocused();
  await page.locator('#search').fill('quantum');
  await expect(page.getByText(/result/)).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(page.locator('#search')).toHaveValue('');
});

test('review supports Space/Enter reveal and 1-4 keyboard grading globally', async ({ page, open }) => {
  await open('/review', alex());
  if (onPhone()) await page.getByRole('button', { name: 'Lift them, 5 cards' }).click();
  await expect(page.getByText('Card 1 of 5')).toBeVisible();

  // The count is there before the question is, and keys count only from then on
  await expect(page.getByRole('button', { name: 'Show the answer' })).toBeVisible();

  // Move focus outside the recall section so shortcuts must work globally
  await page.locator('main').focus();
  await page.keyboard.press('Space');
  await expect(page.getByRole('button', { name: /^Good/ })).toBeVisible();
  await page.keyboard.press('2');
  await expect(page.getByText('Card 2 of 5')).toBeVisible();
  await expect(page.getByRole('button', { name: 'Show the answer' })).toBeVisible();

  await page.locator('main').focus();
  await page.keyboard.press('Enter');
  await expect(page.getByRole('button', { name: /^Easy/ })).toBeVisible();
  await page.keyboard.press('4');
  await expect(page.getByText('Card 3 of 5')).toBeVisible();
});

test('lesson player supports h shortcut for hints without hijacking inputs', async ({ page }) => {
  await page.goto(`/learn/${CAT}#waiting`, { waitUntil: 'networkidle' });
  await page.locator('main').focus();
  await page.keyboard.press('h');
  await expect(page.locator('.hints')).toBeVisible();

  await page.goto(`/learn/${CAT}#square-rule`, { waitUntil: 'networkidle' });
  const field = page.locator('.field');
  await field.click();
  await field.fill('');
  await field.pressSequentially('h');
  await expect(field).toHaveValue('h');
});

test('today shows weekly rhythm pill and explore another subject, and settings summarizes local data', async ({ page, open }) => {
  await open('/today', alex());
  await expect(page.locator('.rhythm-pill')).toBeVisible();
  await expect(page.getByRole('heading', { name: 'Explore another subject' })).toBeVisible();
  await expect(page.locator('.explore-card').first()).toBeVisible();
  // Zero lost-streak language
  await expect(page.locator('body')).not.toContainText(/streak|lost/i);

  await open('/settings', alex());
  await expect(page.locator('.set-summary')).toContainText(/learned idea.*saved item/);
});
