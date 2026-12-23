"""Vector files of all four directions, kept until one is chosen."""
from kit import *; import os,sys,xml.dom.minidom
OUT=sys.argv[1]
DIR={'profile':'profile','glyph':'bull-and-sun','disc':'sun-disc','letter':'letter-n'}
for n,d in DIR.items():
    os.makedirs(f'{OUT}/{d}',exist_ok=True)
    f={'app-icon.svg':icon(n,shape='square'),'logo-on-dark.svg':lockup(n,DARK,IVORY),'logo-on-light.svg':lockup(n,LIGHT,NAVY),
       'mark-one-colour.svg':svgwrap(place(n,(0,0,1000,1000),fill=.9,one=NAVY)[0],1000,1000)}
    if n=='profile': f['app-icon-small.svg']=icon('profile_small',shape='square')
    for k,s in f.items():
        s=s.replace('" >','">'); xml.dom.minidom.parseString(s); open(f'{OUT}/{d}/{k}','w').write(s+'\n')
