// Plays the lesson of the cat with wrong and with right answers, and takes a picture of every state to look at.
//
//   node scripts/serve.mjs &
//   node tests/e2e/play.mjs build/play/wide               (a computer)
//   node tests/e2e/play.mjs build/play/phone w=390 h=844  (a phone, also: look=light, only=waiting,halving)
//
// It prints errors of the page, and steps that are wider than the window. It isn't one of the automatic tests.
import { existsSync, mkdirSync } from 'node:fs';
import { dirname } from 'node:path';
import { chromium } from '@playwright/test';
const [prefix, ...rest] = process.argv.slice(2);
const o = Object.fromEntries(rest.map((r) => { const i = r.indexOf('='); return i < 0 ? [r, true] : [r.slice(0, i), r.slice(i + 1)]; }));
const w = Number(o.w ?? 1280), h = Number(o.h ?? 900);
const base = o.base ?? 'http://localhost:4173';
const HERE = '/opt/pw-browsers/chromium';
mkdirSync(dirname(prefix), { recursive: true });
const browser = await chromium.launch(existsSync(HERE) ? { executablePath: HERE } : {});
const order = ['The detector clicks', 'The hammer falls', 'The flask breaks', 'Sleepy fumes fill the box', 'The cat falls asleep'];
const parts = {
  'meet-the-cat': async ({ page, shot, go }) => { await shot('start'); await page.getByRole('button', { name: /Shut the box/ }).click(); await shot('shut'); },
  'one-atom': async ({ page, shot, check, press }) => {
    await shot('start');
    for (const t of [order[1], order[0], ...order.slice(2)]) await page.locator('.tiles .tile', { hasText: t }).click();
    await shot('full'); await check('wrong'); await press('Try again');
    for (const t of order) await page.locator('.tiles .tile', { hasText: t }).click();
    await check('right');
  },
  'spinning-coin': async ({ shot }) => { await shot('start'); },
  superposition: async ({ page, shot, check, press }) => {
    await shot('start');
    for (const t of ['combines', 'both', 'one']) await page.locator('.tiles .tile', { hasText: t }).click();
    await check('wrong'); await press('Try again'); await shot('again');
    await page.locator('.tiles .tile', { hasText: 'number' }).click(); await check('right');
  },
  'square-rule': async ({ page, shot, check, press }) => { await shot('start'); await page.locator('.field').fill('60'); await check('wrong'); await press('Try again'); await page.locator('.field').fill('36'); await check('right'); },
  waiting: async ({ page, shot, check, press }) => { await shot('start'); await check('wrong'); await press('Try again'); await press('Hint'); await shot('hint'); await page.locator('.slider input').fill('2'); await check('right'); },
  halving: async ({ page, shot, check, press }) => { await shot('start'); await page.locator('.field').fill('1/(2*t)'); await shot('typed'); await check('wrong'); await press('Try again'); await page.locator('.field').fill('2^(-t)'); await check('right'); },
  'only-hidden': async ({ page, shot, check, press }) => { await shot('start'); await page.locator('.option').filter({ hasText: 'Tails every' }).click(); await check('wrong'); await press('Try again'); await page.locator('.option').filter({ hasText: 'Heads half' }).click(); await check('right'); },
  'blurred-cat': async ({ page, shot, check, press }) => {
    const way = async (row, which) => page.locator('.row').nth(row).locator('.arrow').nth(which).click();
    await shot('start'); await way(0, 2); await way(1, 2); await way(2, 0); await check('wrong'); await press('Try again'); await way(1, 1); await check('right');
  },
  'still-open': async ({ page, shot, check, press }) => {
    const sort = async (right) => { for (let i = 0; i < 9; i++) { const g = page.locator('.groups .button'); if (!(await g.count())) break; const words = await page.locator('.card-words').innerText(); const open = /only one|limit/.test(words); await g.nth(open === right ? 1 : 0).click(); if (i === 1) await shot(right ? 'part-again' : 'part'); } };
    await shot('start'); await sort(false); await check('wrong'); await press('Try again'); await sort(true); await check('right');
  },
  'find-the-slip': async ({ page, shot, check, press }) => { await shot('start'); await page.locator('.option').nth(1).click(); await check('wrong'); await press('Try again'); await page.locator('.option').nth(2).click(); await check('right'); await page.locator('.step-foot .main').click(); await shot('done-0'); await page.waitForTimeout(2600); await shot('done'); },
};
const only = o.only ? String(o.only).split(',') : Object.keys(parts);
let at = 0;
await Promise.all(only.map(async (id) => {
  const context = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, hasTouch: w < 700, isMobile: w < 700 });
  const page = await context.newPage();
  page.setDefaultTimeout(6000);
  page.on('console', (m) => ['error', 'warning'].includes(m.type()) && console.log(id, 'console', m.type(), m.text().slice(0, 400)));
  page.on('pageerror', (e) => console.log(id, 'ERROR', e.stack?.slice(0, 700)));
  page.on('requestfailed', (r) => console.log(id, 'FAILED', r.url(), r.failure()?.errorText));
  if (o.look) await context.addInitScript((look) => { if (!localStorage.getItem('nemwer')) localStorage.setItem('nemwer', JSON.stringify({ app: 'nemwer', version: 1, state: { settings: { look }, lessons: {} } })); }, o.look);
  const number = String(Object.keys(parts).indexOf(id) + 1).padStart(2, '0');
  let n = 0;
  const shot = async (name) => {
    await page.waitForTimeout(700);
    const wide = await page.evaluate(() => [document.documentElement.scrollWidth, innerWidth]);
    if (wide[0] > wide[1]) console.log('TOO WIDE', id, name, wide);
    await page.screenshot({ path: `${prefix}-${number}-${++n}-${name}.png` });
  };
  const press = (name) => page.getByRole('button', { name, exact: true }).click();
  const check = async (name) => { await press('Check'); await shot(name); };
  try {
    await page.goto(`${base}/learn/quantum-mechanics/the-cat-in-the-box#${id}`, { waitUntil: 'networkidle' });
    await parts[id]({ page, shot, press, check });
  } catch (e) { console.log(id, 'STOPPED', e.message.slice(0, 500)); await page.screenshot({ path: `${prefix}-${number}-stopped.png` }); }
  await context.close();
}));
await browser.close();
