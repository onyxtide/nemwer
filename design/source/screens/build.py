"""Lays the finished screens out on the canvas. Only files that exist are listed."""
import json, os, datetime, re
PR='../../screens/pages/'
PHONE_ROWS=[('Find a subject and move through its map',['Main','Subjects','Search','Map','MapIdea']),
 ('Do a lesson',['Lesson','LessonCoin','LessonRight','LessonWrong','LessonGraph','LessonDone']),
 ('Review, and see what a lesson stands on',['Review','ReviewCard','ReviewAnswer','Sources']),
 ('Your profile, one month later',['Profile','Progress','Hints','Saved','Collection','Figure','Settings'])]
DAY_ROWS=[('The same app in the light, one tap away in the settings',[n+'Day' for n in PHONE_ROWS[0][1]]),('',[n+'Day' for n in PHONE_ROWS[1][1]]),('',[n+'Day' for n in PHONE_ROWS[2][1]]),('',[n+'Day' for n in PHONE_ROWS[3][1]])]
EX_ROWS=[('Eleven ways to answer, each with another subject',['ExChoice','ExPredict','ExNumber','ExFormula','ExFill','ExOrder']),('',['ExSort','ExLabel','ExSpot','ExExplore','ExRecall','ExTable'])]
WEB_ROWS=[('The website, also when you have been here before',['WebToday','WebSubjects','WebMap']),('',['WebLesson','WebDone','WebReview']),('',['WebSources','WebProfile','WebCollection','WebSupport'])]
WEB_DAY=[('The same website in the light',[n+'Day' for n in WEB_ROWS[0][1]]),('',[n+'Day' for n in WEB_ROWS[1][1]]),('',[n+'Day' for n in WEB_ROWS[2][1]])]
ANIMAL_ROWS=[('Stone that begins to shine',['BlockStages','BlockAnimals'])]
BLOCK_ROWS=[('Building blocks',['BlockLook','BlockSuns']),('',['BlockSigns','BlockPhones'])]
PAGES=[('app','App',PHONE_ROWS),('web','Website',WEB_ROWS),('animals','Animals',ANIMAL_ROWS),('exercises','Exercises',EX_ROWS),('blocks','Building blocks',BLOCK_ROWS),('day','App in the light',DAY_ROWS),('webday','Website in the light',WEB_DAY)]
TITLES=json.load(open('titles.json')) if os.path.exists('titles.json') else {}
NEVER_INTERACTIVE={'BlockLook','BlockSigns','BlockPhones'}
def title(n): return TITLES.get(n) or (TITLES[n[:-3]]+', in the light' if n.endswith('Day') and n[:-3] in TITLES else n)
def size(n):
    s=open(PR+n+'.dc.html').read(); m=re.search(r'"\$preview": \{"width": (\d+), "height": (\d+)\}',s); return int(m[1]),int(m[2])
def index():
    boards,order,notes={}, [], {}
    for pid,pn,rows in PAGES:
        y=0; x0=0
        if pid in('web','webday'):
            hn='WebHome'+('Day' if pid=='webday' else ''); w,h=size(hn); boards[hn+'.dc.html']=dict(x=0,y=0,w=w,h=h,title=title(hn),page=pid,is_interactive=True,expand='fill'); order.append(hn+'.dc.html'); x0=w+160
            notes[pid+'-home']=dict(x=0,y=-240,text='The first visit',kind='title1',maxW=1200,page=pid)
        for ri,(head,names) in enumerate(rows):
            names=[n for n in names if os.path.exists(PR+n+'.dc.html')]
            if not names: continue
            x=x0; hmax=0
            if head and ri: y+=240
            for n in names:
                w,h=size(n); b=dict(x=x,y=y,w=w,h=h,title=title(n),page=pid)
                if n not in NEVER_INTERACTIVE: b['is_interactive']=True
                if n.startswith('Web'): b['expand']='fill'
                if w==390 and h==844: b['radius']=44
                boards[n+'.dc.html']=b; order.append(n+'.dc.html'); x+=w+80; hmax=max(hmax,h)
            if head: notes[f'{pid}-{ri}']=dict(x=x0,y=y-240,text=head,kind='title1',maxW=max(x-x0-80,900),page=pid)
            y+=hmax+120
    return dict(v=3,createdOnFiles=dict(v=1,at='2026-12-22T23:20:00Z'),title='Nemwer app and website design',launch=dict(view='canvas',page='app'),pages=[dict(id=p,name=n) for p,n,r in PAGES if any(os.path.exists(PR+k+'.dc.html') for _,ns in r for k in ns)],boards=boards,order=order,notes=notes,designSystems=[])
def links():
    have={f[:-8] for f in os.listdir(PR) if f.endswith('.dc.html')}; bad={}
    for f in have:
        for m in set(re.findall(r'href="([A-Za-z]+)\.dc\.html',open(PR+f+'.dc.html').read())):
            if m not in have: bad.setdefault(m,[]).append(f)
    return bad
if __name__=='__main__':
    print('links to nowhere:',links())
    json.dump(index(),open(PR+'canvas.json','w'),ensure_ascii=False,indent=1); i=index(); print(len(i['boards']),'boards',[p['name'] for p in i['pages']])
