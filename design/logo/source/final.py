"""Builds the final Nemwer logo files from the chosen mark ("Bull and sun") and the drawn name."""
import os,re,subprocess,sys,json
import final_mark as F, word as W
from geom import fmt
from ops import to_po
NAVY='#0B1730';BLUE='#2F7FD6';GOLD='#E9B44C';GOLD_L='#E0A02C';IVORY='#F3EBDD'
OUT=sys.argv[1]
NS='xmlns="http://www.w3.org/2000/svg"'
def xf(d,s,tx,ty,dec=1):
    """scale and move a path, writing plain absolute commands"""
    r=lambda v:fmt(round(v,dec)); out=[]
    for c,a in re.findall(r'([MLHVCQZ])([^MLHVCQZ]*)',d):
        n=[float(v) for v in re.findall(r'-?(?:\d+\.\d+|\.\d+|\d+)',a)]
        if c=='H': out.append('H'+r(n[0]*s+tx))
        elif c=='V': out.append('V'+r(n[0]*s+ty))
        else: out.append(c+' '.join(r(v*s+(tx if i%2==0 else ty)) for i,v in enumerate(n)))
    return ''.join(out)
P=F.paths(); BULL=['horns','ear_l','face','ear_r']; X0,Y0,X1,Y1=168,134,832,812     # outer edges of the mark
for k in BULL:
    b=to_po(P[k]).bounds; assert b[0]>=X0-.6 and b[1]>=Y0-.6 and b[2]<=X1+.6 and b[3]<=Y1+.6,(k,b)
def mark(s,tx,ty,bull,sun,ind='  ',dec=1):
    cx,cy,r=F.SUN; q=lambda v:fmt(round(v,dec))
    return (f'{ind}<g id="bull" fill="{bull}">\n'+''.join(f'{ind}  <path d="{xf(P[k],s,tx,ty,dec)}"/>\n' for k in BULL)+f'{ind}</g>\n'
            f'{ind}<circle id="sun" cx="{q(cx*s+tx)}" cy="{q(cy*s+ty)}" r="{q(r*s)}" fill="{sun}"/>\n')
def fit(box,size,fill):
    s=size*fill/max(X1-X0,Y1-Y0); return s,size/2-s*(X0+X1)/2,size/2-s*(Y0+Y1)/2
def doc(w,h,title,body): return f'<svg {NS} viewBox="0 0 {fmt(w)} {fmt(h)}" role="img" aria-label="{title}">\n  <title>{title}</title>\n{body}</svg>\n'
def lockup(bull,sun,ink,H=480):
    s=H/(Y1-Y0); w=(X1-X0)*s; k=H*.46/700; tx=w+H*.20; ty=H*.5+H*.46/2
    d,ww=W.word('wave',ecut='angled',rkind='s')
    name=''.join(f'    <path d="{xf(p,k,tx,ty)}"/>\n' for p in d)
    return doc(round(tx+ww*k,1),H,'Nemwer',mark(s,-X0*s,-Y0*s,bull,sun)+f'  <g id="name" fill="{ink}">\n{name}  </g>\n')
from kit import SQ
def icon(fill,shape='square'):
    bg=f'  <rect id="background" width="1024" height="1024" fill="{NAVY}"/>\n' if shape=='square' else f'  <path id="background" fill="{NAVY}" d="{xf(SQ,1.024,0,0)}"/>\n'
    return doc(1024,1024,'Nemwer',bg+mark(*fit(None,1024,fill),BLUE,GOLD))
m=lambda b,s_:doc(X1-X0,Y1-Y0,'Nemwer',mark(1,-X0,-Y0,b,s_))
files={'nemwer-logo.svg':lockup(BLUE,GOLD_L,NAVY),'nemwer-logo-dark.svg':lockup(BLUE,GOLD,IVORY),
 'nemwer-mark.svg':m(BLUE,GOLD_L),'nemwer-mark-dark.svg':m(BLUE,GOLD),'nemwer-mark-one-colour.svg':m('currentColor','currentColor'),
 'app-icon/app-icon.svg':icon(.74),'favicon/favicon.svg':icon(.86,'tile')}
work={'maskable.svg':icon(.56)}          # corner to corner the mark must stay inside a circle 80 % as wide as the icon
for f,s in files.items():
    os.makedirs(os.path.dirname(f'{OUT}/{f}') or OUT,exist_ok=True); open(f'{OUT}/{f}','w').write(s)
os.makedirs('work',exist_ok=True); open('work/maskable.svg','w').write(work['maskable.svg'])
jobs=[(f'{OUT}/app-icon/app-icon.svg','work/i1024.png',1024),(f'{OUT}/app-icon/app-icon.svg','work/i512.png',512),(f'{OUT}/app-icon/app-icon.svg','work/i192.png',192),
 (f'{OUT}/app-icon/app-icon.svg','work/i180.png',180),('work/maskable.svg','work/m512.png',512)]+[(f'{OUT}/favicon/favicon.svg',f'work/f{n}.png',n) for n in (16,32,48)]
json.dump([[os.path.abspath(a),b,n] for a,b,n in jobs],open('work/jobs.json','w'))
open('work/png.js','w').write('''const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();
for(const [src,out,n] of JSON.parse(fs.readFileSync('work/jobs.json'))){const p=await b.newPage({viewport:{width:n,height:n}});
await p.setContent('<style>*{margin:0}svg{display:block;width:'+n+'px;height:'+n+'px}</style>'+fs.readFileSync(src,'utf8'));await p.screenshot({path:out,omitBackground:true});await p.close();}await b.close();})();''')
subprocess.run(['node','work/png.js'],check=True)
from PIL import Image
o=lambda n:Image.open(f'work/{n}.png').convert('RGBA')
def opaque(n): im=o(n); assert im.getextrema()[3]==(255,255),n; return im
opaque('i1024').convert('RGB').save(f'{OUT}/app-icon/app-icon-1024.png',optimize=True)            # App Store: no transparency
opaque('i512').save(f'{OUT}/app-icon/app-icon-512.png',optimize=True)                             # Google Play: 32-bit
opaque('i192').save(f'{OUT}/app-icon/app-icon-192.png',optimize=True)
opaque('i180').convert('RGB').save(f'{OUT}/app-icon/apple-touch-icon.png',optimize=True)
opaque('m512').save(f'{OUT}/app-icon/app-icon-maskable-512.png',optimize=True)
o('f48').save(f'{OUT}/favicon/favicon.ico',sizes=[(16,16),(32,32),(48,48)],append_images=[o('f16'),o('f32')])
