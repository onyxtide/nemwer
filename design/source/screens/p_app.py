"""Phone screens: Today, Subjects, Search, Map."""
from kit import *
import lesson_data as LD
_QM=next(s for s in LD.INDEX['subjects'] if s['id']=='quantum-mechanics')['units'][0]
CAT_MIN=LD.LESSON['minutes']; CAT_GOAL=LD.curl(LD.LESSON['goal'])
CHK_TITLE=LD.curl(_QM['checkpoint']['title']); CHK_GOAL=LD.curl(_QM['checkpoint']['goal'])
P={}   # name -> (html, w, h)
def add(n,html_,w=390,h=844): P[n]=(html_,w,h); open(f'../../screens/pages/{n}.dc.html','w').write(html_)

def today(t=L,sfx=''):
    S=.42; W=round(640*S); X=(390-W)//2; TOP=156
    body=f'''<div style="{PHONE}background:var(--sky)">
<header style="position:absolute;left:24px;right:24px;top:62px">
<h1 style="{H}font-size:30px;line-height:35px">{{{{ head }}}}</h1>
<p style="margin:6px 0 0;font-size:16px;color:var(--soft)">{{{{ sub }}}}</p>
</header>
{horizon(446)}
<div role="img" aria-label="{{{{ pic }}}}" style="position:absolute;left:{X}px;top:{TOP}px;width:{W}px;height:{round(860*S)}px">
<img src="{asset('bull-sun.webp')}" alt="" style="position:absolute;left:{(320-130)*S:.0f}px;top:0;width:{260*S:.0f}px;height:{260*S:.0f}px;transform:translateY({{{{ sunY }}}}px);transition:transform 1.4s cubic-bezier(.2,.8,.2,1)">
<img src="{asset('bull-front.webp')}" alt="" style="position:absolute;inset:0;width:100%;height:100%">
</div>
<main style="position:absolute;left:24px;right:24px;top:528px;display:flex;flex-direction:column;gap:12px">
<div style="display:flex;align-items:center;gap:14px">
{sign('quantum-mechanics',46)}
<div style="flex:1;min-width:0"><h2 style="margin:0;font-size:20px;line-height:25px;font-weight:650">The cat in the box</h2>
<p style="margin:0;font-size:15px;line-height:21px;color:var(--soft)">Quantum mechanics, {CAT_MIN} minutes</p></div>
</div>
{btn('Start','Lesson'+sfx+'.dc.html')}
<a href="Review{sfx}.dc.html" style="display:flex;align-items:center;gap:12px;min-height:52px;color:var(--ink);text-decoration:none">
<span style="display:flex;gap:0">{sun('fading',26)}{sun('fading',26)}{sun('fading',26)}</span>
<span style="flex:1;font-size:16px;line-height:21px">3 ideas are sinking<br><span style="color:var(--action);font-weight:600">Lift them in 2 minutes</span></span>
</a>
</main>
{tabbar('today',sfx)}
</div>'''
    logic='''const n = Math.max(0, Math.min(3, Math.round(this.props.done ?? 2)));
return {
  head: ['Three ideas and the sun is up', 'Two more ideas and the sun is up', 'One more idea and the sun is up', 'The sun is up. That was your day.'][n],
  sub: n + ' of 3 ideas today, the goal you chose',
  pic: 'The Nemwer bull. The sun between its horns is ' + ['still down', 'just showing', 'half up', 'all the way up'][n],
  sunY: [197, 111, 71, 24][n]
};'''
    return page('Today',body,logic,props={'done':{'editor':'range','default':2,'min':0,'max':3,'step':1,'section':'Ideas finished today'}},t=t)

STARTED={'quantum-mechanics','cell-biology','mathematics','astrophysics'}
def subj_tile(n,sfx=''):
    href=('Map' if n=='quantum-mechanics' else 'Map')+sfx+'.dc.html'
    return f'<a href="{href}" style="display:flex;flex-direction:column;align-items:flex-start;gap:8px;min-height:92px;color:var(--ink);text-decoration:none;font-size:15px;line-height:19px;font-weight:550">{sign(n,50,n in STARTED)}<span>{SG.NAMES[n]}</span></a>'
IDEAS=[('Why sunsets are red','physics','Foundations'),('Light comes in packets','quantum-mechanics','Foundations'),('How leaves catch light','botany','Foundations'),('How the eye turns light into signals','neuroscience','Core'),('What starlight says about a star','astrophysics','Core'),('Fish that make their own light','marine-biology','Foundations'),('Light and shifted colours: the Doppler effect','physics','Core'),('Lighthouses in space: pulsars','astrophysics','Advanced'),
 ('The cat in the box','quantum-mechanics','Foundations'),('How a catalyst saves energy','chemistry','Core'),('Cells and how they divide','cell-biology','Foundations'),('Slopes: how fast things change','mathematics','Foundations'),('How DNA is copied','genetics','Core'),('What a receptor does','pharmacology','Core'),('Why the heart has four rooms','medicine','Foundations'),('Reading a strand of DNA by computer','bioinformatics','Core')]
def subjects(q='',t=L,sfx=''):
    allv=[('All',None)]+SG.AREAS
    chips=''.join(f'<button type="button" onClick="{{{{ a{i}.pick }}}}" aria-pressed="{{{{ a{i}.on }}}}" style="flex:none;height:48px;padding:0 16px;border:0;border-radius:24px;font-size:15px;font-weight:600;cursor:pointer;color:{{{{ a{i}.c }}}};background:{{{{ a{i}.b }}}}">{n}</button>' for i,(n,_) in enumerate(allv))
    groups=''.join(f'<sc-if value="{{{{ show{i+1} }}}}" hint-placeholder-val="{{{{ true }}}}">{"".join(subj_tile(n,sfx) for n in ns)}</sc-if>' for i,(a,ns) in enumerate(SG.AREAS))
    icons=''.join(f'<sc-if value="{{{{ r.is.{n.replace("-","_")} }}}}" hint-placeholder-val="{{{{ false }}}}">{sign(n,40)}</sc-if>' for n in sorted({i[1] for i in IDEAS}))
    body=f'''<div style="{PHONE}background:var(--ground)">
<div style="position:absolute;inset:0;overflow-y:auto;overflow-x:hidden;scrollbar-width:none">
<header style="background:var(--sky);padding:62px 24px 34px">
<h1 style="{H}font-size:34px;line-height:40px">What do you want to know?</h1>
<div style="position:relative;margin-top:16px;color:var(--soft)"><label for="q" style="position:absolute;left:18px;top:15px">{ic('search',24)}<span style="position:absolute;width:1px;height:1px;overflow:hidden">Search subjects and ideas</span></label>
<input id="q" type="search" value="{{{{ q }}}}" onInput="{{{{ type }}}}" placeholder="A word, an idea, a subject" autocomplete="off" style="width:100%;height:54px;box-sizing:border-box;border:0;border-radius:27px;padding:0 20px 0 52px;font-size:17px;color:var(--ink);background:var(--ground)"></div>
</header>
<div style="position:relative;margin-top:-22px;height:22px;background:var(--ground);border-radius:50% 50% 0 0 / 22px 22px 0 0"></div>
<sc-if value="{{{{ browsing }}}}" hint-placeholder-val="{{{{ true }}}}"><div role="group" aria-label="Areas" style="display:flex;gap:4px;overflow-x:auto;padding:0 16px 18px;scrollbar-width:none">{chips}</div><main style="padding:0 24px 120px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px 14px">{groups}</main></sc-if>
<sc-if value="{{{{ searching }}}}" hint-placeholder-val="{{{{ false }}}}"><main style="padding:4px 24px 120px">
<p role="status" style="margin:0 0 6px;font-size:16px;color:var(--soft)">{{{{ found }}}}</p>
<sc-for list="{{{{ results }}}}" as="r" hint-placeholder-count="4"><a href="{'Lesson'+sfx}.dc.html" style="display:flex;align-items:center;gap:14px;min-height:68px;color:var(--ink);text-decoration:none;border-bottom:1px solid var(--line)">{icons}<span style="flex:1;min-width:0"><span style="display:block;font-size:17px;line-height:22px;font-weight:600">{{{{ r.t }}}}</span><span style="display:block;font-size:14px;line-height:20px;color:var(--soft)">{{{{ r.sub }}}}</span></span></a></sc-for>
</main></sc-if>
</div>
{tabbar('subjects',sfx)}
</div>'''
    pre='const IDEAS = '+json.dumps([[a,b,SG.NAMES[b],c] for a,b,c in IDEAS],ensure_ascii=False)+';'
    keys=json.dumps(sorted({i[1].replace('-','_') for i in IDEAS}))
    logic='''const q = this.state.q ?? this.props.q ?? '', k = q.trim().toLowerCase();
const hit = k ? IDEAS.filter((i) => (i[0] + ' ' + i[2]).toLowerCase().includes(k)) : [];
const subjects = new Set(hit.map((i) => i[1])).size;
const v = {
  q, type: (e) => this.setState({ q: e.target.value }), browsing: !k, searching: !!k,
  found: hit.length ? hit.length + (hit.length === 1 ? ' idea' : ' ideas') + ' in ' + subjects + (subjects === 1 ? ' subject' : ' subjects') : 'Nothing yet for "' + q.trim() + '". Try a simpler word.',
  results: hit.map((i) => ({ t: i[0], sub: i[2] + ', ' + i[3].toLowerCase(), is: Object.fromEntries(KEYS.map((n) => [n, n === i[1].replace('-', '_')])) }))
};
const area = this.state.area || 0;
[0, 1, 2, 3, 4, 5, 6].forEach((i) => { const on = area === i; v['a' + i] = { on, pick: () => this.setState({ area: i }), c: on ? 'var(--ink)' : 'var(--soft)', b: on ? 'var(--sky)' : 'transparent' }; v['show' + i] = !area || on; });
return v;'''.replace('KEYS',keys)
    return page('Search' if q else 'Subjects',body,logic,state=json.dumps({'q':q or None}).replace('"q"','q'),pre=pre,t=t)

NODES={ # id: x, y, state, title, minutes, builds on, leads to, goal
 'powers':(66,56,'learned','Powers',6,'Nothing. You can start here.','The cat in the box','Multiplying a number by itself, and undoing it. From Mathematics.'),
 'packets':(195,34,'learned','Light comes in packets',7,'Nothing. You can start here.','Electrons make waves','Light arrives in single packets, and one packet is enough to notice.'),
 'waves':(324,56,'fading','Electrons make waves',8,'Light comes in packets','Which slit did it take?','Things we call particles can bend around corners like waves.'),
 'cat':(112,216,'ready','The cat in the box',CAT_MIN,'Powers, Light comes in packets','Measuring twice, Why big things look ordinary',CAT_GOAL),
 'slit':(278,216,'ready','Which slit did it take?',9,'Electrons make waves','The limit on knowing','Watching a particle changes the pattern it makes.'),
 'twice':(66,398,'new','Measuring twice',6,'The cat in the box','Checkpoint','Check the same thing again and you find the same answer.'),
 'big':(195,410,'new','Why big things look ordinary',10,'The cat in the box','Checkpoint','Air and light keep checking everything around us.'),
 'limit':(324,398,'new','The limit on knowing',10,'Which slit did it take?','Checkpoint','Place and speed cannot both be sharp.')}
EDGES=[('powers','cat'),('packets','cat'),('packets','slit'),('waves','slit'),('cat','twice'),('cat','big'),('slit','limit'),('slit','big'),('twice','chk'),('big','chk'),('limit','chk')]
NEXT=[('Waves and chances',7),('Spin',6),('Atoms and their colours',9),('Particles that know each other',6)]
LINES=dict(powers=1,packets=2,waves=2,cat=1,slit=2,twice=1,big=2,limit=2)
def edges(pos):
    o=''
    for a,b in EDGES:
        x1,y1=pos[a]; x2,y2=pos[b]; y1+=(34 if a in('cat','slit') else 24)+10+18*LINES[a]; y2-=30 if b!='chk' else 40; m=(y1+y2)/2; o+=f'<path d="M{x1} {y1}C{x1} {m:.0f} {x2} {m:.0f} {x2} {y2}"/>'
    return o
def map_(open_='',t=L,sfx=''):
    pos={k:(v[0],v[1]) for k,v in NODES.items()}; pos['chk']=(195,566)
    nodes=''
    for k,(x,y,st,ti,mi,bo,le,go) in NODES.items():
        big=st=='ready'; r=34 if big else 24; w=132 if big else 112
        ring=sun(st,2*r) if not big else f'<span style="width:68px;height:68px;display:flex;align-items:center;justify-content:center"><span style="width:42px;height:42px;border-radius:50%;border:5px solid var(--action);background:var(--sky)"></span></span>'
        nodes+=f'''<button type="button" onClick="{{{{ pick.{k} }}}}" aria-label="{ti}, {dict(learned='you know this',fading='sinking, time to review',ready='ready to start',new='not started')[st]}" style="position:absolute;left:{x-w//2}px;top:{y-r}px;width:{w}px;border:0;padding:0;background:none;color:var(--ink);cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:4px;font-size:{15 if big else 14}px;line-height:18px;font-weight:{650 if big else 500};text-align:center">{ring}<span style="text-wrap:balance">{ti}</span></button>'''
    horns=T([(6,8),(5,24),(15,37),(32,43),(49,37),(59,24),(58,8)],1.2,5.4,8,10.4,8,5.4,1.2)
    levels=''.join(f'<button type="button" onClick="{{{{ lv{i} }}}}" aria-pressed="{{{{ on{i} }}}}" style="flex:none;height:48px;padding:0 13px;border:0;border-radius:24px;font-size:15px;font-weight:600;cursor:pointer;color:{{{{ lc{i} }}}};background:{{{{ lb{i} }}}}">{n}</button>' for i,n in enumerate(['Foundations','Core','Advanced','Expert']))
    nxt=''.join(f'<a href="#" style="display:flex;flex-direction:column;gap:4px;min-height:48px;justify-content:center;color:var(--ink);text-decoration:none"><span style="font-size:17px;font-weight:600">{n}</span><span role="img" aria-label="{c} ideas, not started" style="display:flex;margin-left:-3px">{sun("new",22)*c}</span></a>' for n,c in NEXT)
    body=f'''<div style="{PHONE}background:var(--ground)">
<div style="position:absolute;inset:0;overflow-y:auto;overflow-x:hidden;scrollbar-width:none">
<div style="position:relative;background:var(--sky);height:526px;overflow:hidden">
<header style="padding:52px 12px 0;display:flex;align-items:center;gap:4px"><a href="Subjects{sfx}.dc.html" aria-label="Back to all subjects" style="width:48px;height:48px;display:flex;align-items:center;justify-content:center;color:var(--ink)">{ic('back')}</a>{sign('quantum-mechanics',38)}<h1 style="{H}font-size:24px;line-height:30px;margin-left:8px">Quantum mechanics</h1></header>
<div role="group" aria-label="Level" style="display:flex;gap:0;padding:4px 16px 0">{levels}</div>
<div style="padding:14px 104px 0 24px"><h2 style="margin:0;font-size:19px;line-height:24px;font-weight:650">A first look at the quantum world</h2><p style="margin:4px 0 0;font-size:15px;line-height:21px;color:var(--soft);text-wrap:pretty">You know 3 of 8 ideas. Five more and the cat is complete.</p></div>
<img src="{asset('cat-stone-375.webp')}" alt="The cat of this chapter. Three eighths of the raw stone are polished." style="position:absolute;right:20px;top:158px;width:70px">
</div>
<div style="position:relative;height:662px;margin-top:-264px">
{horizon(238,h=440,curve=44,over=40)}
<svg width="390" height="662" viewBox="0 0 390 662" fill="none" stroke="var(--line)" stroke-width="2" aria-hidden="true" style="position:absolute;inset:0">{edges(pos)}</svg>
{nodes}
<button type="button" onClick="{{{{ pick.chk }}}}" aria-label="Checkpoint: {CHK_TITLE} Completes the cat." style="position:absolute;left:85px;top:532px;width:220px;border:0;padding:0;background:none;color:var(--ink);cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:2px;font-size:15px;line-height:19px;font-weight:600"><svg width="66" height="60" viewBox="0 0 64 58" aria-hidden="true"><path d="{horns}" fill="var(--edge)"/><circle cx="32" cy="18" r="8.6" fill="var(--ground)" stroke="var(--edge)" stroke-width="2.6"/></svg><span>{CHK_TITLE}</span><span style="font-weight:450;font-size:14px;color:var(--soft)">Checkpoint, completes the cat</span></button>
</div>
<div style="padding:26px 24px 124px;display:flex;flex-direction:column;gap:16px"><h2 style="margin:0;font-size:16px;font-weight:550;color:var(--soft)">After this</h2>{nxt}</div>
</div>
<sc-if value="{{{{ closed }}}}" hint-placeholder-val="{{{{ {'false' if open_ else 'true'} }}}}">{tabbar('subjects',sfx)}</sc-if>
<sc-if value="{{{{ open }}}}" hint-placeholder-val="{{{{ {'true' if open_ else 'false'} }}}}"><section role="dialog" aria-label="{{{{ n.t }}}}" style="position:absolute;left:0;right:0;bottom:0;padding:26px 24px 34px;background:var(--panel);box-shadow:0 0 0 1px var(--line),0 -10px 34px rgba(11,23,48,.14);border-radius:26px 26px 0 0">
<div style="display:flex;align-items:flex-start;gap:12px"><h2 style="{H}flex:1;font-size:25px;line-height:30px">{{{{ n.t }}}}</h2><button type="button" onClick="{{{{ shut }}}}" aria-label="Close" style="width:48px;height:48px;margin:-10px -12px 0 0;border:0;background:none;color:var(--soft);cursor:pointer;display:flex;align-items:center;justify-content:center">{ic('close')}</button></div>
<p style="margin:4px 0 0;font-size:15px;line-height:21px;color:var(--soft)">{{{{ n.st }}}}</p>
<p style="margin:10px 0 14px;font-size:17px;line-height:25px">{{{{ n.goal }}}}</p>
<dl style="margin:0 0 18px;display:grid;grid-template-columns:auto 1fr;gap:4px 14px;font-size:15px;line-height:21px"><dt style="color:var(--soft)">Takes</dt><dd style="margin:0">{{{{ n.min }}}}</dd><dt style="color:var(--soft)">Builds on</dt><dd style="margin:0">{{{{ n.on }}}}</dd><dt style="color:var(--soft)">Leads to</dt><dd style="margin:0">{{{{ n.to }}}}</dd></dl>
{btn('{{ n.go }}','Lesson'+sfx+'.dc.html')}
{btn('I already know this',on='shut',kind='plain',extra='width:100%;min-height:48px;margin-top:4px;font-size:16px;')}
</section></sc-if>
</div>'''
    pre='const N = '+json.dumps({**{k:dict(t=v[3],min=f'{v[4]} minutes',on=v[5],to=v[6],goal=v[7],st={'learned':'You know this','fading':'Sinking. You last saw it 9 days ago','ready':'Ready when you are','new':'Not started. You can still open it'}[v[2]],go={'learned':'Do it again','fading':'Refresh it','ready':'Start','new':'Start anyway'}[v[2]]) for k,v in NODES.items()},'chk':dict(t=CHK_TITLE,min='10 minutes',on='All 8 ideas of this chapter',to='Waves and chances. The cat is complete',st='Checkpoint of this chapter',goal=CHK_GOAL,go='Start anyway')},ensure_ascii=False)+';'
    logic='''const s = this.state, pick = {};
Object.keys(N).forEach((k) => { pick[k] = () => this.setState({ open: k }); });
const v = { pick, open: !!s.open, closed: !s.open, n: N[s.open] || N.cat, shut: () => this.setState({ open: '' }) };
[0, 1, 2, 3].forEach((i) => { const on = s.level === i; v['on' + i] = on; v['lv' + i] = () => this.setState({ level: i }); v['lc' + i] = on ? 'var(--ink)' : 'var(--soft)'; v['lb' + i] = on ? 'var(--ground)' : 'transparent'; });
return v;'''
    return page('Map of quantum mechanics',body,logic,state=f"{{ open: '{open_}', level: 0 }}",pre=pre,t=t)
if __name__=='__main__':
    for t,x in LOOKS: add('Main'+x,today(t=t,sfx=x)); add('Subjects'+x,subjects(t=t,sfx=x)); add('Search'+x,subjects('light',t=t,sfx=x)); add('Map'+x,map_(t=t,sfx=x)); add('MapIdea'+x,map_('cat',t=t,sfx=x))
