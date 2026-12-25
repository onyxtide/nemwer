// node shot.js out.png a.svg b.svg ... : every drawing in light and dark, side by side
const {chromium}=require('playwright');const fs=require('fs');
const D={ink:'#F3EBDD','ink-soft':'#A9B6CC',line:'#2F4470',ground:'#0B1730',wash:'#14264A',blue:'#4F9AE8',gold:'#E9B44C','on-gold':'#0B1730',ember:'#E0664C',leaf:'#2BA58C',violet:'#9C80E6',white:'#F7F3EA'};
(async()=>{const [out,...files]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1480,height:300}});
const dark=Object.entries(D).map(([k,v])=>`--nw-${k}:${v}`).join(';');
const cell=(s,st,bg)=>`<div style="${st};background:${bg};width:350px;height:280px;margin:4px;display:inline-block">${s}</div>`;
let h='<body style="margin:0;background:#888;font-size:0">';for(const f of files){const s=fs.readFileSync(f,'utf8');h+=`<span style="white-space:nowrap">${cell(s,'','#FFFFFF')}${cell(s,dark,'#0B1730')}</span>`}
await p.setContent(h);await p.screenshot({path:out,fullPage:true});await b.close()})();
