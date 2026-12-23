// node look.js out.png scale W H file[?props] [click selectors…]   -> picture + errors + overflow report
const {chromium}=require('playwright'),fs=require('fs');
const path=require('path'),D=__dirname,PAGES=path.join(D,'../../screens/pages');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();
 await Promise.all(jobs.map(async j=>{const c=await b.newContext({viewport:{width:j.w,height:j.h},deviceScaleFactor:j.s||1,colorScheme:'light',reducedMotion:j.motion?'no-preference':'reduce'});const p=await c.newPage();const E=[];
 p.on('console',m=>m.type()==='error'&&E.push(m.text().slice(0,200)));p.on('pageerror',e=>E.push('ERR '+(e.stack||e).toString().slice(0,400)));
 await p.route('**/*',r=>{const u=new URL(r.request().url());if(!fs.existsSync(D+'/fonts/css.css')&&/^fonts\./.test(u.host))return r.continue();if(u.host==='fonts.googleapis.com')return r.fulfill({contentType:'text/css',body:fs.readFileSync(D+'/fonts/css.css'),headers:{'access-control-allow-origin':'*'}});
  if(u.host==='fonts.gstatic.com')return r.fulfill({contentType:'font/woff2',body:fs.readFileSync(D+'/fonts'+u.pathname),headers:{'access-control-allow-origin':'*'}});
  if(u.host==='c.local'){const f=PAGES+decodeURIComponent(u.pathname),T={'.html':'text/html; charset=utf-8','.js':'text/javascript','.webp':'image/webp'};return fs.existsSync(f)?r.fulfill({contentType:T[path.extname(f)]||'text/plain',body:fs.readFileSync(f)}):r.fulfill({status:404,body:''})}return r.abort()});
 await p.goto('http://c.local/'+j.file,{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(j.wait||120);
 for(const k of j.do||[]){try{if(k.fill!==undefined)await p.locator(k.at).first().fill(k.fill,{timeout:1500});else if(k.key)await p.keyboard.press(k.key);else if(k.eval)await p.evaluate(k.eval);else await p.locator(k).first().click({timeout:1500})}catch(e){E.push('click failed: '+JSON.stringify(k)+' '+e.message.split('\n')[0])}await p.waitForTimeout(j.gap||60)}
 const R=await p.evaluate(()=>{const o=[],vw=innerWidth;for(const e of document.querySelectorAll('body *')){const s=getComputedStyle(e);if(s.display==='none'||s.visibility==='hidden')continue;const r=e.getBoundingClientRect();if(!r.width)continue;const own=[...e.childNodes].some(n=>n.nodeType===3&&n.nodeValue.trim());
   if(own&&(r.right>vw+1||r.left<-1)&&s.position!=='absolute')o.push('outside: '+e.textContent.trim().slice(0,40)+' '+Math.round(r.left)+'..'+Math.round(r.right));
   if(own&&e.scrollWidth>e.clientWidth+1&&s.display!=='inline'&&s.overflowX!=='auto')o.push('wide text: '+e.textContent.trim().slice(0,40)+' '+e.scrollWidth+'>'+e.clientWidth);
   if(/^(BUTTON|A|INPUT)$/.test(e.tagName)&&s.display!=='inline'&&(r.height<43.5||r.width<43.5)&&!e.dataset.small)o.push('small target: '+(e.getAttribute('aria-label')||e.textContent.trim()).slice(0,30)+' '+Math.round(r.width)+'x'+Math.round(r.height))}
   if(document.documentElement.scrollWidth>vw)o.push('page wider than frame: '+document.documentElement.scrollWidth);return{o:[...new Set(o)].slice(0,14),h:document.documentElement.scrollHeight}});
 await p.screenshot({path:j.out,fullPage:!!j.full});console.log(path.basename(j.out),'h',R.h,E.length?'\n  '+[...new Set(E)].slice(0,8).join('\n  '):'',R.o.length?'\n  '+R.o.join('\n  '):'');await c.close()}));await b.close()})();
