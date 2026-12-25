import { expect, test as base, type Page } from '@playwright/test';
import { files, saved } from './example.ts';

interface Tools {
  /** Opens a page of the example, for somebody new or for somebody who has learned something. */
  open(path: string, state?: object): Promise<void>;
}

/** Notes of the 3D viewer and of the drawing chip about themselves. They change nothing on the page. The last one is Firefox when we ask whether it can draw in 3D, and it can't. */
const HARMLESS = /GL Driver Message|RGBELoader has been deprecated|rAF timed out in updateSource|^\[JavaScript Warning: "Failed to create WebGL context/;

/** Every test here also fails when the browser reports an error, or when a page is wider than its window. */
export const test = base.extend<Tools>({
  page: async ({ page }, use) => {
    const problems: string[] = [];
    page.on('pageerror', (error) => problems.push(String(error)));
    page.on('console', (message) => {
      if (['error', 'warning'].includes(message.type()) && !HARMLESS.test(message.text())) problems.push(message.text());
    });
    await page.route('**/data/**', (route) => {
      const name = new URL(route.request().url()).pathname.replace(/^\/data\/|\.json$/g, '');
      return name in files ? route.fulfill({ json: files[name] }) : route.continue();
    });
    await use(page);
    expect(problems).toEqual([]);
    expect(await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth)).toBe(0);
  },
  open: async ({ page }, use) => {
    await use(async (path, state) => {
      if (state) await page.addInitScript((text) => localStorage.getItem('nemwer') ?? localStorage.setItem('nemwer', text), saved(state));
      // a page that is opened directly brings the real lessons with it, so the example is reached from another page
      await page.goto('/subjects', { waitUntil: 'networkidle' });
      await page.evaluate((href) => {
        const link = Object.assign(document.createElement('a'), { href });
        document.body.append(link);
        link.click();
        link.remove();
      }, path);
      await page.waitForURL(`**${path}`);
    });
  },
});
export { expect };

export const onPhone = () => /phone/.test(test.info().project.name);

/** What the browser remembers about the person who learns. */
export const memory = (page: Page) => page.evaluate(() => JSON.parse(localStorage.getItem('nemwer')!).state);
