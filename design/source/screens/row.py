import sys
from PIL import Image
out,*fs=sys.argv[1:]; ims=[Image.open(f).convert('RGB') for f in fs]; h=max(i.height for i in ims); W=sum(i.width for i in ims)+12*(len(ims)-1); o=Image.new('RGB',(W,h),(128,128,128)); x=0
for i in ims: o.paste(i,(x,0)); x+=i.width+12
o.save(out)
