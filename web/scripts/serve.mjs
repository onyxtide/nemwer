// Shows the finished site on this computer, with the same rules for addresses as Firebase Hosting:
// /today is the file today.html, and an unknown address gets 404.html.
//
//   node scripts/serve.mjs
//
// With --app it shows the build for Android with the rule of Capacitor: every address without an ending is index.html.

import { createReadStream, existsSync, statSync } from 'node:fs';
import { createServer } from 'node:http';
import { extname, join, normalize } from 'node:path';
import { fileURLToPath } from 'node:url';

const app = process.argv.includes('--app');
const dist = fileURLToPath(new URL(app ? '../dist-app' : '../dist', import.meta.url));
const port = Number(process.env.PORT ?? (app ? 4174 : 4173));
const TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.webmanifest': 'application/manifest+json',
  '.txt': 'text/plain; charset=utf-8',
  '.xml': 'application/xml',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.webp': 'image/webp',
  '.ico': 'image/x-icon',
  '.woff2': 'font/woff2',
  '.glb': 'model/gltf-binary',
};

const isFile = (path) => existsSync(path) && statSync(path).isFile();

createServer((request, response) => {
  const path = normalize(decodeURIComponent(new URL(request.url, 'http://localhost').pathname));
  const wanted = join(dist, app && !extname(path) ? 'index.html' : path);
  const found = [wanted, `${wanted}.html`, join(wanted, 'index.html')].find((file) => file.startsWith(dist) && isFile(file));
  const file = found ?? join(dist, app ? 'index.html' : '404.html');
  const lasting = /^\/(assets|models)\//.test(path);
  response.writeHead(found ? 200 : 404, {
    'content-type': TYPES[extname(file)] ?? 'application/octet-stream',
    'cache-control': lasting ? 'public, max-age=31536000, immutable' : 'no-cache',
  });
  createReadStream(file).pipe(response);
}).listen(port, () => console.log(`http://localhost:${port}`));
