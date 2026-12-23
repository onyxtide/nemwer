"""The owner's own edit of the Progress screen, with nothing changed but the menu and the size of the back button."""
import re, kit as K
s=open('edited/Progress.html').read()
nav=K.theme(K.tabbar('profile',''),K.D).replace('<nav aria-label="Main" style="position','<nav aria-label="Main" style="z-index:2;position',1)
s,n=re.subn(r'<nav aria-label="Main".*?</nav>',lambda m:nav,s,flags=re.S); assert n==1,n
a='aria-label="Back to your profile" style="flex:none;width:44px;height:44px;'; assert s.count(a)==1; s=s.replace(a,a.replace('44px','48px'))
b='font-size:30px;line-height:35px;margin-top:2px">Your progress'; assert s.count(b)==1; s=s.replace(b,b.replace('margin-top:2px','margin-top:-2px'))
open('../../screens/pages/Progress.dc.html','w').write(s); print(len(s))
