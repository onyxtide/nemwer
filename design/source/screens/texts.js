const {chromium}=require('playwright'),fs=require('fs');const path=require('path'),D=__dirname,PAGES=path.join(D,'../../screens/pages');
const BPATH=[process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH,'/opt/pw-browsers/chromium',chromium.executablePath(),'/usr/bin/google-chrome','/usr/bin/chromium'].find(x=>x&&fs.existsSync(x));
(async()=>{const b=await chromium.launch(BPATH&&BPATH!==chromium.executablePath()?{executablePath:BPATH}:{});const names=process.argv.slice(2);const out={};
await Promise.all(names.map(async n=>{const p=await(await b.newContext({viewport:{width:n.startsWith('Web')?1280:390,height:844},reducedMotion:'reduce'})).newPage();
await p.route('**/*',r=>{const u=new URL(r.request().url());if(!fs.existsSync(D+'/fonts/css.css')&&/^fonts\./.test(u.host))return r.continue();if(u.host==='c.local'){const f=PAGES+decodeURIComponent(u.pathname),T={'.html':'text/html; charset=utf-8','.js':'text/javascript','.webp':'image/webp'};return fs.existsSync(f)?r.fulfill({contentType:T[path.extname(f)]||'text/plain',body:fs.readFileSync(f)}):r.fulfill({status:404,body:''})}return r.abort()});
await p.goto('http://c.local/'+n+'.dc.html');await p.waitForTimeout(300);out[n]=await p.evaluate(()=>document.body.innerText.replace(/\n\s*\n+/g,'\n'))}));
for(const n of names)console.log('### '+n+'\n'+out[n].split('\n').map(s=>s.trim()).filter(Boolean).join(' | '));await b.close()})();
