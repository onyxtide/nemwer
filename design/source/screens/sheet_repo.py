from PIL import Image, ImageDraw
import pathlib,sys
S=pathlib.Path('shots_repo'); kinds={'app':(11,190),'exercises':(12,170)}
for k,(cols,w) in kinds.items():
    fs=sorted(S.glob(k+'-*.png')); h=round(w*844/390); rows=-(-len(fs)//cols); sh=Image.new('RGB',(cols*(w+8),rows*(h+8)),'#555')
    for i,f in enumerate(fs): sh.paste(Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS),((i%cols)*(w+8),(i//cols)*(h+8)))
    sh.save(f'shots_repo/sheet_{k}.jpg',quality=88)
fs=sorted(S.glob('web-*.png')); w=330; ims=[Image.open(f).convert('RGB') for f in fs]; ims=[i.resize((w,min(900,round(i.height*w/i.width)))) if i.height*w/i.width<900 else i.resize((w,round(i.height*w/i.width))).crop((0,0,w,900)) for i in ims]
sh=Image.new('RGB',(6*(w+8),2*908),'#555')
for i,im in enumerate(ims): sh.paste(im,((i%6)*(w+8),(i//6)*908))
sh.save('shots_repo/sheet_web.jpg',quality=88)
