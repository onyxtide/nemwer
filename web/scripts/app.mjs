// Builds the part of the Android app that is the same as the website, into dist-app:
//
//   npm run app
//
// It is the build of the website with VITE_APP=1 (src/app/site.ts says what differs). A phone has no server that knows
// which file belongs to /today, so there is one page, and the program in it goes by the address.
// `node scripts/serve.mjs --app` shows it on this computer as the app will.

import { spawnSync } from 'node:child_process';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const web = join(dirname(fileURLToPath(import.meta.url)), '..');
const { status } = spawnSync('npm run build', { cwd: web, shell: true, stdio: 'inherit', env: { ...process.env, VITE_APP: '1', NEMWER_LAUNCHED: '' } });
process.exit(status ?? 1);
