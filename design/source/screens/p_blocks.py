"""The building blocks: colour and type, the suns, the signs, the 3D figures, one animal per subject, the app on Android."""
from kit import *
import p_app as A, stages as ST
from p_app import P
def add(n,html_,w,h): P[n]=(html_,w,h); open(f'../../screens/pages/{n}.dc.html','w').write(html_)
BASE="position:relative;box-sizing:border-box;overflow:hidden;color:var(--ink);font-family:Commissioner,'Segoe UI',system-ui,sans-serif;font-size:17px;line-height:1.5;"
def h2(t,s=40,extra=''): return f'<h1 style="{H}font-size:{s}px;line-height:{round(s*1.12)}px;{extra}">{t}</h1>'
def lead(t,extra=''): return f'<p style="margin:0;font-size:19px;line-height:28px;text-wrap:pretty;{extra}">{t}</p>'
# ------------------------------------------------------------ colour and type
ROLES=[('Sky','sky','What you know lives up here'),('Ground','ground','The page, and what lies ahead'),('Ink','ink','Words and lines'),('Gold','gold','What you know, and a right answer'),('Blue','action','Everything you can tap'),('Ember','ember','Not quite'),('Leaf','leaf','Only inside pictures and models'),('Violet','violet','Only inside pictures and models')]
def half(t,name,big,formula):
    li=''.join(f'<li style="display:flex;align-items:center;gap:14px;min-height:58px"><span style="flex:none;width:40px;height:40px;box-sizing:border-box;border-radius:50%;background:var(--{k});border:{"2px solid var(--line)" if k in("ground","sky") else "0"}"></span><span style="flex:1"><span style="display:flex;justify-content:space-between;font-weight:650"><span>{n}</span><span style="font-weight:500;color:var(--soft)">{t[k]}</span></span><span style="display:block;font-size:15px;line-height:20px;color:var(--soft)">{u}</span></span></li>' for n,k,u in ROLES)
    s=f'''<section style="position:relative;flex:1;min-width:0;overflow:hidden;background:var(--ground);color:var(--ink)">
<div style="box-sizing:border-box;height:544px;padding:52px 64px 0;background:var(--sky)">
<h2 style="margin:0;font-size:19px;line-height:26px;font-weight:650;color:var(--soft)">{name}</h2>
<p style="{H}font-size:46px;line-height:51px;margin-top:18px">{big}</p>
<p style="margin:18px 0 0;font-size:18px;line-height:28px;text-wrap:pretty">Headings and text are set in Commissioner. It has Latin, Greek and Cyrillic letters, so lessons can be translated later.</p>
<p style="margin:16px 0 0;font-family:'STIX Two Text',Georgia,serif;font-size:34px;line-height:44px">{formula}</p>
<p style="margin:0;font-size:15px;line-height:21px;color:var(--soft)">Formulas are set in STIX Two, made for scientific journals.</p>
<div style="display:flex;gap:10px;margin-top:20px"><span style="{BTN}background:var(--action);color:var(--onaction)">Start</span><span style="{BTN}background:var(--ground);color:var(--action)">Hint</span></div>
</div>
<div style="position:relative;height:0">{horizon(-52,h=90,curve=40,over=24)}</div>
<ul style="position:relative;margin:0;padding:22px 64px 48px;list-style:none;display:grid;gap:8px">{li}</ul>
</section>'''
    return theme(s,t)
def look():
    i=lambda s:f'<i>{s}</i>'
    body=f'<div style="{BASE}width:1280px;display:flex">'+half(D,'Dark, what everyone sees first','Everything you learn becomes a small sun',f'{i("a")}² + {i("b")}² = {i("c")}²')+half(L,'Light, one tap away','Ό,τι μαθαίνεις γίνεται ένας μικρός ήλιος',f'sin² {i("θ")} + cos² {i("θ")} = 1')+'</div>'
    return page('Colour and type',body,w=1280,h=1134,t=D)
# ------------------------------------------------------------ the suns
def suns():
    X=[56+194.7*(k+.5) for k in range(6)]; hy=lambda x:372+90*(1-math.sqrt(1-((x-640)/640)**2)); r=44
    ST=[('New','Not started. It waits below the horizon.'),('Ready','You know what it builds on, so you can start.'),('Half way','You are in the middle of the lesson.'),('Learned','You got it. It stands in your sky.'),('Mastered','You remembered it for months, or passed its challenge.'),('Sinking','Time to review it. One good answer lifts it.')]
    Y=[hy(X[0])+66,hy(X[1]),hy(X[2]),hy(X[3])-84,232,hy(X[5])]; o=''
    o+=f'<circle cx="{X[0]:.0f}" cy="{Y[0]:.0f}" r="{r-4}" fill="none" stroke="var(--edge)" stroke-width="6"/>'
    o+=f'<circle cx="{X[1]:.0f}" cy="{Y[1]:.0f}" r="{r-4}" fill="var(--sky)" stroke="var(--action)" stroke-width="9"/>'
    o+=f'<path d="M{X[2]-r:.1f} {Y[2]:.1f}A{r} {r} 0 0 1 {X[2]+r:.1f} {Y[2]:.1f}Z" fill="var(--gold)"/>'
    o+=f'<circle cx="{X[3]:.0f}" cy="{Y[3]:.0f}" r="{r}" fill="var(--gold)"/>'
    rays=''.join(f'<path d="{T([(X[4]+math.sin(math.radians(45*k))*50,Y[4]-math.cos(math.radians(45*k))*50),(X[4]+math.sin(math.radians(45*k))*78,Y[4]-math.cos(math.radians(45*k))*78)],15,3)}"/>' for k in range(8))
    o+=f'<g fill="var(--gold)"><circle cx="{X[4]:.0f}" cy="{Y[4]}" r="38"/>{rays}</g>'
    e=hy(X[5]-r); f=hy(X[5]+r)
    o+=f'<path d="M{X[5]-r:.1f} {e:.1f}A{r} {r} 0 0 1 {X[5]+r:.1f} {f:.1f}Z" fill="var(--gold)"/><path d="M{X[5]-r+3:.1f} {e+6:.1f}A{r-3} {r-3} 0 0 0 {X[5]+r-3:.1f} {f+4:.1f}" fill="none" stroke="var(--edge)" stroke-width="5" stroke-linecap="round"/>'
    lab=''.join(f'<li style="width:194.7px;box-sizing:border-box;padding:0 12px;text-align:center"><span style="display:block;font-size:20px;line-height:26px;font-weight:650">{a}</span><span style="display:block;margin-top:2px;font-size:15px;line-height:21px;color:var(--soft);text-wrap:balance">{b}</span></li>' for a,b in ST)
    # one idea over seventy days, FSRS-6 with its default numbers
    REV=[(0,2.3065),(2,11.0),(13,46.3),(59,162.6)]; f=.9**(-1/.1542)-1; x0,kx,y0,ky=34,1100/70,52,820
    Rf=lambda t,S:(1+f*t/S)**-.1542; px=lambda d:x0+d*kx; py=lambda v:y0+(1-v)*ky
    def curve(d0,d1,S,n=40): return 'M'+'L'.join(f'{px(d0+(d1-d0)*i/n):.1f} {py(Rf((d1-d0)*i/n,S)):.1f}' for i in range(n+1))
    ends=[2,13,59,70]; withr=''.join(curve(d,e_,S) for (d,S),e_ in zip(REV,ends)); lone=curve(0,70,2.3065,120)
    lifts=''.join(f'<path d="M{px(d):.1f} {py(.9):.1f}V{y0+6}" stroke="var(--gold)" stroke-width="3" stroke-dasharray="1 8" stroke-linecap="round"/><text x="{px(d):.1f}" y="{y0-22}" text-anchor="{"start" if d==2 else "middle"}" font-size="15" font-weight="600" fill="var(--ink)">{n} review, day {d}</text>' for d,n in ((2,'1st'),(13,'2nd'),(59,'3rd')))
    lifts=lifts.replace(f'<text x="{px(2):.1f}" y="{y0-22}"',f'<text x="{px(0)-14:.1f}" y="{y0-22}"')
    hz=py(.9); HH=410
    chart=f'''<svg viewBox="0 0 1168 {HH}" width="1168" height="{HH}" role="img" aria-label="How one idea sinks and rises over seventy days. {{{{ say }}}}" style="display:block;font-family:Commissioner,sans-serif">
<clipPath id="up"><rect x="0" y="0" width="1168" height="{hz:.1f}"/></clipPath><clipPath id="dn"><rect x="0" y="{hz:.1f}" width="1168" height="400"/></clipPath>
<rect x="-10" y="0" width="1190" height="{hz:.1f}" fill="var(--sky)"/><path d="M0 {hz:.1f}H1168" stroke="var(--ink)" stroke-width="2.5"/>
<sc-if value="{{{{ on }}}}" hint-placeholder-val="{{{{ true }}}}"><g><path d="{withr}" fill="none" stroke="var(--gold)" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>{lifts}</g></sc-if>
<path d="{lone}" fill="none" stroke="var(--edge)" stroke-width="{{{{ lw }}}}" stroke-dasharray="2 9" stroke-linecap="round"/>
<g clip-path="url(#up)"><circle cx="{{{{ x }}}}" cy="{{{{ y }}}}" r="21" fill="var(--gold)" stroke="var(--ground)" stroke-width="3"/></g>
<g clip-path="url(#dn)"><circle cx="{{{{ x }}}}" cy="{{{{ y }}}}" r="19" fill="var(--ground)" stroke="var(--edge)" stroke-width="4"/></g>
<g font-size="15" fill="var(--soft)"><text x="1160" y="{hz+24:.0f}" text-anchor="end">the horizon: a 90% chance that you still know it</text><text x="1160" y="{py(.59)-16:.0f}" text-anchor="end">without any review</text></g></svg>'''
    seg=lambda k,t:f'<button type="button" onClick="{{{{ {k}.pick }}}}" aria-pressed="{{{{ {k}.on }}}}" style="height:48px;padding:0 20px;border:0;border-radius:24px;font-size:16px;font-weight:600;cursor:pointer;background:{{{{ {k}.b }}}};color:{{{{ {k}.c }}}}">{t}</button>'
    body=f'''<div style="{BASE}width:1280px;height:1400px;background:var(--sky)">
{horizon(372,h=1200,curve=90,over=0)}
<header style="position:absolute;left:56px;top:52px;width:560px">{h2('What the suns mean')}{lead('Every idea you learn is one sun. Where it stands tells you how well you still know it.','margin-top:8px;color:var(--soft)')}</header>
<svg aria-hidden="true" viewBox="0 0 1280 540" width="1280" height="540" style="position:absolute;left:0;top:0">{o}</svg>
<ul style="position:absolute;left:56px;top:548px;width:1168px;margin:0;padding:0;list-style:none;display:flex">{lab}</ul>
<section style="position:absolute;left:56px;top:744px;width:1168px">
<div style="display:flex;align-items:flex-end;gap:24px"><div style="flex:1"><h2 style="{H}font-size:30px;line-height:36px">Each review keeps it up for longer</h2><p style="margin:6px 0 0;font-size:17px;line-height:25px;color:var(--soft)">Move the day and see where one idea stands.</p></div><div role="group" aria-label="With or without reviews" style="display:flex;gap:4px;padding:4px;border-radius:28px;background:var(--sky)">{seg('w','With reviews')}{seg('n','Without')}</div></div>
<div style="margin-top:20px;border-radius:26px;overflow:hidden">{chart}</div>
<label style="display:flex;align-items:center;gap:18px;margin-top:8px;font-size:17px"><b style="width:74px">Day {{{{ d }}}}</b><input type="range" min="0" max="70" step="1" value="{{{{ d }}}}" onInput="{{{{ move }}}}" aria-label="Day" style="flex:1;height:48px;margin:0;accent-color:var(--action)"></label>
<p role="status" style="margin:2px 0 0;font-size:19px;line-height:28px"><b style="margin-right:.3em">There is a {{{{ pc }}}} chance that you still know it.</b>{{{{ say }}}}</p>
<p style="margin:8px 0 0;font-size:15px;line-height:22px;color:var(--soft)">The curve comes from <a href="https://github.com/open-spaced-repetition/awesome-fsrs/wiki/The-Algorithm" target="_blank" rel="noopener">FSRS, an open memory model</a>, with its usual starting numbers. In the app it learns from your own answers.</p>
</section></div>'''
    logic=f'''const s = this.state, on = s.on, d = s.d, REV = {json.dumps(REV)}, F = Math.pow(0.9, -1 / 0.1542) - 1;
let k = 0; if (on) REV.forEach((r, i) => {{ if (i && d > r[0]) k = i; }});
const R = Math.pow(1 + F * (d - REV[k][0]) / REV[k][1], -0.1542), due = on && k < 3 && d === REV[k + 1][0];
const seg = (v) => ({{ on: on === v, pick: () => this.setState({{ on: v }}), b: on === v ? 'var(--ground)' : 'transparent', c: on === v ? 'var(--ink)' : 'var(--soft)' }});
return {{ on, d, w: seg(true), n: seg(false), lw: on ? 3 : 5, x: {x0} + d * {kx:.4f}, y: {y0} + (1 - R) * {ky}, pc: Math.round(R * 100) + '%', move: (e) => this.setState({{ d: +e.target.value }}),
  say: d === 0 ? 'You have just learned it.' : due ? 'It touches the horizon. One short review lifts it.' : on ? ['It is on its way down.', 'It is up again, now for eleven days.', 'It is up again, now for a month and a half.', 'It is up again, now for five months.'][k] : R >= 0.9 ? 'It is on its way down.' : 'It has set. Reviewing it still helps, but you would forget more on the way.' }};'''
    return page('What the suns mean',body,logic,state='{ on: true, d: 13 }',w=1280,h=1400,t=D)
# ------------------------------------------------------------ the signs
def signs():
    def grp(a,ns): return f'<section><h2 style="margin:0 0 14px;font-size:17px;line-height:24px;font-weight:600;color:var(--soft)">{a}</h2><ul style="margin:0;padding:0;list-style:none;display:flex">'+''.join(f'<li style="width:146px;display:flex;flex-direction:column;gap:12px;font-size:17px;line-height:21px;font-weight:600">{sign(n,88)}<span style="max-width:126px">{SG.NAMES[n]}</span></li>' for n in ns)+'</ul></section>'
    G=dict(SG.AREAS); names=[a for a,_ in SG.AREAS]
    rows=[[names[0],names[1]],[names[2],names[4],names[5]],[names[3]]]
    r=''.join('<div style="display:flex">'+''.join(grp(a,G[a]) for a in row)+'</div>' for row in rows)
    eg='quantum-mechanics'
    body=f'''<div style="{BASE}width:1280px;height:990px;background:var(--ground)">
<div style="position:absolute;inset:0 0 auto 0;height:320px;background:var(--sky)"></div>{horizon(262,h=900,curve=60,over=0)}
<header style="position:absolute;left:56px;top:50px;width:600px">{h2('A sign for every subject')}{lead('Each one is cut from the shapes of the logo and holds exactly one round thing. It turns gold when you begin.','margin-top:8px;color:var(--soft)')}</header>
<div style="position:absolute;right:56px;top:62px;display:flex;align-items:center;gap:26px;font-size:15px;line-height:20px;color:var(--soft);text-align:center"><span style="display:flex;flex-direction:column;align-items:center;gap:6px">{sign(eg,64,False)}before you begin</span><span style="display:flex;flex-direction:column;align-items:center;gap:6px">{sign(eg,64)}once you have</span></div>
<main style="position:absolute;left:56px;top:356px;display:flex;flex-direction:column;gap:44px">{r}</main></div>'''
    return page('A sign for every subject',body,w=1280,h=990,t=D)
# ------------------------------------------------------------ stone that comes alive
def stages():
    use=[('Raw or half polished','On the map, after a lesson and in your profile. One look tells you how far you are in the chapter.',''),('Fully polished','In the lessons. Clear shapes that are easy to read, and light enough to turn on a simple phone.',''),('Alive','Only in your profile, and only when you know the whole chapter. With real fur, feathers or skin.','<a href="Figure.dc.html" style="display:inline-flex;align-items:center;min-height:48px;font-weight:650;text-decoration:none">Turn the living cat round</a>')]
    cols=''.join(f'<div style="flex:1;min-width:0"><h2 style="margin:0;font-size:22px;line-height:28px;font-weight:650">{a}</h2><p style="margin:6px 0 0;font-size:17px;line-height:26px;color:var(--soft);text-wrap:pretty">{b}</p>{c}</div>' for a,b,c in use)
    figs=[('stone-bull.webp','The Nemwer bull','It lifts the sun of your day.',232),('box-awake.webp','Schrödinger’s cat in its box','Quantum mechanics',356),('stone-rabbit.webp','Fibonacci’s rabbit','Mathematics',176),('cell.webp','An animal cell, cut open','Cell biology',330)]
    row=''.join(f'<li style="display:flex;flex-direction:column;align-items:center;justify-content:flex-end;text-align:center"><img src="{asset(f)}" alt="" style="display:block;width:{w}px{";margin-top:-60px;clip-path:inset(16.8% 0 0 0)" if f.startswith("box") else ""}"><span style="margin-top:14px;font-size:18px;line-height:24px;font-weight:650">{a}</span><span style="font-size:16px;line-height:22px;color:var(--soft)">{b}</span></li>' for f,a,b,w in figs)
    body=f'''<div style="{BASE}width:1280px;height:1480px;background:var(--sky)">
{horizon(606,h=1300,curve=80,over=0)}
<header style="position:absolute;left:56px;top:56px;width:500px">{h2('Stone that comes alive',46)}{lead('Every chapter has an animal of raw stone. Each idea you learn polishes a part, from the paws up. With the last one it opens its eyes and wakes up.','margin-top:14px;')}</header>
<section aria-label="Try the stages" style="position:absolute;left:56px;top:330px;width:470px"><p style="margin:0 0 12px;font-size:21px;line-height:28px;font-weight:650">Try it: learn eight ideas</p>{ST.suns(36)}{ST.slider()}<p aria-live="polite" style="margin:6px 0 0;font-size:18px;line-height:27px"><b style="margin-right:.3em;font-weight:650">{{{{ g.say }}}}.</b>{{{{ g.more }}}}</p></section>
{ST.cat('position:absolute;left:650px;top:34px;width:560px;')}
<section style="position:absolute;left:56px;right:56px;top:770px;display:flex;gap:56px">{cols}</section>
<section style="position:absolute;left:56px;right:56px;top:984px"><h2 style="margin:0;font-size:22px;line-height:28px;font-weight:650">Cut from the same stone</h2><ul style="margin:10px 0 0;padding:0;list-style:none;display:flex;justify-content:space-between;align-items:flex-end;height:400px">{row}</ul></section></div>'''
    return page('Stone that comes alive',body,'const s = this.state;\n'+ST.LOGIC+'return { g };',state='{ '+ST.STATE+' }',w=1280,h=1480,t=D,methods='componentWillUnmount() { clearTimeout(this.wake); }')
def animals():
    LIST=json.load(open('animals.json'))
    li=''.join(f'<li style="display:flex;gap:18px"><span style="flex:none;width:52px;padding-top:2px">{sign(k,48)}</span><div style="min-width:0"><h2 style="margin:0;font-size:20px;line-height:26px;font-weight:650">{a}</h2><p style="margin:0;font-size:15px;line-height:20px;color:var(--soft)">{SG.NAMES[k]}</p><p style="margin:8px 0 0;font-size:16px;line-height:24px;text-wrap:pretty">{t_}</p><a href="{u}" target="_blank" rel="noopener" style="display:inline-flex;align-items:center;gap:6px;min-height:48px;font-size:15px;font-weight:600;text-decoration:none">{src}{ic("out",16)}</a></div></li>' for k,a,t_,src,u in LIST)
    body=f'''<div style="{BASE}width:1280px;height:1890px;background:var(--ground)">
<div style="position:absolute;inset:0 0 auto 0;height:260px;background:var(--sky)"></div>{horizon(206,h=1700,curve=60,over=0)}
<header style="position:absolute;left:56px;top:50px;width:880px">{h2('An animal for every subject')}{lead('Each one has a true story in the history of its subject, with a source. These are the first 21. Every new chapter brings its own.','margin-top:10px;')}</header>
<ul style="position:absolute;left:56px;right:56px;top:300px;margin:0;padding:0;list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:26px 44px">{li}</ul></div>'''
    return page('An animal for every subject',body,w=1280,h=1890,t=D)
# ------------------------------------------------------------ the app on Android
def still(p,**v):
    "a screen as a picture: its first state, with nothing left to fill in"
    b=p[p.index('</helmet>')+9:p.index('</x-dc>')].strip(); one=re.compile(r'<sc-if value="[^"]*" hint-placeholder-val="\{\{ (true|false) \}\}">((?:(?!<sc-if ).)*?)</sc-if>',re.S)
    while one.search(b): b=one.sub(lambda m:m[2] if m[1]=='true' else '',b)
    b=re.sub(r' (?:on[A-Z]\w+|ref|aria-pressed|value)="\{\{[^"]*\}\}"','',b)
    for k,x in v.items(): b=b.replace('{{ '+k+' }}',x)
    assert '{{' not in b,b[b.index('{{')-60:][:120]
    b=re.sub(r' (?:id|for)="\w+"','',b)
    for a,c in (('h2','h4'),('h1','h3'),('main','div'),('header','div'),('nav','div')): b=re.sub(rf'<{a}\b',f'<{c}',b).replace(f'</{a}>',f'</{c}>')
    return b
def android():
    bat='<svg width="27" height="13" viewBox="0 0 27 13" aria-hidden="true"><rect x=".7" y=".7" width="22.6" height="11.6" rx="3.6" fill="none" stroke="currentColor" stroke-width="1.4"/><rect x="2.6" y="2.6" width="15" height="7.8" rx="2" fill="currentColor"/><path d="M25 4.4v4.2" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
    wifi='<svg width="18" height="13" viewBox="0 0 18 13" aria-hidden="true"><path d="M1 4.6a11.6 11.6 0 0 1 16 0M4 7.8a7.2 7.2 0 0 1 10 0" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="9" cy="11" r="1.6" fill="currentColor"/></svg>'
    def frame(inner,name): return f'''<figure style="flex:none;margin:0"><div style="position:relative;width:390px;height:844px;border:12px solid #04080F;border-radius:52px;background:#04080F;box-shadow:0 0 0 1.5px var(--line)"><div style="position:relative;width:390px;height:844px;overflow:hidden;border-radius:40px">{inner}<div aria-hidden="true" style="position:absolute;z-index:5;inset:0;pointer-events:none;color:var(--ink)"><span style="position:absolute;left:185px;top:14px;width:20px;height:20px;border-radius:50%;background:#000"></span><span style="position:absolute;left:28px;top:14px;font-size:15px;line-height:20px;font-weight:600">9:30</span><span style="position:absolute;right:26px;top:18px;display:flex;gap:7px;align-items:center">{wifi}{bat}</span><span style="position:absolute;left:141px;bottom:8px;width:108px;height:4px;border-radius:3px;background:var(--ink)"></span></div></div></div><figcaption style="margin-top:16px;text-align:center;font-size:19px;line-height:26px;font-weight:650">{name}</figcaption></figure>'''
    today=still(A.today(D),head='One more idea and the sun is up',sub='2 of 3 ideas today, the goal you chose',pic='The Nemwer bull. The sun between its horns is half up',sunY='71')
    tone=lambda k,on,lit,n:{f'{k}{i}{c}':v for i in range(n) for c,v in ((('.c',D['ink'] if i==on else D['soft']),('.b',lit if i==on else 'transparent')))}
    was=still(A.subjects(t=D),**tone('a',0,D['sky'],7))
    now=still(A.map_(t=D),**{f'lc{i}':D['ink'] if i==0 else D['soft'] for i in range(4)},**{f'lb{i}':D['ground'] if i==0 else 'transparent' for i in range(4)})
    back=f'''<div style="position:absolute;inset:0">{was}</div><div style="position:absolute;inset:0;background:rgba(4,9,20,.5)"></div><div style="position:absolute;left:0;top:0;width:390px;height:844px;overflow:hidden;border-radius:36px;transform-origin:100% 50%;transform:translateX(-10px) scale(.8);box-shadow:0 18px 60px rgba(4,9,20,.7)">{now}</div><span aria-hidden="true" style="position:absolute;z-index:4;left:10px;top:398px;width:48px;height:48px;border-radius:24px;background:var(--action);color:var(--onaction);display:flex;align-items:center;justify-content:center">{ic("back",24,2.6)}</span>'''
    item=lambda a,b:f'<div><dt style="font-weight:650">{a}</dt><dd style="margin:2px 0 0;font-size:17px;line-height:25px;color:var(--soft)">{b}</dd></div>'
    ln=lambda u,x:f'<a href="{u}" target="_blank" rel="noopener">{x}</a>'
    body=f'''<div style="{BASE}width:1440px;height:1040px;padding:56px;background:var(--ground);display:flex;gap:56px">{frame(today,'The menu')}{frame(back,'On the way back')}
<section style="flex:1;min-width:0">{h2('At home on Android',36)}<p style="margin:14px 0 26px;font-size:18px;line-height:27px;text-wrap:pretty">Lessons, pictures and words are the same as on the website. The app only takes on the habits of the phone.</p>
<dl style="margin:0;display:flex;flex-direction:column;gap:20px;font-size:18px;line-height:25px">{item('The menu','Four places along the lower edge, with a pill behind the open one.')}{item('Going back','Swipe in from either side. You see the page you came from before you let go.')}{item('Big enough to tap','Every button is at least 48 high and 48 wide, as Google asks.')}{item('Your settings','Text size, less motion and the screen reader follow what you chose in your phone.')}{item('Gifts','Ko-fi and PayPal live on nemwer.com, not in the app. '+ln('https://support.google.com/googleplay/android-developer/answer/9858738','Google Play')+' allows links to gifts only for registered charities.')}</dl>
<p style="margin:26px 0 0;font-size:15px;line-height:22px;color:var(--soft)">From Google’s guides on {ln('https://m3.material.io/components/navigation-bar/overview','the menu')}, {ln('https://developer.android.com/design/ui/mobile/guides/patterns/predictive-back','going back')} and {ln('https://support.google.com/accessibility/android/answer/7101858','the size of what you tap')}.</p></section></div>'''
    return page('The app on Android',body,w=1440,h=1040,t=D)
if __name__=='__main__':
    add('BlockLook',look(),1280,1134); add('BlockSuns',suns(),1280,1400); add('BlockSigns',signs(),1280,990); add('BlockStages',stages(),1280,1480); add('BlockAnimals',animals(),1280,1890); add('BlockPhones',android(),1440,1040)
