// shows a moving 3D file at several moments: node film.cjs model.glb out.png t1 t2 ...
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const [, , model, out, ...times] = process.argv;
const root = path.join(__dirname, '../../..'), NM = path.join(__dirname, 'node_modules/three');
const types = { '.js': 'text/javascript', '.html': 'text/html', '.glb': 'model/gltf-binary' };
const page = `<!doctype html><meta charset=utf-8><style>body{margin:0;background:#14264a;color:#f3ebdd;font:14px sans-serif;display:grid;grid-template-columns:repeat(4,480px);gap:4px}figure{margin:0}</style>
<script type="importmap">{"imports":{"three":"/three/build/three.module.js","three/addons/":"/three/examples/jsm/"}}</script>
<script type="module">
import * as THREE from 'three'; import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'; import { startAt, stoneLight } from '/3d/web/stone.js';
const r = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); r.toneMapping = THREE.NeutralToneMapping; r.setSize(480, 420, false);
const s = new THREE.Scene(); s.environment = stoneLight(r);
const g = await new GLTFLoader().loadAsync('/model.glb'); s.add(g.scene); const m = new THREE.AnimationMixer(g.scene); for (const c of g.animations) m.clipAction(c).play();
const cam = new THREE.PerspectiveCamera(); startAt(cam, g.cameras[0], 480 / 420);
for (const t of ${JSON.stringify(times.map(Number))}) { m.setTime(t); r.render(s, cam); const f = document.createElement('figure'), i = new Image(); i.src = r.domElement.toDataURL(); await i.decode(); f.append(i, document.createElement('br'), t + ' s'); document.body.append(f); }
document.title = 'done ' + g.animations.map(a => a.duration.toFixed(2)).join(' ');
</script>`;
const srv = http.createServer((q, s) => { const u = decodeURIComponent(q.url.split('?')[0]); if (u === '/') { s.writeHead(200, { 'content-type': 'text/html' }); return s.end(page); }
  const f = u === '/model.glb' ? model : u.startsWith('/three/') ? path.join(NM, u.slice(7)) : path.join(root, u); fs.readFile(f, (e, b) => { s.writeHead(e ? 404 : 200, { 'content-type': types[path.extname(f)] || 'text/plain' }); s.end(b); }); });
(async () => { await new Promise(r => srv.listen(0, '127.0.0.1', r)); const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1932, height: 460 * Math.ceil(times.length / 4) } }); p.on('console', m => console.log('page:', m.text().slice(0, 200))); p.on('pageerror', e => console.log('ERROR', e.message));
  await p.goto(`http://127.0.0.1:${srv.address().port}/`); await p.waitForFunction(() => document.title.startsWith('done'), null, { timeout: 90000 }); console.log(await p.title()); await p.screenshot({ path: out, fullPage: true }); await b.close(); srv.close(); })();
