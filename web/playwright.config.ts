import { existsSync } from 'node:fs';
import { defineConfig, devices } from '@playwright/test';

// A browser that is on the machine already saves a download of 150 MB.
const HERE = '/opt/pw-browsers/chromium';
const launchOptions = existsSync(HERE) ? { executablePath: HERE } : {};

/** The pages as they are built, on a computer and on a phone. Run `npm run build` first. */
export default defineConfig({
  testDir: 'tests/e2e',
  outputDir: 'build/e2e',
  fullyParallel: true,
  forbidOnly: Boolean(process.env.CI),
  reporter: 'list',
  use: { baseURL: 'http://localhost:4173', launchOptions },
  webServer: { command: 'node scripts/serve.mjs', port: 4173, reuseExistingServer: !process.env.CI },
  projects: [
    { name: 'computer', use: { ...devices['Desktop Chrome'], viewport: { width: 1280, height: 900 } } },
    { name: 'phone', use: { ...devices['Pixel 7'], viewport: { width: 390, height: 844 } } },
  ],
});
