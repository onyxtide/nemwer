"""a figure on the two backgrounds: python on.py in.png out.png"""
import sys; from PIL import Image
a=Image.open(sys.argv[1]).convert('RGBA'); w,h=a.size; o=Image.new('RGB',(w*2,h))
for i,c in enumerate(('#14264A','#E3EEFA')): b=Image.new('RGBA',a.size,c); b.alpha_composite(a); o.paste(b.convert('RGB'),(w*i,0))
o.save(sys.argv[2])
