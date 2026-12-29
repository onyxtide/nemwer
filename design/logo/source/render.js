// node render.js in.html out.png W H [scale]
const {chromium}=require('playwright');
(async()=>{const [,,inp,out,W,H,S]=process.argv;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:+W,height:+H},deviceScaleFactor:+(S||1)});
await p.goto('file://'+require('path').resolve(inp));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);
await p.screenshot({path:out,omitBackground:false});await b.close();})();
