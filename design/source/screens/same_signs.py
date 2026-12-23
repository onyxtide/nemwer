"""are the signs in the repository the same as on the screens?"""
import re, signs as SG, kit, pathlib
R=pathlib.Path(__file__).resolve().parents[2]; d=lambda s: sorted(re.findall(r'\sd="([^"]+)"|<circle ([^>]*?)/?>',s))
norm=lambda s: sorted([a or tuple(sorted(re.findall(r'(c[xy]|r)="([^"]+)"',b))) for a,b in d(s)],key=str); bad=0
for n in SG.S:
    for on,f in ((True,f'signs/{n}.svg'),(False,f'signs/new/{n}.svg')):
        a,b=norm(SG.svg(n,started=on)),norm((R/f).read_text())
        if a!=b: bad+=1; print('differs',f,[x for x in a if x not in b][:2],[x for x in b if x not in a][:2])
for k,f in dict(new='new',ready='ready',part='half-way',learned='learned',fading='sinking',mastered='mastered').items():
    a,b=norm(kit.sun(k)),norm((R/f'icons/suns/{f}.svg').read_text())
    if a!=b: bad+=1; print('differs sun',f,a,b)
for n in ('today','subjects','review','profile'):
    for on in (0,1):
        a,b=norm(kit.icon(n,on)),norm((R/f'icons/menu/{n}{"-open" if on else ""}.svg').read_text())
        if a!=b: bad+=1; print('differs menu',n,on,[x for x in a if x not in b][:2],[x for x in b if x not in a][:2])
print('different files:',bad)
