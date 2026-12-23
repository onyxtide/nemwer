"""puts quick pictures on the night colour (and the day colour) side by side: python comp.py out.png a.png b.png ..."""
import sys; from PIL import Image
o,*f=sys.argv[1:]; I=[Image.open(x).convert('RGBA') for x in f]; h=max(i.height for i in I); W=sum(i.width for i in I); day='day' in o
S=Image.new('RGBA',(W,h),(227,238,250,255) if day else (11,23,48,255)); x=0
for i in I: S.alpha_composite(i,(x,h-i.height)); x+=i.width
S.convert('RGB').save(o)
