from marks import *; import word as W; import math
GOLD_L='#E0A02C'; PALE_L='#9FBBE0'
LIGHT=dict(horn=NAVY,sun=GOLD_L,gold=GOLD_L,head=LAPIS,muzzle=PALE_L,ink=NAVY,white='#FFFFFF',disc=LAPIS)
FILL={'profile':.80,'profile_small':.84,'glyph':.74,'disc':.80,'letter':.72}
TITLES={'profile':'Profile','glyph':'Horns and sun','disc':'Sun disc','letter':'Letter N'}
ORDER=['profile','glyph','disc','letter']
def tilepath(p=330,n=3.1,S=1000,steps=240):
    """rounded square whose corners ease into the sides without a visible joint, as phones draw app icons"""
    q=[]
    for i in range(steps+1):
        t=math.pi/2*(1-i/steps); x=abs(math.cos(t))**(2/n); y=abs(math.sin(t))**(2/n)
        q.append((S-p+p*x,p-p*y))
    C=fit(np.array(q),.08,np.array([1.0,0]),np.array([0,-1.0]))
    o=''
    for k in range(4):
        def T(e):
            for _ in range(k): e=(S-e[1],e[0])
            return e
        s=T(tuple(C[0][0])); o+=('M' if k==0 else 'L')+fmt(s[0])+' '+fmt(s[1])
        for c in C: o+='C'+' '.join(fmt(z) for e in c[1:] for z in T(tuple(e)))
    return o+'Z'
SQ=tilepath()
def mono(name):
    """one flat colour: everything that is ink becomes a hole"""
    if not name.startswith('profile'):
        u=''.join(d for _,d in MARKS[name]); return [u]
    M=MARKS[name]; head=union(M[2][1],M[3][1])
    for r,d in M:
        if r=='ink': head=diff(head,d)
    return [M[0][1],M[1][1],head]+[d for r,d in M if r in('white','gold')]
def place(name,box,theme=DARK,fill=None,one=None,align='center'):
    """group transform that fits mark into box=(x,y,w,h)"""
    x0,y0,x1,y1=bbox(name); X,Y,Wd,H=box; f=fill or 1
    s=min(Wd*f/(x1-x0),H*f/(y1-y0))
    tx=X+Wd/2-s*(x0+x1)/2; ty=Y+H/2-s*(y0+y1)/2
    if align=='left': tx=X-s*x0
    g=f'translate({tx:.2f} {ty:.2f}) scale({s:.4f})'
    if one: inner=''.join(f'<path d="{d}" fill="{one}"/>' for d in mono(name))
    else: inner=''.join(f'<path d="{d}" fill="{theme[r]}"/>' for r,d in MARKS[name])
    return f'<g transform="{g}">{inner}</g>',s,(x1-x0)*s
def svgwrap(inner,w,h,extra='',title=None):
    t=f'<title>{title}</title>' if title else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fmt(w)} {fmt(h)}" {extra}>{t}{inner}</svg>'
def icon(name,bg=NAVY,theme=DARK,shape='squircle',extra='',one=None,sm=False):
    b={'squircle':f'<path d="{SQ}" fill="{bg}"/>','circle':f'<circle cx="500" cy="500" r="500" fill="{bg}"/>','square':f'<rect width="1000" height="1000" fill="{bg}"/>'}[shape]
    f=FILL[name]*(0.80 if shape=='circle' else 1)
    return svgwrap(b+place(name,(0,0,1000,1000),theme,f,one)[0],1000,1000,extra)
WD,WWID=W.word('wave',ecut='angled',rkind='s'); WORD=''.join(WD)
def lockup(name,theme=DARK,ink=IVORY,extra='',H=1000,parts=False):
    """mark + name, both on one optical centre line"""
    if name=='letter':
        # the horned N is the first letter of the name; the other letters take its stem weight
        em,ew=W.word('wave',ecut='angled',rkind='s',letters='emwer')
        x0,y0,x1,y1=bbox('letter'); base=y1
        g1=''.join(f'<path d="{d}" fill="{theme[r]}"/>' for r,d in MARKS['letter'])
        k=1.0
        gx=752+64            # right edge of the N stem, plus the same gap the N has in the plain name
        g=f'<g transform="translate({-x0} {-y0})">{g1}<g transform="translate({gx} {base}) scale({k:.3f})"><path d="{"".join(em)}" fill="{ink}"/></g></g>'
        w,h=gx-x0+ew*k,y1-y0+12*k
        return svgwrap(g,w,h,extra)
    s=H/ (bbox(name)[3]-bbox(name)[1])
    g,s,w=place(name,(0,0,4000,H),theme,align='left')
    if name=='profile': cap=H*.40; by=H*.60+cap*.5; gap=H*.13
    elif name=='glyph': cap=H*.46; by=H*.5+cap*.5;  gap=H*.20
    else:               cap=H*.46; by=H*.5+cap*.5;  gap=H*.20
    k=cap/700
    return svgwrap(g+f'<path transform="translate({w+gap:.1f} {by:.1f}) scale({k:.4f})" d="{WORD}" fill="{ink}"/>',w+gap+WWID*k,H,extra)
if __name__=='__main__':
    import subprocess
    h='<body style="margin:0;background:#cfcfcf;font:14px sans-serif;padding:20px"><div style="display:grid;grid-template-columns:repeat(4,440px);gap:24px">'
    for n in ORDER:
        h+=f'<div><div style="width:440px">{icon(n)}</div>'
        h+=f'<div style="background:{NAVY};padding:36px 40px;margin-top:16px;height:110px;display:flex;align-items:center">{lockup(n,extra="height=110")}</div>'
        h+=f'<div style="background:#fff;padding:36px 40px;height:110px;display:flex;align-items:center">{lockup(n,LIGHT,NAVY,extra="height=110")}</div>'
        h+=f'<div style="display:flex;gap:14px;margin-top:14px"><div style="width:130px">{icon(n,shape="circle")}</div><div style="width:130px;height:130px;background:#fff">{svgwrap(place(n,(0,0,1000,1000),fill=.8,one=NAVY)[0],1000,1000)}</div><div style="width:130px;height:130px;background:{LAPIS}">{svgwrap(place(n,(0,0,1000,1000),fill=.8,one="#fff")[0],1000,1000)}</div></div></div>'
    h+='</div></body>'
    open('kit.html','w').write(h)
    subprocess.run(['node','render.js','kit.html','kit.png','1880','1060'])
