import { defineConfig } from 'vitest/config';

// The marking and the graphs live in tools/, next to the lessons they belong to.
const repository = new URL('..', import.meta.url).pathname;

export default defineConfig({
  server: { fs: { allow: [repository] } },
  build: {
    outDir: process.env.VITE_APP === '1' ? 'dist-app' : 'dist',
    target: 'es2022',
    assetsInlineLimit: 0, // the page's security policy allows files of our own, but no data: scripts or fonts
    emptyOutDir: true,
  },
  test: {
    include: ['tests/unit/**/*.test.{ts,tsx}'],
    environment: 'node',
  },
});
