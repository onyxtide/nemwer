"""The profile: your animals and suns, progress, hints, saved things, settings. Phone."""
from exkit import *
from p_app import add, PHONE
from p_lesson import SCROLL
import math
def back(to,label,sfx=''): return f'<a href="{to}{sfx}.dc.html" aria-label="{label}" style="flex:none;width:48px;height:48px;margin-left:-12px;display:flex;align-items:center;justify-content:center;color:var(--ink)">{ic("back")}</a>'
def top(title,sub='',to='Profile',label='Back to your profile',sfx=''):
    return f'<header style="background:var(--sky);padding:52px 24px 0">{back(to,label,sfx)}<h1 style="{H}font-size:30px;line-height:35px;margin-top:-2px">{title}</h1>'+(f'<p style="margin:6px 0 0;font-size:16px;line-height:23px;color:var(--soft);text-wrap:pretty">{sub}</p>' if sub else '')+'</header>'
def edge(h=34): return f'<div aria-hidden="true" style="overflow:hidden;background:var(--sky);height:{h}px"><div style="height:{h*2}px;margin:0 -70px;background:var(--ground);border-radius:50% 50% 0 0 / {h}px {h}px 0 0"></div></div>'
def sheet(body,tab='profile',sfx='',extra=''): return f'<div style="{PHONE}background:var(--ground)"><div style="position:absolute;inset:0;{SCROLL}">{body}</div>{extra}{tabbar(tab,sfx)}</div>'
SEC='margin:0;font-size:20px;line-height:26px;font-weight:650'
SOFT='margin:0;font-size:15px;line-height:21px;color:var(--soft)'
# ---------------------------------------------------------------- the profile itself
# 32 ideas on three arches, the way the sun crosses the sky; the last three are sinking
def arch_(n,x0,x1,y,dip): return [(x0+(x1-x0)*i/(n-1), y+dip*((x0+(x1-x0)*i/(n-1)-195)/((x1-x0)/2))**2) for i in range(n)]
ARCH=arch_(15,20,370,128,62)+arch_(10,76,314,152,38)+arch_(7,126,264,175,16)
SINK={12,13,14}
def sky_(w=390):
    s=''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.6" fill="var(--gold)"/>' for k,(x,y) in enumerate(ARCH) if k not in SINK)
    s+=''.join(f'<path d="M{ARCH[k][0]-5.6:.1f} {ARCH[k][1]-.4:.1f}A5.6 5.6 0 0 1 {ARCH[k][0]+5.6:.1f} {ARCH[k][1]-.4:.1f}Z" fill="var(--gold)"/><path d="M{ARCH[k][0]-5:.1f} {ARCH[k][1]+1.8:.1f}A5.2 5.2 0 0 0 {ARCH[k][0]+5:.1f} {ARCH[k][1]+1.8:.1f}" fill="none" stroke="var(--edge)" stroke-width="1.6" stroke-linecap="round"/>' for k in SINK)
    return f'<svg viewBox="0 0 {w} 400" width="{w}" height="400" aria-hidden="true" style="position:absolute;left:0;top:0">{s}</svg>'
def row(href,icon,t,sub,sfx): return f'<li><a href="{href}{sfx}.dc.html" style="display:flex;align-items:center;gap:16px;min-height:64px;color:var(--ink);text-decoration:none"><span style="flex:none;color:var(--action)">{ic(icon,27,2)}</span><span style="flex:1;min-width:0"><span style="display:block;font-size:18px;line-height:23px;font-weight:650">{t}</span><span style="display:block;font-size:15px;line-height:20px;color:var(--soft)">{sub}</span></span><span style="color:var(--soft)">{ic("more",20,2.4)}</span></a></li>'
def profile(t=L,sfx=''):
    body=f'''<div style="{PHONE}background:var(--sky)">
<header style="position:absolute;z-index:2;left:24px;right:12px;top:58px;display:flex;align-items:flex-start"><div style="flex:1"><h1 style="{H}font-size:30px;line-height:35px">Alex</h1><p style="margin:2px 0 0;font-size:16px;line-height:22px;color:var(--soft)">32 ideas in your sky, 3 are sinking</p></div><a href="Settings{sfx}.dc.html" aria-label="Settings" style="width:48px;height:48px;margin-top:-2px;display:flex;align-items:center;justify-content:center;color:var(--ink)">{ic('set',26)}</a></header>
{sky_()}{horizon(372,h=560,curve=50)}
<a href="Collection{sfx}.dc.html" aria-label="Your animals: the Nemwer bull, Schrödinger’s cat, and a rabbit of stone that is half polished" style="position:absolute;left:0;right:0;top:204px;height:226px">
<img src="{asset('stone-bull.webp')}" alt="" style="position:absolute;left:-16px;bottom:14px;width:168px"><img src="{asset('stone-rabbit-half.webp')}" alt="" style="position:absolute;right:-6px;bottom:6px;width:136px"><img src="{asset('cat-live.webp')}" alt="" style="position:absolute;left:73px;bottom:-8px;width:238px"></a>
<main style="position:absolute;left:24px;right:20px;top:444px"><ul style="margin:0;padding:0;list-style:none">
{row('Progress','rise','Progress','32 ideas in 9 subjects',sfx)}{row('Hints','lamp','Hints','Two ideas you mix up, and 3 to retry',sfx)}{row('Saved','save','Saved','8 things, 3 of them to remember',sfx)}{row('Collection','flag','Animals','The cat is complete, the rabbit halfway',sfx)}
</ul></main>{tabbar('profile',sfx)}</div>'''
    return page('Profile',body,t=t)
# ---------------------------------------------------------------- progress
FULL={2,3,5,6,9,10,12,13,16,17,19,20,22}; HALF={7,8,14,21}
SUBJ=[('quantum-mechanics','llllllll'),('mathematics','lllff.....'),('physics','lllll......'),('cell-biology','lllf......'),('genetics','lll......'),('astrophysics','ll.......'),('botany','ll......'),('chemistry','ll.........'),('agriculture','l.......')]
assert sum(len(p.replace('.','')) for _,p in SUBJ)==32 and sum(p.count('f') for _,p in SUBJ)==3
def day(d,s=30):
    if d==23: return f'<svg width="{s}" height="{s}" viewBox="0 0 32 32" aria-hidden="true"><path d="M6 19A10 10 0 0 1 26 19Z" fill="var(--gold)"/><path d="M2 20.4H30" stroke="var(--ink)" stroke-width="2.6" stroke-linecap="round"/></svg>'
    if d in FULL: return f'<svg width="{s}" height="{s}" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="11" fill="var(--gold)"/></svg>'
    if d in HALF: return f'<svg width="{s}" height="{s}" viewBox="0 0 32 32" aria-hidden="true"><path d="M5 19A11 11 0 0 1 27 19Z" fill="var(--gold)"/></svg>'
    return f'<svg width="{s}" height="{s}" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="2.6" fill="var(--edge)"/></svg>'
def month(s=30,gap=4):
    cells='<span></span>'*4+''.join(f'<span role="img" aria-label="{d} January: {"today, two of three ideas" if d==23 else "a full day" if d in FULL else "a half day" if d in HALF else "still to come" if d>23 else "a day off"}" style="display:flex;flex-direction:column;align-items:center;opacity:{1 if d<=23 else .86}">{day(d,s)}<span aria-hidden="true" style="font-size:13px;line-height:16px;color:var(--{"ink" if d==23 else "soft"});font-weight:{700 if d==23 else 450}">{d}</span></span>' for d in range(1,32))
    return f'<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:{gap}px 0;margin-top:12px">'+''.join(f'<span aria-hidden="true" style="text-align:center;font-size:13px;line-height:18px;color:var(--soft)">{d}</span>' for d in('Mo','Tu','We','Th','Fr','Sa','Su'))+cells+'</div>'
def dots(p,s=14):
    m={'l':f'<circle cx="8" cy="8" r="6.6" fill="var(--gold)"/>','f':'<path d="M1.6 7.2A6.4 6.4 0 0 1 14.4 7.2Z" fill="var(--gold)"/><path d="M1.8 10A6.4 6.4 0 0 0 14.2 10" fill="none" stroke="var(--edge)" stroke-width="1.8"/>','.':'<circle cx="8" cy="8" r="5.6" fill="none" stroke="var(--edge)" stroke-width="1.8"/>'}
    return ''.join(f'<svg width="{s}" height="{s}" viewBox="0 0 16 16" aria-hidden="true" style="flex:none">{m[c]}</svg>' for c in p)
def subj_rows(sfx=''):
    o=''
    for k,p in SUBJ:
        n=len(p.replace('.','')); o+=f'<li><a href="Map{sfx}.dc.html" style="display:flex;align-items:center;gap:14px;min-height:62px;color:var(--ink);text-decoration:none"><span style="flex:none">{sign(k,38)}</span><span style="flex:1;min-width:0"><span style="display:flex;justify-content:space-between;gap:10px;font-size:17px;line-height:22px"><span style="font-weight:600">{SG.NAMES[k]}</span><span style="font-size:15px;color:var(--soft)">{n} of {len(p)}</span></span><span style="display:flex;gap:5px;margin-top:5px">{dots(p)}</span></span></a></li>'
    return o
def progress(t=L,sfx=''):
    num=lambda a,b:f'<div style="display:flex;flex-direction:column-reverse;justify-content:flex-end"><dt style="{SOFT}">{b}</dt><dd style="{H}margin:0;font-size:27px;line-height:32px">{a}</dd></div>'
    body=f'''{top('Your progress','32 ideas since 8 December. 29 are up, 3 are sinking.',sfx=sfx)}{edge()}
<main style="padding:6px 24px 120px"><h2 style="{SEC}">January</h2><p style="{SOFT};margin-top:2px">A whole sun is a day you reached your goal. Days off cost nothing.</p>{month()}
<dl style="margin:26px 0 0;display:grid;grid-template-columns:1fr 1fr;gap:16px 20px">{num('94%','of your reviews were right')}{num('12 min','on a usual day')}</dl>
<h2 style="{SEC};margin-top:30px">By subject</h2><p style="{SOFT};margin-top:2px">Every dot is one idea of the chapter you are in.</p><ul style="margin:8px 0 0;padding:0;list-style:none">{subj_rows(sfx)}</ul></main>'''
    return page('Your progress',sheet(body,sfx=sfx),t=t)
# ---------------------------------------------------------------- hints
OPENED=[('How old is the sunlight when it lands on your face?','Astrophysics','Time is distance divided by speed.','ExNumber'),('What is the derivative of x² sin x?','Mathematics','Two things are multiplied. Change one at a time, then add.','ExFormula'),('Both sides must match: H₂ + O₂ ⟶ H₂O','Chemistry','Count the oxygen atoms on each side first.','ExFill')]
MIX=[('Both at once','The atom has no fixed answer yet.','<circle cx="24" cy="24" r="17" fill="none" stroke="var(--edge)" stroke-width="2.6"/><path d="M7 24A17 17 0 0 1 41 24Z" fill="var(--gold)"/>'),('We just don’t know','The coin has landed. You only can’t see it.','<circle cx="24" cy="24" r="17" fill="var(--gold)"/><path d="M4 30C10 16 38 16 44 30V44H4Z" fill="var(--edge)"/>')]
def mixup(big=False):
    c=''.join(f'<div style="flex:1;min-width:0"><svg width="48" height="48" viewBox="0 0 48 48" aria-hidden="true" style="display:block;overflow:hidden">{v}</svg><p style="margin:8px 0 0;font-size:17px;line-height:22px;font-weight:650">{a}</p><p style="margin:2px 0 0;font-size:15px;line-height:21px;color:var(--soft)">{b}</p></div>' for a,b,v in MIX)
    return f'<div style="display:flex;gap:20px;margin-top:14px">{c}</div>'
def opened(sfx=''):
    return ''.join(f'<li style="border-top:1.5px solid var(--line);padding:12px 0 6px"><p style="margin:0;font-size:17px;line-height:23px;font-weight:600;text-wrap:pretty">{q}</p><sc-if value="{{{{ h{i} }}}}" hint-placeholder-val="{{{{ false }}}}"><p style="margin:6px 0 2px;font-size:16px;line-height:23px;color:var(--soft)">{h}</p></sc-if><div style="display:flex;gap:22px"><a href="{u}.dc.html" style="display:flex;align-items:center;min-height:48px;font-size:16px;font-weight:600;text-decoration:none">Try without the hint</a><button type="button" onClick="{{{{ t{i} }}}}" aria-expanded="{{{{ h{i} }}}}" style="min-height:48px;padding:0;border:0;background:none;color:var(--action);font-size:16px;font-weight:600;cursor:pointer">{{{{ l{i} }}}}</button></div></li>' for i,(q,s,h,u) in enumerate(OPENED))
HLOGIC='const s = this.state, o = {}; [0, 1, 2].forEach((i) => { o["h" + i] = s.open === i; o["l" + i] = s.open === i ? "Hide the hint" : "Show the hint"; o["t" + i] = () => this.setState({ open: s.open === i ? -1 : i }); }); return o;'
def hints(t=L,sfx=''):
    body=f'''{top('Hints for you','Made from your own answers. Only you can see them.',sfx=sfx)}{edge()}
<main style="padding:6px 24px 120px"><h2 style="{SEC}">Two ideas you mix up</h2>{mixup()}<div style="margin-top:16px">{btn('Practise the difference, 1 minute','LessonCoin'+sfx+'.dc.html',extra='width:100%;')}</div>
<h2 style="{SEC};margin-top:32px">Formulas sink faster for you</h2><p style="margin:6px 0 0;font-size:16px;line-height:24px;text-wrap:pretty">You forget them after about 6 days, pictures after 15. Next time, write the formula by hand, then <a href="Saved{sfx}.dc.html" style="font-weight:600;text-decoration:none">save it</a>.</p>
<h2 style="{SEC};margin-top:32px">Hints you opened</h2><p style="{SOFT};margin:2px 0 10px">Three questions wait for a second try.</p><ul style="margin:0;padding:0;list-style:none">{opened(sfx)}</ul></main>'''
    return page('Hints for you',sheet(body,sfx=sfx),HLOGIC,state='{ open: -1 }',t=t)
# ---------------------------------------------------------------- saved
FX="font-family:'STIX Two Text',Georgia,serif;"
i_=lambda s:f'<i>{s}</i>'
SAVED=[ # kind, name, from, the thing itself, on, note, link
 ('Pictures','The cat in the box','Quantum mechanics, step 11',"IMG:box-asleep.webp:Schrödinger’s cat asleep in its box:112",0,'','LessonDone'),
 ('Formulas','A qubit','Quantum computing',f'<span style="{FX}font-size:20px;line-height:30px;white-space:nowrap">|ψ⟩ = {i_("α")}|0⟩ + {i_("β")}|1⟩</span>',1,'','ExExplore'),
 ('Words','Superposition','Quantum mechanics, word list','<span style="font-size:17px;line-height:24px">Two answers at once, until something checks.</span>',1,'','Lesson'),
 ('Notes','My note','The cat in the box, step 9','<span style="font-size:17px;line-height:24px">“Ask why nobody sees this with a real cat. Air?”</span>',0,'Ask why nobody sees this with a real cat. Air?','Lesson'),
 ('Questions','A question I missed','Astrophysics, 20 January','<span style="font-size:17px;line-height:24px">How old is the sunlight when it lands on your face?</span>',1,'','ExNumber'),
 ('Pictures','An animal cell','Cell biology',"IMG:cell.webp:An animal cell, cut open:116",0,'','ExLabel'),
 ('Formulas','The product rule','Mathematics',f'<span style="{FX}font-size:19px;line-height:30px;white-space:nowrap">({i_("fg")})′ = {i_("f")}′{i_("g")} + {i_("f")}{i_("g")}′</span>',0,'','ExFormula'),
 ('Sources','Schrödinger, 1935','The paper with the cat','<span style="font-size:17px;line-height:24px">The present situation in quantum mechanics</span>',0,'','Sources')]
KINDS=['All','Pictures','Formulas','Words','Questions','Notes','Sources']
def thing(x):
    if not x.startswith('IMG:'): return f'<span style="display:block;padding:18px 16px 0">{x}</span>'
    _,f,a,h=x.split(':')
    if f.startswith('box-'): return f'<span style="display:block;position:relative;aspect-ratio:100/62;overflow:hidden"><img src="{asset(f)}" alt="{a}" style="position:absolute;left:0;bottom:0;width:100%"></span>' # the lid above the box stays out of the small picture
    if f=='cell.webp': return f'<span style="display:block;position:relative;aspect-ratio:100/66;overflow:hidden"><img src="{asset(f)}" alt="{a}" style="position:absolute;left:-8.9%;top:-20%;width:118%;max-width:none"></span>' # the picture has wide empty edges
    return f'<img src="{asset(f)}" alt="{a}" style="display:block;width:100%;height:{h}px;object-fit:contain;padding-top:12px;box-sizing:border-box">'
def tile(i):
    k,n,w,x,on,_,_=SAVED[i]
    return f'<sc-if value="{{{{ s{i}.show }}}}" hint-placeholder-val="{{{{ true }}}}"><article style="position:relative;border-radius:22px;background:var(--sky);overflow:hidden"><button type="button" onClick="{{{{ s{i}.open }}}}" aria-label="Open {n}" style="display:block;width:100%;padding:0 0 60px;border:0;background:none;color:var(--ink);text-align:left;cursor:pointer">{thing(x)}</button><div style="position:absolute;left:16px;right:52px;bottom:12px;pointer-events:none"><span style="display:block;font-size:15px;line-height:19px;font-weight:650">{n}</span></div><button type="button" onClick="{{{{ s{i}.tap }}}}" aria-pressed="{{{{ s{i}.on }}}}" aria-label="Remember {n}" style="position:absolute;right:2px;bottom:1px;width:48px;height:48px;padding:0;border:0;background:none;cursor:pointer;display:flex;align-items:center;justify-content:center"><sc-if value="{{{{ s{i}.on }}}}" hint-placeholder-val="{{{{ {"true" if on else "false"} }}}}">{sun("learned",30)}</sc-if><sc-if value="{{{{ s{i}.off }}}}" hint-placeholder-val="{{{{ {"false" if on else "true"} }}}}">{sun("new",30)}</sc-if></button></article></sc-if>'
SPRE='const ITEMS = '+json.dumps([dict(k=k,n=n,w=w,on=bool(on),u=u) for k,n,w,x,on,nt,u in SAVED],ensure_ascii=False)+';\nconst KINDS = '+json.dumps(KINDS)+';'
SLOGIC='''const s = this.state, o = {}, put = (p) => this.setState(p), sum = s.on.filter(Boolean).length;
ITEMS.forEach((it, i) => { o['s' + i] = { on: s.on[i], off: !s.on[i], show: !s.gone[i] && (s.kind === 'All' || s.kind === it.k), tap: () => put({ on: s.on.map((v, j) => (j === i ? !v : v)) }), open: () => put({ at: i, undo: -1 }) }; });
const n = s.at < 0 ? null : ITEMS[s.at], left = ITEMS.filter((_, i) => !s.gone[i]).length;
return { ...o, kinds: KINDS.map((k) => ({ k, on: s.kind === k, b: s.kind === k ? 'var(--action)' : 'var(--ground)', c: s.kind === k ? 'var(--onaction)' : 'var(--ink)', pick: () => put({ kind: k }) })), count: left + ' things. ' + (sum ? sum + (sum === 1 ? ' comes' : ' come') + ' back in your reviews.' : 'Tap a ring to bring one back in your reviews.'),
  sheet: !!n, name: n ? n.n : '', where: n ? n.w : '', note: n ? s.notes[s.at] : '', write: (e) => put({ notes: s.notes.map((v, j) => (j === s.at ? e.target.value : v)) }), rem: n ? s.on[s.at] : false, notrem: n ? !s.on[s.at] : true, when: n && s.on[s.at] ? 'Comes back for the first time in 2 days' : 'Let it come back in your reviews', swap: () => put({ on: s.on.map((v, j) => (j === s.at ? !v : v)) }), knob: n && s.on[s.at] ? 22 : 0, track: n && s.on[s.at] ? 'var(--action)' : 'var(--edge)',
  close: () => put({ at: -1 }), drop: () => put({ gone: s.gone.map((v, j) => (j === s.at ? true : v)), undo: s.at, at: -1 }), undone: s.undo >= 0, was: s.undo >= 0 ? ITEMS[s.undo].n : '', back: () => put({ gone: s.gone.map((v, j) => (j === s.undo ? false : v)), undo: -1 }) };'''
SSTATE='{ kind: "All", at: -1, undo: -1, on: ITEMS.map((x) => x.on), gone: ITEMS.map(() => false), notes: '+json.dumps([x[5] for x in SAVED],ensure_ascii=False)+' }'
KNOB='<span aria-hidden="true" style="position:relative;flex:none;width:54px;height:32px;border-radius:16px;background:{{ TRACK }};transition:background .2s"><span style="position:absolute;left:4px;top:4px;width:24px;height:24px;border-radius:50%;background:var(--ground);transform:translateX({{ KNOB }}px);transition:transform .2s"></span></span>'
def itemsheet(sfx='',css='position:absolute;z-index:4;left:0;right:0;bottom:0;padding:22px 24px 34px;background:var(--panel);border-radius:26px 26px 0 0;box-shadow:0 0 0 1px var(--line),0 -10px 34px rgba(11,23,48,.16)'):
    return cond('sheet',f'''<section role="dialog" aria-label="{{{{ name }}}}" style="{css}"><div style="display:flex;align-items:flex-start;gap:12px"><div style="flex:1"><h2 style="{H}font-size:23px;line-height:28px">{{{{ name }}}}</h2><p style="{SOFT};margin-top:2px">{{{{ where }}}}</p></div><button type="button" onClick="{{{{ close }}}}" aria-label="Close" style="width:48px;height:48px;margin:-10px -12px 0 0;padding:0;border:0;background:none;color:var(--soft);cursor:pointer;display:flex;align-items:center;justify-content:center">{ic("close")}</button></div>
<button type="button" role="switch" onClick="{{{{ swap }}}}" aria-checked="{{{{ rem }}}}" style="display:flex;align-items:center;gap:14px;width:100%;min-height:60px;margin-top:10px;padding:0;border:0;background:none;color:var(--ink);text-align:left;cursor:pointer"><span style="flex:1"><span style="display:block;font-size:17px;line-height:22px;font-weight:650">Remember it</span><span style="display:block;font-size:15px;line-height:20px;color:var(--soft)">{{{{ when }}}}</span></span>{KNOB.replace("TRACK","track").replace("KNOB","knob")}</button>
<label style="display:block;margin-top:10px;font-size:17px;line-height:22px;font-weight:650">Your note<textarea rows="3" onInput="{{{{ write }}}}" value="{{{{ note }}}}" placeholder="In your own words" style="display:block;box-sizing:border-box;width:100%;margin-top:8px;padding:12px 14px;border:2px solid var(--line);border-radius:16px;background:var(--ground);color:var(--ink);font:450 17px/24px Commissioner,'Segoe UI',system-ui,sans-serif;resize:none"></textarea></label>
<div style="display:flex;gap:8px;margin-top:16px">{btn("Back to the lesson","Lesson"+sfx+".dc.html",extra="flex:1;")}<button type="button" onClick="{{{{ drop }}}}" aria-label="Remove from saved" style="flex:none;width:54px;height:54px;padding:0;border:0;border-radius:27px;background:var(--sky);color:var(--action);cursor:pointer;display:flex;align-items:center;justify-content:center">{ic("bin")}</button></div></section>''','false')
CHIPS='<div role="group" aria-label="Show" style="display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;margin:14px -24px 0;padding:0 24px 4px"><sc-for list="{{ kinds }}" as="k" hint-placeholder-count="7"><button type="button" onClick="{{ k.pick }}" aria-pressed="{{ k.on }}" style="flex:none;height:48px;padding:0 16px;border:0;border-radius:24px;font-size:15px;font-weight:600;cursor:pointer;color:{{ k.c }};background:{{ k.b }}">{{ k.k }}</button></sc-for></div>'
UNDO=cond('undone',f'<div role="status" style="display:flex;align-items:center;gap:12px;min-height:52px;margin-bottom:12px;padding:2px 6px 2px 18px;border-radius:26px;background:var(--sky);font-size:16px"><span style="flex:1">Removed: {{{{ was }}}}</span><button type="button" onClick="{{{{ back }}}}" style="height:48px;padding:0 14px;border:0;background:none;color:var(--action);font-size:16px;font-weight:650;cursor:pointer">Undo</button></div>','false')
def saved(t=L,sfx=''):
    cols=[[0,2,4,7],[1,3,5,6]]; g=''.join(f'<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:10px">{"".join(tile(i) for i in c)}</div>' for c in cols)
    body=f'''<header style="background:var(--sky);padding:52px 24px 0">{back('Profile','Back to your profile',sfx)}<h1 style="{H}font-size:30px;line-height:35px;margin-top:-2px">Saved</h1><p role="status" style="margin:6px 0 0;font-size:16px;line-height:23px;color:var(--soft)">{{{{ count }}}}</p>{CHIPS}</header>{edge()}
<main style="padding:4px 16px 120px">{UNDO}<div style="display:flex;align-items:flex-start;gap:10px">{g}</div></main>'''
    return page('Saved',sheet(body,sfx=sfx,extra=itemsheet(sfx)),SLOGIC,state=SSTATE,pre=SPRE,t=t)
# ---------------------------------------------------------------- settings
def settings(t=L,sfx=''):
    sw=lambda k,a,b:f'<button type="button" role="switch" onClick="{{{{ {k}.tap }}}}" aria-checked="{{{{ {k}.on }}}}" style="display:flex;align-items:center;gap:14px;width:100%;min-height:62px;padding:0;border:0;background:none;color:var(--ink);text-align:left;cursor:pointer"><span style="flex:1"><span style="display:block;font-size:17px;line-height:22px;font-weight:600">{a}</span><span style="display:block;font-size:15px;line-height:20px;color:var(--soft)">{b}</span></span>{KNOB.replace("TRACK",k+".track").replace("KNOB",k+".knob")}</button>'
    lk='flex:1;height:48px;padding:0;white-space:nowrap;border:0;border-radius:24px;font-size:16px;font-weight:600;cursor:pointer;'
    look=''.join((f'<a href="Settings{"Day" if t is D else ""}.dc.html" style="{lk}display:flex;align-items:center;justify-content:center;color:var(--soft);text-decoration:none">{n}</a>' if i==(1 if t is D else 0) else f'<button type="button" onClick="{{{{ l{i}.pick }}}}" aria-pressed="{{{{ l{i}.on }}}}" style="{lk}background:{{{{ l{i}.b }}}};color:{{{{ l{i}.c }}}}">{n}</button>') for i,n in enumerate(('Dark','Light','Like my phone')))
    stp=lambda k,n,s:f'<button type="button" onClick="{{{{ {k} }}}}" aria-label="{n}" style="width:48px;height:48px;padding:0;border:0;border-radius:50%;background:var(--sky);color:var(--action);font-size:26px;line-height:44px;cursor:pointer">{s}</button>'
    ln=lambda a,b:f'<div style="display:flex;align-items:center;gap:14px;min-height:62px"><span style="flex:1"><span style="display:block;font-size:17px;line-height:22px;font-weight:600">{a}</span><span style="display:block;font-size:15px;line-height:20px;color:var(--soft)">{b}</span></span></div>'
    body=f'''{top('Settings',sfx=sfx)}{edge()}
<main style="padding:2px 24px 120px"><div style="display:flex;align-items:center;gap:10px;min-height:66px"><span style="flex:1"><span style="display:block;font-size:17px;line-height:22px;font-weight:600">{{{{ goal }}}} a day</span><span style="display:block;font-size:15px;line-height:20px;color:var(--soft)">{{{{ mins }}}}</span></span>{stp('less','Fewer ideas','−')}{stp('plus','More ideas','+')}</div>
{sw('r','A reminder in the evening','{{ rt }}')}
<h2 style="{SEC};margin:20px 0 10px">Look and sound</h2><div role="group" aria-label="Look" style="display:flex;gap:4px;padding:4px;border-radius:28px;background:var(--sky)">{look}</div>
<label style="display:flex;align-items:center;gap:14px;min-height:62px;margin-top:6px;font-size:17px;font-weight:600">Text<span aria-hidden="true" style="font-size:15px">A</span><input type="range" min="15" max="23" step="1" value="{{{{ size }}}}" onInput="{{{{ grow }}}}" aria-label="Text size" style="flex:1;min-width:0;height:48px;margin:0;accent-color:var(--action)"><span aria-hidden="true" style="font-size:24px">A</span></label><p style="margin:0 0 6px;font-size:{{{{ size }}}}px;line-height:1.45;color:var(--soft)">Lessons will look this big.</p>
{sw('v','Read lessons aloud','Every picture is described too')}{sw('m','Less movement','Suns and animals keep still')}
<h2 style="{SEC};margin:20px 0 2px">Yours</h2>{ln('No account needed','Everything is kept on this phone')}{btn('Keep it on all my devices',on='acc',kind='quiet',extra='width:100%;')}<p role="status" style="{SOFT};min-height:21px;margin:8px 0 0">{{{{ msg }}}}</p>
<div style="display:flex;gap:26px;margin-top:4px"><button type="button" onClick="{{{{ get }}}}" style="min-height:48px;padding:0;border:0;background:none;color:var(--action);font-size:16px;font-weight:600;cursor:pointer">Download my data</button><button type="button" onClick="{{{{ del }}}}" style="min-height:48px;padding:0;border:0;background:none;color:var(--ember);font-size:16px;font-weight:600;cursor:pointer">Delete it all</button></div><p style="{SOFT};margin:26px 0 0">Nemwer is free for everyone, with no ads.</p></main>'''
    logic='''const s = this.state, put = (p) => this.setState(p), sw = (k) => ({ on: s[k], tap: () => put({ [k]: !s[k] }), knob: s[k] ? 22 : 0, track: s[k] ? 'var(--action)' : 'var(--edge)' }), o = {};
[0, 1, 2].forEach((i) => { o['l' + i] = { on: s.look === i, pick: () => put({ look: i }), b: s.look === i ? 'var(--ground)' : 'transparent', c: s.look === i ? 'var(--ink)' : 'var(--soft)' }; });
return { ...o, goal: ['One idea', 'Two ideas', 'Three ideas', 'Four ideas', 'Five ideas'][s.n - 1], mins: 'About ' + s.n * 8 + ' minutes', less: () => put({ n: Math.max(1, s.n - 1) }), plus: () => put({ n: Math.min(5, s.n + 1) }), r: sw('r'), rt: s.r ? 'At 19:00, only if the sun is not up yet' : 'Off. Nemwer never nags on its own.', v: sw('v'), m: sw('m'), size: s.size, grow: (e) => put({ size: +e.target.value }), msg: s.msg,
  acc: () => put({ msg: 'This would ask for an email, nothing else.' }), get: () => put({ msg: 'This would save one file with everything you did.' }), del: () => put({ msg: 'This would ask once more, then delete everything.' }) };'''
    return page('Settings',sheet(body,sfx=sfx),logic,state="{ n: 3, r: false, look: "+('0' if t is D else '1')+", v: false, m: false, size: 17, msg: '' }",t=t)
def write():
    for t,s in LOOKS:
        add('Profile'+s,profile(t,s)); add('Progress'+s,progress(t,s)); add('Hints'+s,hints(t,s)); add('Saved'+s,saved(t,s)); add('Settings'+s,settings(t,s))
if __name__=='__main__': write()
