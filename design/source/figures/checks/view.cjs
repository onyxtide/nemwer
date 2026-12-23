// opens web/view.html from the repository with three.js from this computer and takes pictures: node view.cjs (first `python make.py <figure> model out/<figure>` in design/3d)
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const root = path.join(__dirname, '../../..'), T = __dirname, NM = path.join(T, 'node_modules/three');
const types = { '.js': 'text/javascript', '.html': 'text/html', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, s) => { const u = decodeURIComponent(q.url.split('?')[0]); const f = u.startsWith('/out/') ? path.join(root, '3d', 'out', u.slice(5)) : path.join(root, u); fs.readFile(f, (e, b) => { s.writeHead(e ? 404 : 200, { 'content-type': types[path.extname(f)] || 'text/plain' }); s.end(b); }); });
(async () => {
  await new Promise(r => srv.listen(0, '127.0.0.1', r)); const port = srv.address().port;
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const jobs = [['cat', 500, 760, 6], ['rabbit', 500, 760, 10], ['bull', 500, 760, 7], ['cat_in_box', 760, 700, null], ['cell', 760, 700, null]];
  await Promise.all(jobs.map(async ([n, w, h, done]) => {
    const p = await b.newPage({ viewport: { width: w, height: h } }); p.on('console', m => console.log(n, 'page:', m.text().slice(0, 200))); p.on('pageerror', e => console.log(n, 'ERROR', e.message));
    await p.route('https://cdn.jsdelivr.net/npm/three@0.188.0/**', r => r.fulfill({ path: path.join(NM, r.request().url().split('three@0.188.0/')[1]), contentType: 'text/javascript', headers: { 'access-control-allow-origin': '*' } }));
    await p.goto(`http://127.0.0.1:${port}/3d/web/view.html?model=/out/${n}/model.glb`); await p.waitForFunction(() => document.querySelector('#facts').textContent, null, { timeout: 60000 });
    if (done != null) await p.evaluate(d => { const i = document.forms[0].done; i.value = d; i.dispatchEvent(new Event('input', { bubbles: true })); }, done); else if (n === 'cell') await p.click('input[name=light]');
    await p.waitForTimeout(1500); await p.screenshot({ path: `${T}/view-${n}.png` }); console.log(n, await p.textContent('form'));
  }));
  await b.close(); srv.close();
})();
