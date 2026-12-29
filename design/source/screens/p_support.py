"""Support Nemwer: Ko-fi and PayPal, on the website only. No ads, no rewards for giving."""
import math, json, os
from PIL import Image
from kit import *
W_,H_=572,600                       # the drawing area of the sky
S=.5; BX,BY=(W_-320)//2,H_-430              # the bull, half its picture size
SUN=(BX+95,BY+round(24*S/.42),130)  # its sun, all the way up: left, top, size
def sunflower(n=365,cache='sunflower.json'):
    """small suns, set like the seeds of a sunflower around the sun of the bull (Vogel's spiral), nearest first"""
    if os.path.exists(cache): return json.load(open(cache))
    al=Image.open('../../screens/pages/img/bull-front.webp').convert('RGBA').split()[3].resize((int(640*S),int(860*S))); px=al.load()
    cx,cy=SUN[0]+SUN[2]/2,SUN[1]+SUN[2]/2
    def free(x,y):
        if not(9<=x<=W_-9 and 9<=y): return False
        if y>H_-70: return False                                    # stays above the ground
        for a in range(0,360,30):
            for r in (0,7,12):
                u,v=int(x+r*math.cos(math.radians(a))-BX),int(y+r*math.sin(math.radians(a))-BY)
                if 0<=u<al.width and 0<=v<al.height and px[u,v]>20: return False
        return True
    out=[]; k=0; c=9.75
    while len(out)<n and k<4000:
        r=c*math.sqrt(k+66); a=k*math.radians(137.50776405); x,y=cx+r*math.cos(a),cy+r*math.sin(a); k+=1
        if free(x,y): out.append([round(x,1),round(y,1)])
    assert len(out)==n,(len(out),k); json.dump(out,open(cache,'w')); return out
HOST='https://firebase.google.com/docs/hosting/usage-quotas-pricing'; GOOGLE='https://support.google.com/googleplay/android-developer/answer/6112435'
CENTS=15   # what one gigabyte costs at the host, Firebase, once 10 GB a month are used up; Google Play asks 25 dollars once. Both read on 23 December 2026
MB=2       # what one lesson weighs with its 3D figure, rounded up (the example lesson: 1.3 MB)
MOST=10    # the largest gift on the slider, in dollars
SUNS=round(MOST*100/CENTS*1000/MB/100)   # one small sun stands for a hundred lessons
def sky():
    pts=sunflower()[:SUNS]; pc=lambda v,t:f'{100*v/t:.3f}%'
    dots=''.join(f'M{x} {y}h.01' for x,y in pts)
    return f"""<div style="position:relative;width:100%;max-width:{W_}px;aspect-ratio:{W_}/{H_};margin:0 auto">
<svg aria-hidden="true" viewBox="0 0 {W_} {H_}" fill="none" stroke="var(--line)" stroke-width="8.6" stroke-linecap="round" style="position:absolute;inset:0;width:100%;height:100%"><path d="{dots}"/></svg>
<div aria-hidden="true"><sc-for list="{{{{ lit }}}}" as="p" hint-placeholder-count="18"><span style="position:absolute;left:{{{{ p.x }}}};top:{{{{ p.y }}}};width:1.36%;aspect-ratio:1;border-radius:50%;background:var(--gold);transform:translate(-50%,-50%)"></span></sc-for></div>
<img src="{asset('bull-sun.webp')}" alt="" style="position:absolute;left:{pc(SUN[0],W_)};top:{pc(SUN[1],H_)};width:{pc(SUN[2],W_)}"><img src="{asset('bull-front.webp')}" alt="The Nemwer bull with the sun between its horns. Small suns stand around it. Each one is a hundred lessons." style="position:absolute;left:{pc(BX,W_)};top:{pc(BY,H_)};width:{pc(640*S,W_)}"></div>"""
PRE='const SUNS = '+json.dumps([[round(100*x/W_,2),round(100*y/H_,2)] for x,y in sunflower()[:SUNS]]).replace(' ','')+f'.map((p) => ({{ x: p[0] + "%", y: p[1] + "%" }}));'
LOGIC=("""const s = this.state, n = s.n, d = Math.round(n * SUNS.length / MOST), put = (p) => this.setState(p);
return { n, amount: n === 1 ? '1 US dollar' : n + ' US dollars', lessons: (d * 100).toLocaleString('en-US') + ' lessons', lit: SUNS.slice(0, d), slide: (e) => put({ n: +e.target.value }),
  copied: s.copied, copy: () => { try { navigator.clipboard.writeText('https://nemwer.com').catch(() => {}); } catch (e) {} put({ copied: 'Copied. Paste it wherever you like.' }); } };""").replace('MOST',str(MOST))
if __name__=='__main__':
    o=sunflower(); print(len(o),max(p[1] for p in o),min(p[1] for p in o),min(p[0] for p in o),max(p[0] for p in o),max(math.dist(p,(320,264)) for p in o))
