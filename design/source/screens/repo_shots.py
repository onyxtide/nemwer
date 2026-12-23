"""take the pictures of every screen for the repository, in groups so the pages do not fight for the processor"""
import json, subprocess, sys, pathlib, concurrent.futures as cf
APP=dict(Main='today',Subjects='subjects',Search='search',Map='map',MapIdea='map-idea',Lesson='lesson',LessonCoin='lesson-picture',LessonRight='lesson-right',LessonWrong='lesson-not-quite',LessonGraph='lesson-graph',LessonDone='lesson-finished',Review='review',ReviewCard='review-card',ReviewAnswer='review-answer',Sources='sources',Collection='animals',Figure='animal',Profile='profile',Progress='profile-progress',Hints='profile-hints',Saved='profile-saved',Settings='settings')
EX=dict(ExChoice='choice',ExPredict='predict',ExNumber='number',ExFormula='formula',ExFill='fill',ExOrder='order',ExSort='sort',ExLabel='label',ExSpot='spot',ExExplore='explore',ExRecall='recall',ExTable='table')
WEB=dict(WebHome='home',WebSubjects='subjects',WebToday='today',WebMap='map',WebLesson='lesson',WebDone='lesson-finished',WebReview='review',WebSources='sources',WebProfile='profile',WebCollection='animals',WebSupport='support')
P=pathlib.Path('shots_repo'); P.mkdir(exist_ok=True); jobs=[]
for d,kind in ((APP,'app'),(EX,'exercises')):
    for k,n in d.items(): jobs.append(dict(out=f'shots_repo/{kind}-{n}.png',w=390,h=844,s=2,file=f'{k}.dc.html',wait=500))
for k,n in WEB.items(): jobs.append(dict(out=f'shots_repo/web-{n}.png',w=1280,h=900,s=2,file=f'{k}.dc.html',full=True,wait=700))
for k in ('Main','Map','LessonRight','Profile'): jobs.append(dict(out=f'shots_repo/light-{APP[k]}.png',w=390,h=844,s=2,file=f'{k}Day.dc.html',wait=500))
jobs.append(dict(out='shots_repo/light-web-home.png',w=1280,h=900,s=2,file='WebHomeDay.dc.html',full=True,wait=700))
for k,n,w,h in (('BlockLook','look',1280,1134),('BlockSuns','suns',1280,1400),('BlockSigns','signs',1280,990),('BlockAnimals','animals',1280,1890),('BlockStages','stages',1280,1480),('BlockPhones','android',1440,1040)): jobs.append(dict(out=f'shots_repo/boards-{n}.png',w=w,h=h,s=2,file=f'{k}.dc.html',full=True,wait=700))
if __name__=='__main__':
    groups=[jobs[i::8] for i in range(8)]
    def run(i):
        f=f'shots_repo/jobs{i}.json'; open(f,'w').write(json.dumps(groups[i])); return subprocess.run(['node','look.js',f],capture_output=True,text=True)
    with cf.ThreadPoolExecutor(3) as ex:
        for r in ex.map(run,range(8)): print(r.stdout[-1500:],r.stderr[-400:])
