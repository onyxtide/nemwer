import { existsSync } from 'node:fs';
import { chromium, defineConfig, devices } from '@playwright/test';

// A browser that is on the machine already saves a download of 150 MB.
const BROWSERS = [process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH, '/opt/pw-browsers/chromium', chromium.executablePath(), '/usr/bin/google-chrome', '/usr/bin/chromium'];
const found = BROWSERS.find((path) => path && existsSync(path));
const launchOptions = found && found !== chromium.executablePath() ? { executablePath: found } : {};

const onComputer = { viewport: { width: 1280, height: 900 }, launchOptions };
const onPhone = { viewport: { width: 390, height: 844 }, launchOptions };

/**
 * The pages as they are built, on a computer and on a phone. Run `npm run build` first.
 * With ALL_BROWSERS=1, as on GitHub, also in Firefox and in the browser of the iPhone. Those two need a download.
 */
export default defineConfig({
  testDir: 'tests/e2e',
  outputDir: 'build/e2e',
  fullyParallel: true,
  forbidOnly: Boolean(process.env.CI),
  reporter: 'list',
  use: { baseURL: 'http://localhost:4173' },
  webServer: { command: 'node scripts/serve.mjs', port: 4173, reuseExistingServer: !process.env.CI },
  projects: [
    { name: 'computer', use: { ...devices['Desktop Chrome'], ...onComputer } },
    { name: 'phone', use: { ...devices['Pixel 7'], ...onPhone } },
    ...(process.env.ALL_BROWSERS
      ? [
          { name: 'firefox', use: { ...devices['Desktop Firefox'], viewport: onComputer.viewport } },
          { name: 'iphone', use: { ...devices['iPhone 15'], viewport: onPhone.viewport } },
        ]
      : []),
  ],
});
