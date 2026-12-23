"""Artboards for the options canvas. One overview plus one sheet per direction."""
from kit import *; import json,re,subprocess,sys,datetime
ORDER=['profile','glyph','disc','letter']                      # closest to the references first, most abstract last
NAMES={'profile':'Προφίλ','glyph':'Ταύρος και ήλιος','disc':'Ηλιακός δίσκος','letter':'Γράμμα N'}
FILES={'profile':'Profile','glyph':'Bull-and-sun','disc':'Sun-disc','letter':'Letter-N'}
GROUND='#E9EEF6'; WHITE='#FFFFFF'; TEXT=NAVY; SOFT='#475673'; LINE='#CFD9E8'; TILE='#F5F8FC'
FONT="Commissioner, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif"
HEAD='''<!doctype html>
<html lang="el">
<head>
<meta charset="utf-8">
<title>%s</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Commissioner:wght@400;500;600&amp;display=swap">
<style>
body{margin:0}
</style>
</helmet>
'''
TAIL='''
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":%d,"height":%d}}'>
class Component extends DCLogic {
renderVals() {
return {};
}
}
</script>
</body>
</html>
'''
def a11y(svg,label=None,style=''):
    at=f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return svg.replace('<svg ',f'<svg {at} style="{style}" ',1)
def ic(n,px,label=None,**k):
    if n=='profile' and px<=32: n='profile_small'
    return a11y(icon(n,**k),label,f'display: block; width: {px}px; height: {px}px; flex: none')
def lk(n,h,theme,ink,label='Nemwer'):
    s=lockup(n,theme,ink); w,hh=map(float,re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"',s).groups())
    return a11y(s,label,f'display: block; width: {h*w/hh:.0f}px; height: {h}px; flex: none')
def one(n,px,col): return a11y(svgwrap(place(n,(0,0,1000,1000),fill=1,one=col)[0],1000,1000),None,f'display: block; width: {px}px; height: {px}px; flex: none')
def bar(w,h,c,r=None): return f'<div aria-hidden="true" style="width: {w}px; height: {h}px; border-radius: {h/2 if r is None else r}px; background: {c}; flex: none"></div>'
# lockup heights that make the names look the same size across directions
LH={'profile':1.0,'glyph':.90,'disc':.90,'letter':.50}
def overview(W=1600,H=1600):
    c=''
    for i,n in enumerate(ORDER):
        br=f'border-right: 2px solid {LINE}; ' if i%2==0 else ''
        bb=f'border-bottom: 2px solid {LINE}; ' if i<2 else ''
        c+=f'''<section style="{br}{bb}box-sizing: border-box; padding: 48px 56px 72px; display: flex; flex-direction: column; align-items: center; gap: 44px">
<h2 style="margin: 0; align-self: flex-start; font-size: 32px; line-height: 40px; font-weight: 600; color: {TEXT}">{NAMES[n]}</h2>
{ic(n,396)}
<div style="height: 150px; display: flex; align-items: center; justify-content: center">
{lk(n,round(150*LH[n]*(1 if n!='letter' else 1.12)),LIGHT,NAVY)}
</div>
</section>
'''
    b=f'<main style="width: {W}px; height: {H}px; box-sizing: border-box; background: {WHITE}; font-family: {FONT}; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-template-rows: repeat(2, minmax(0, 1fr))">\n{c}</main>'
    return HEAD%'Τέσσερις προτάσεις'+b+TAIL%(W,H)
def sheet(n,W=1600,H=1200):
    nm=NAMES[n]
    big=f'''<section style="background: {GROUND}; padding: 44px 48px; box-sizing: border-box; display: flex; flex-direction: column; align-items: center; justify-content: space-between">
<h1 style="margin: 0; align-self: flex-start; font-size: 40px; line-height: 48px; font-weight: 600; color: {TEXT}">{nm}</h1>
{ic(n,460,'Εικονίδιο εφαρμογής')}
<div aria-hidden="true" style="height: 48px"></div>
</section>'''
    web=f'''<section style="background: {WHITE}; box-sizing: border-box; display: flex; flex-direction: column; overflow: hidden">
<div style="height: 76px; background: #DCE4F0; box-sizing: border-box; padding: 14px 0 0 40px; display: flex; align-items: flex-end; gap: 28px">
<div style="height: 62px; box-sizing: border-box; padding: 0 28px 0 22px; border-radius: 16px 16px 0 0; background: {WHITE}; display: flex; align-items: center; gap: 14px">
{ic(n,32)}
<span style="font-size: 22px; line-height: 28px; font-weight: 500; color: {TEXT}">Nemwer</span>
</div>
<div style="height: 62px; display: flex; align-items: center; gap: 14px">{bar(28,28,'#C3CFE0',8)}{bar(132,12,'#C3CFE0')}</div>
<div style="height: 62px; display: flex; align-items: center; gap: 14px">{bar(28,28,'#C3CFE0',8)}{bar(104,12,'#C3CFE0')}</div>
</div>
<div style="flex: 1 1 auto; padding: 0 48px; display: flex; align-items: center; justify-content: space-between">
{lk(n,round(104*LH[n]*(1 if n!='letter' else 1.12)),LIGHT,NAVY)}
<div style="display: flex; align-items: center; gap: 32px">{bar(84,14,'#D8E1EE')}{bar(108,14,'#D8E1EE')}{bar(132,52,LAPIS,14)}</div>
</div>
</section>'''
    dark=f'''<section style="background: {NAVY}; display: flex; align-items: center; justify-content: center">
{lk(n,round(208*LH[n]*(1 if n!='letter' else 1.12)),DARK,IVORY)}
</section>'''
    cells=''.join(f'<div style="display: flex; flex-direction: column; align-items: center; gap: 18px">{ic(n,p)}<span style="font-size: 20px; line-height: 24px; color: {SOFT}">{p}</span></div>' for p in (128,64,48,32,24,16))
    sizes=f'''<section style="background: {WHITE}; padding: 0 48px; box-sizing: border-box; display: flex; align-items: center; justify-content: center">
<div style="display: flex; align-items: flex-end; justify-content: center; gap: 36px">{cells}</div>
</section>'''
    tile=lambda c: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" aria-hidden="true" style="display: block; width: 112px; height: 112px; flex: none"><path d="{SQ}" fill="{c}"/></svg>'
    phone=f'''<section style="background: #BFD0E8; box-sizing: border-box; padding: 60px 0 0; display: flex; justify-content: center; overflow: hidden">
<div style="display: grid; grid-template-columns: 112px 112px 112px; column-gap: 34px; row-gap: 26px; align-content: start">
<div style="display: flex; flex-direction: column; align-items: center; gap: 12px">{tile('#DCE6F4')}<div style="height: 26px; display: flex; align-items: center">{bar(64,10,'#DCE6F4')}</div></div>
<div style="display: flex; flex-direction: column; align-items: center; gap: 12px">{ic(n,112)}<span style="font-size: 20px; line-height: 26px; font-weight: 500; color: {TEXT}">Nemwer</span></div>
<div style="display: flex; flex-direction: column; align-items: center; gap: 12px">{tile('#DCE6F4')}<div style="height: 26px; display: flex; align-items: center">{bar(72,10,'#DCE6F4')}</div></div>
{tile('#DCE6F4')}
{tile('#DCE6F4')}
{tile('#DCE6F4')}
</div>
</section>'''
    mono_=f'''<section style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr))">
<div style="background: {LAPIS}; display: flex; align-items: center; justify-content: center">{one(n,152,WHITE)}</div>
<div style="background: {WHITE}; display: flex; align-items: center; justify-content: center">{one(n,152,NAVY)}</div>
</section>'''
    b=f'''<main style="width: {W}px; height: {H}px; box-sizing: border-box; background: {WHITE}; font-family: {FONT}; display: flex; flex-direction: column">
<div style="height: 780px; display: grid; grid-template-columns: 700px 900px">
{big}
<div style="display: grid; grid-template-rows: 330px 450px">
{web}
{dark}
</div>
</div>
<div style="height: 420px; display: grid; grid-template-columns: 700px 450px 450px">
{sizes}
{phone}
{mono_}
</div>
</main>'''
    return HEAD%nm+b+TAIL%(W,H)
def preview(html):
    """same markup without the runtime, for a local look"""
    m=re.search(r'<helmet>(.*?)</helmet>(.*?)</x-dc>',html,re.S)
    return f'<!doctype html><html lang="el"><head><meta charset="utf-8">{m.group(1)}</head><body>{m.group(2)}</body></html>'
def build():
    now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    out={'Main.dc.html':overview()}
    for n in ORDER: out[FILES[n]+'.dc.html']=sheet(n)
    idx={"v":3,"createdOnFiles":{"v":1,"at":now},"title":"Λογότυπο Nemwer: τέσσερις προτάσεις","launch":{"view":"canvas"},"pages":[],
      "boards":{"Main.dc.html":{"x":0,"y":0,"w":1600,"h":1600,"title":"Τέσσερις προτάσεις"}},"order":["Main.dc.html"],"notes":{},"designSystems":[]}
    pos=[(1680,0),(3360,0),(1680,1320),(3360,1320)]
    for n,(x,y) in zip(ORDER,pos):
        f=FILES[n]+'.dc.html'; idx['boards'][f]={"x":x,"y":y,"w":1600,"h":1200,"title":NAMES[n]}; idx['order'].append(f)
    for f,h in out.items(): open('canvas/project/'+f,'w').write(h)
    json.dump(idx,open('canvas/project/canvas.json','w'),ensure_ascii=False,indent=1)
    return out
if __name__=='__main__':
    import os
    o=build(); os.makedirs('prev',exist_ok=True)
    for f,h in o.items():
        s=f.split('.')[0]; open(f'prev/{s}.html','w').write(preview(h))
        subprocess.run(['node','render.js',f'prev/{s}.html',f'prev/{s}.png','1600','1600' if s=='Main' else '1200'])
        print(f,len(h))
