"""The whole lesson "The cat in the box", built from the lesson data (`lesson_data.py`), shared by phone and website, and the screen after it."""
from exkit import *
import saving as SV, lesson_data as LD, scene as SC
from p_app import add, PHONE

SCROLL='overflow-y:auto;overflow-x:hidden;scrollbar-width:none;'
def src(n): return f'<button type="button" onClick="{{{{ src.s{n} }}}}" aria-label="Source {n}" data-small="1" style="border:0;background:none;padding:18px 22px 17px 20px;margin:-18px -20px -17px -19px;color:var(--action);font-size:13px;line-height:1;font-weight:700;vertical-align:super;cursor:pointer">{n}</button>'
def p(t,web=False): return f'<p style="margin:0;font-size:{"clamp(17px,1.5vw,20px);line-height:1.55" if web else "17px;line-height:26px"};text-wrap:pretty">{t}</p>'
def h1(t,web=False): return f'<h1 style="{H}font-size:{"clamp(29px,3.3vw,42px);line-height:1.13" if web else "28px;line-height:33px"}">{t}</h1>'

MIX={'atom':[2,4,0,3,1],'word':['number','both','one','hides','combines'],'hidden':[1,0,2],'open':[2,0,3,1]}
KEYS=[['t','t'],['1','1'],['2','2'],['3','3'],['⌫','del'],['xⁿ','^'],['/','/'],['(','('],[')',')'],['−','-']]

_WEX=LD.STEP['wait']['exercise']
_WCTRL=_WEX['controls'][0]
GRAPH=f'''<div style="display:flex;flex-direction:column;gap:12px"><svg viewBox="0 0 342 202" width="100%" role="img" aria-label="{html.escape(LD.curl(_WEX['graph']['alt']))}" style="display:block"><g stroke="var(--line)" stroke-width="1.5"><path d="M40 12H334M40 52H334M40 92H334M40 132H334"/></g><path d="M40 172H334" stroke="var(--ink)" stroke-width="2"/><g font-family="Commissioner,sans-serif" font-size="13" fill="var(--soft)"><text x="34" y="17" text-anchor="end">100%</text><text x="34" y="97" text-anchor="end">50%</text><text x="34" y="176" text-anchor="end">0</text><text x="98.8" y="192" text-anchor="middle">1 h</text><text x="157.6" y="192" text-anchor="middle">2 h</text><text x="216.4" y="192" text-anchor="middle">3 h</text><text x="275.2" y="192" text-anchor="middle">4 h</text></g><path d="{{{{ x.pa }}}}" fill="none" stroke="var(--blue)" stroke-width="4" stroke-linecap="round"/><path d="{{{{ x.pb }}}}" fill="none" stroke="var(--gold)" stroke-width="4" stroke-linecap="round"/><path d="{{{{ x.pl }}}}" stroke="var(--ink)" stroke-width="2" stroke-dasharray="3 5"/><circle cx="{{{{ x.px }}}}" cy="{{{{ x.ya }}}}" r="7" fill="var(--blue)" stroke="var(--ground)" stroke-width="2.5"/><circle cx="{{{{ x.px }}}}" cy="{{{{ x.yb }}}}" r="7" fill="var(--gold)" stroke="var(--ground)" stroke-width="2.5"/><g font-family="Commissioner,sans-serif" font-size="15" font-weight="650" fill="var(--ink)"><text x="332" y="34" text-anchor="end">asleep</text><text x="332" y="160" text-anchor="end">awake</text></g></svg>
<label style="display:block;font-size:16px;line-height:22px"><span style="display:flex;justify-content:space-between"><span>{html.escape(LD.curl(_WCTRL['label']))}</span><b>{{{{ x.hours }}}}</b></span><input type="range" min="{_WCTRL['from']}" max="{_WCTRL['to']}" step="{_WCTRL['step']}" value="{{{{ x.v }}}}" onInput="{{{{ x.type }}}}" style="display:block;width:100%;height:48px;margin:0;accent-color:var(--action)"></label>
<div aria-live="polite" style="display:flex;gap:26px;font-size:16px;line-height:22px"><span style="display:flex;align-items:center;gap:8px"><i style="width:12px;height:12px;border-radius:50%;background:var(--blue)"></i>Awake <b>{{{{ x.awake }}}}</b></span><span style="display:flex;align-items:center;gap:8px"><i style="width:12px;height:12px;border-radius:50%;background:var(--gold)"></i>Asleep <b>{{{{ x.asleep }}}}</b></span></div></div>'''

WAIT_FN=""", goal: (t) => Math.abs(0.25 - Math.pow(2, -t)) < 0.01, view: (t) => { const X = (h) => 40 + h * 58.8, Y = (c) => 172 - c * 160, line = (f) => Array.from({ length: 41 }, (_, i) => (i ? 'L' : 'M') + X(i / 8).toFixed(1) + ' ' + Y(f(i / 8)).toFixed(1)).join(''), aw = (h) => Math.pow(2, -h), pc = (c) => (c * 100).toFixed(c * 100 % 1 ? 1 : 0) + '%'; return { pa: line(aw), pb: line((h) => 1 - aw(h)), pl: 'M' + X(t) + ' 12V172', px: X(t), ya: Y(aw(t)), yb: Y(1 - aw(t)), hours: t + ' h', awake: pc(aw(t)), asleep: pc(1 - aw(t)) }; }"""

def stands(rows,web=False):
    sz='18px;line-height:24px' if web else '16px;line-height:22px'
    return f'<dl style="margin:0;display:grid;grid-template-columns:auto 22px 1fr;gap:0 8px;font-size:{sz}">'+''.join(f'<dt style="padding:9px 0;font-weight:600">{a}</dt><dd aria-hidden="true" style="margin:0;padding:19px 0 0"><span style="display:block;height:2px;background:var(--line)"></span></dd><dd style="margin:0;padding:9px 0">{b}</dd>' for a,b in rows)+'</dl>'

def step_parts(b,k,web=False):
    st=LD.STEP[k]
    label=''
    if st.get('unsettled'): label=f'<p style="margin:0;display:flex;align-items:center;gap:8px;font-size:16px;font-weight:650;color:var(--action)">{sun("ready",24)}Scientists do not agree on this yet</p>'
    elif st.get('challenge'): label=f'<p style="margin:0;display:flex;align-items:center;gap:8px;font-size:16px;font-weight:650;color:var(--ink)">{sun("mastered",30)}A challenge, if you like</p>'
    title=h1(LD.curl(st['title']),web)
    text=''.join(p(x,web) for x in b.html(st['text']))
    model=None; visual=''
    v=st.get('visual')
    if v:
        cap=b.html(v['caption'])[0] if v.get('caption') else ''
        if v['type']=='model':
            model=(v.get('animation') or '',html.escape(LD.curl(v['alt'])),cap)
        elif v['type']=='image':
            vis=LD.drawing(v)
            visual=f'<figure style="margin:0">{vis}'+(f'<figcaption style="margin:6px 0 0;font-size:15px;line-height:21px;color:var(--soft);text-wrap:pretty">{cap}</figcaption>' if cap else '')+'</figure>'
        elif v['type']=='table':
            vis=LD.table(b,v,size=18 if web else 17)
            visual=f'<figure style="margin:0">{vis}'+(f'<figcaption style="margin:8px 0 0;font-size:15px;line-height:21px;color:var(--soft);text-wrap:pretty">{cap}</figcaption>' if cap else '')+'</figure>'
    analogy=None
    if st.get('analogy'):
        a=st['analogy']
        stf=stands([(b.html(r['here'])[0],b.html(r['means'])[0]) for r in a['stands_for']],web)
        stp=f'<div style="padding:16px 18px;border-radius:22px;background:var(--sky)"><h2 style="margin:0 0 4px;font-size:16px;line-height:22px;font-weight:650">Where the picture stops working</h2><p style="margin:0;font-size:{17 if web else 16}px;line-height:{26 if web else 24}px">{b.html(a["stops_working"])[0]}</p></div>'
        analogy=(stf,stp)
    ex_type=None; ex_html=''; ex_data=None
    if st.get('exercise'):
        ex_type=st['exercise']['type']
        ask=ASK.replace('font-size:19px;line-height:26px','font-size:clamp(19px,1.8vw,23px);line-height:1.32') if web else ASK
        ex_html=ask+(GRAPH if ex_type=='explore' else M[ex_type])
        ex_data=b.exercise(k,mix=MIX.get(k),keys=KEYS if k=='halving' else None)
    return dict(k=k,label=label,title=title,text=text,model=model,visual=visual,analogy=analogy,ex_type=ex_type,ex_html=ex_html,ex_data=ex_data)

def phone_step(sp):
    parts=[]
    if sp['model']:
        anim,alt,cap=sp['model']
        if anim:
            parts.append(f'<div style="position:relative;height:312px;margin:0 -24px;background:var(--sky);overflow:hidden">{horizon(214,h=400,curve=40,over=50)}{SC.story("position:absolute;left:0;top:0;width:390px;",alt)}</div>')
            parts.append(f'<div style="display:flex;justify-content:center;margin-top:-8px">{SC.againbtn("background:var(--sky);")}</div>')
        else:
            parts.append(f'<div style="position:relative;height:282px;margin:0 -24px;background:var(--sky);overflow:hidden">{horizon(184,h=400,curve=40,over=50)}{SC.turning("position:absolute;left:0;top:-24px;width:390px;",alt)}{SC.turnbtn("position:absolute;right:18px;top:6px;")}</div>')
        if cap: parts.append(f'<p style="margin:-6px 0 0;font-size:15px;line-height:21px;color:var(--soft);text-wrap:pretty">{cap}</p>')
    if sp['label']: parts.append(sp['label'])
    parts.append(sp['title'])
    parts.append(sp['text'])
    if sp['visual']: parts.append(sp['visual'])
    if sp['analogy']: parts.extend(sp['analogy'])
    if sp['ex_html']: parts.append(sp['ex_html'])
    return ''.join(parts)

def web_step(sp):
    col=lambda flex,inner,gap=20: f'<div style="position:relative;flex:{flex};min-width:0;display:flex;flex-direction:column;gap:{gap}px">{inner}</div>'
    if sp['k']=='meet':
        _,alt,cap=sp['model']
        sc=f'''<div style="position:relative;flex:1.35 1 460px;min-width:0"><div aria-hidden="true" style="position:absolute;left:-60vw;right:-60vw;top:63%;height:2600px;background:var(--ground);border-radius:50% 50% 0 0 / 90px 90px 0 0"></div><div style="position:relative;max-width:690px;margin:-34px auto 0">{SC.turning('',alt)}{SC.turnbtn('position:absolute;right:12px;top:40px;')}</div>'''+(f'<p style="position:relative;margin:4px 0 0;text-align:center;font-size:16px;line-height:23px;color:var(--soft);text-wrap:pretty">{cap}</p>' if cap else '')+'</div>'
        return sc+col('1 1 340px',sp['title']+sp['text'])
    if sp['analogy']:
        stf,stp=sp['analogy']
        return col('1 1 380px',sp['label']+sp['title']+sp['text']+stp)+col('1 1 380px',sp['visual']+stf)
    left=sp['label']+sp['title']+sp['text']+sp['visual']
    if sp['model']:
        _,alt,cap=sp['model']
        left+=f'''<figure style="margin:0"><div style="position:relative;border-radius:30px;background:var(--sky);overflow:hidden"><div aria-hidden="true" style="position:absolute;left:-8%;right:-8%;top:64%;height:60%;background:var(--sky2);border-radius:50% 50% 0 0 / 50px 50px 0 0"></div>{SC.story('width:100%;',alt)}<div style="position:relative;display:flex;justify-content:center;padding:0 0 18px">{SC.againbtn('')}</div></div>'''+(f'<figcaption style="margin:8px 0 0;font-size:15px;line-height:21px;color:var(--soft);text-wrap:pretty">{cap}</figcaption>' if cap else '')+'</figure>'
    return col('1 1 380px',left)+col('1 1 380px',sp['ex_html'],18)

def ex_js(exs):
    parts=[]
    for k,e in exs.items():
        j=json.dumps(e,ensure_ascii=False)
        if k=='wait': j=j[:-1]+WAIT_FN+' }'
        parts.append(f'{k}: {j}')
    return 'const EX = {\n'+',\n'.join(parts)+'\n};\n'

def card_sheet(sources_href,web=False):
    box=('position:fixed;z-index:3;right:clamp(12px,4vw,48px);bottom:clamp(12px,4vw,40px);box-sizing:border-box;width:min(460px,calc(100% - 24px));max-height:76vh;overflow-y:auto;padding:24px 26px;background:var(--panel);box-shadow:0 0 0 1.5px var(--line),0 14px 44px rgba(11,23,48,.18);border-radius:28px'
         if web else 'position:absolute;z-index:3;left:0;right:0;bottom:0;max-height:72%;overflow-y:auto;padding:24px 24px 36px;background:var(--panel);box-shadow:0 0 0 1px var(--line),0 -10px 34px rgba(11,23,48,.16);border-radius:26px 26px 0 0')
    hsz='24px;line-height:30px' if web else '22px;line-height:28px'
    tsz='18px;line-height:27px' if web else '17px;line-height:25px'
    return cond('sheet',f'''<section role="dialog" aria-label="{{{{ card.label }}}}" style="{box}">
<div style="display:flex;align-items:flex-start;gap:12px"><h2 style="{H}flex:1;font-size:{hsz}">{{{{ card.head }}}}</h2><button type="button" onClick="{{{{ hide }}}}" aria-label="Close" style="width:48px;height:48px;margin:-10px -12px 0 0;border:0;background:none;color:var(--soft);cursor:pointer;display:flex;align-items:center;justify-content:center">{ic("close")}</button></div>
{cond('card.isTerm',f'<p style="margin:6px 0 0;font-size:{tsz};text-wrap:pretty">'+rich('card.body')+'</p>','false')}
{cond('card.isSrc',f'<sc-for list="{{{{ card.works }}}}" as="wk" hint-placeholder-count="1"><div style="margin-top:12px;padding-top:12px;border-top:{{{{ wk.sep }}}}"><p style="margin:0;font-size:15px;line-height:21px;color:var(--soft)">{{{{ wk.a }}}}</p><h3 style="margin:2px 0 0;font-size:18px;line-height:24px;font-weight:650;text-wrap:pretty">{{{{ wk.t }}}}</h3><sc-for list="{{{{ wk.e }}}}" as="ev" hint-placeholder-count="1"><p style="margin:8px 0 0;font-size:16px;line-height:24px;text-wrap:pretty">{words("ev.x")}</p><p style="margin:4px 0 0;font-size:14px;line-height:20px;color:var(--soft)">{{{{ ev.p }}}}</p></sc-for></div></sc-for><a href="{sources_href}" style="display:inline-flex;align-items:center;min-height:48px;margin:4px 0 -6px;font-weight:600;text-decoration:none">All sources of this lesson</a>','false')}
</section>''','false')

def lesson_logic(web=False):
    top="k === 'meet' ? 'var(--sky)' : 'var(--ground)'" if web else "(k === 'meet' || k === 'open') ? 'var(--sky)' : 'var(--ground)'"
    pad="" if web else "pad: (k === 'meet' || k === 'open') ? '0' : '14px', "
    return '''const s = this.state, k = ORDER[s.i], E = EX[k], put = (p) => this.setState(p);
const open = (i) => put({ card: { src: i } });
const move = (d) => { const i = Math.min(ORDER.length - 1, s.i + d); put({ i, card: null, ...fresh(EX[ORDER[i]]) }); };
const at = {}, term = {}, src = {}; ORDER.forEach((n) => { at[n] = n === k; });
Object.keys(TERMS).forEach((n) => { term[n] = () => put({ card: { term: n } }); });
CITES.forEach((_, i) => { src['c' + i] = () => open(i); });
const x = draw(E, s, put, open); x.size = '18px'; x.align = 'left'; x.cols = 2;
const card = !s.card ? { label: '', head: '', isTerm: false, isSrc: false, body: [], works: [] }
  : s.card.term ? { label: TERMS[s.card.term][0], head: TERMS[s.card.term][0], isTerm: true, isSrc: false, body: rich(TERMS[s.card.term][1], open), works: [] }
  : (() => { const c = CITES[s.card.src]; return { label: c.l, head: c.l, isTerm: false, isSrc: true, body: [], works: c.w.map((wk, j) => ({ a: wk.a, t: wk.t, sep: j ? '1.5px solid var(--line)' : '0', e: wk.e.map((ev) => ({ x: rich(ev.x), p: ev.p })) })) }; })();
'''+SC.LOGIC+SV.logic('k')+f'''
return {{ x, f: foot(E, s, put, open), sv, at, term, src, box, main: (n) => {{ this.main = n; }}, go: () => move(1), last: s.i === ORDER.length - 1, notlast: s.i < ORDER.length - 1,
  pos: (s.i / (ORDER.length - 1)) * 100, where: 'Step ' + (s.i + 1) + ' of ' + ORDER.length, top: {top}, {pad}
  sheet: !!s.card, card, hide: () => put({{ card: null }}) }};'''

def lesson(step=0,state='',t=L,sfx='',title='The cat in the box',only=False):
    b=LD.Book(size=13)
    keys=[LD.ORDER[step]] if only else LD.ORDER
    exs={}; used=[]; body=''
    for k in keys:
        sp=step_parts(b,k,web=False)
        if sp['ex_type']: used.append(sp['ex_type']); exs[k]=sp['ex_data']
        m=phone_step(sp)
        body+=f'<sc-if value="{{{{ at.{k} }}}}" hint-placeholder-val="{{{{ {"true" if k==LD.ORDER[step] else "false"} }}}}"><div style="display:flex;flex-direction:column;gap:16px">{m}</div></sc-if>\n'
    if only: body=re.sub(r'^<sc-if[^>]*>|</sc-if>\n$','',body)
    plain=cond('f.plain',f'<div style="padding:8px 24px 34px;background:var(--ground)">{btn("Continue",on="go",extra="width:100%;")}</div>','true')
    ft=foot('go').replace('PLAIN',plain)
    if only:
        ft=ft.replace(btn('Continue',on='go',kind='dark',extra='width:100%;'),btn('Continue','Lesson'+sfx+'.dc.html',kind='dark',extra='width:100%;')).replace(btn('Move on',on='go',kind='sky',extra='flex:none;'),btn('Move on','Lesson'+sfx+'.dc.html',kind='sky',extra='flex:none;')).replace(btn('Continue',on='go',extra='width:100%;'),btn('Continue','Lesson'+sfx+'.dc.html',extra='width:100%;'))
        if not used: ft=f'<footer style="flex:none;padding:8px 24px 34px;background:var(--ground)">{btn("Continue","Lesson"+sfx+".dc.html",extra="width:100%;")}</footer>'
    end=btn('Finish','LessonDone'+sfx+'.dc.html',kind='dark',extra='width:100%;'); nxt=btn('Continue',on='go',kind='dark',extra='width:100%;')
    ft=ft.replace(nxt,cond('notlast',nxt)+cond('last',end,'false'))
    ft=ft.replace(btn("Move on",on='go',kind="sky",extra="flex:none;"),cond('notlast',btn("Move on",on='go',kind="sky",extra="flex:none;"))+cond('last',btn("Finish",'LessonDone'+sfx+'.dc.html',kind="sky",extra="flex:none;"),'false'))
    html_=f'''<div style="{PHONE}background:var(--ground);display:flex;flex-direction:column">
<header style="flex:none;box-sizing:border-box;padding:52px 12px 2px;display:flex;align-items:center;gap:6px;background:{{{{ top }}}}">
<a href="Map{sfx}.dc.html" aria-label="Leave the lesson" style="flex:none;width:48px;height:48px;display:flex;align-items:center;justify-content:center;color:var(--ink)">{ic('close')}</a>
<div role="img" aria-label="{{{{ where }}}}" style="flex:1;position:relative;height:44px;margin:0 10px 0 6px"><span style="position:absolute;left:0;right:0;top:21px;height:3px;border-radius:2px;background:var(--line)"></span><span style="position:absolute;left:0;top:21px;height:3px;border-radius:2px;background:var(--ink);width:{{{{ pos }}}}%;transition:width .5s"></span><span style="position:absolute;left:{{{{ pos }}}}%;top:13px;width:20px;height:20px;margin-left:-10px;border-radius:50%;background:var(--gold);transition:left .5s"></span></div>
{SV.savebtn(css='margin-right:-8px;')}<a href="Sources{sfx}.dc.html" style="flex:none;height:48px;padding:0 10px;display:flex;align-items:center;font-size:16px;font-weight:600;text-decoration:none">Sources</a>
</header>
<div style="flex:none;background:{{{{ top }}}}">{SV.strip('Saved'+sfx+'.dc.html')}</div>
<main ref="{{{{ main }}}}" style="flex:1;min-height:0;{SCROLL}padding:{{{{ pad }}}} 24px 64px">
{body}</main>
{ft}
{card_sheet('Sources'+sfx+'.dc.html',web=False)}
</div>'''
    methods=SC.METHODS+'''componentDidMount() { if (this.main && this.state.res) { this.res = this.state.res; const a = this.main.querySelector('[data-ask]'); if (a) this.main.scrollTop += a.getBoundingClientRect().top - this.main.getBoundingClientRect().top - 12; } }
componentDidUpdate() { if (this.main && this.seen !== this.state.i) { this.seen = this.state.i; this.main.scrollTop = 0; } if (this.main && this.res !== this.state.res) { this.res = this.state.res; if (this.res) { const a = this.main.querySelector('[data-ask]'); if (a) this.main.scrollTop += a.getBoundingClientRect().top - this.main.getBoundingClientRect().top - 12; } } }'''
    pre=b.js()+engine(*used)+ex_js(exs)+f'const ORDER = {json.dumps(LD.ORDER)};\n'
    st=f"{{ i: {step}, {SC.STATE}, card: null, {SV.STATE}, ...fresh(EX[ORDER[{step}]]){', '+state if state else ''} }}"
    return page(title,html_,lesson_logic(web=False),state=st,pre=pre,t=t,css=RISE+(SC.STORYCSS if 'open' in keys else ''),methods=methods)

def done_ideas():
    short={'quantum-mechanics/superposition':'A combination of possible states','quantum-mechanics/born-rule':'Square an amplitude, get a chance','quantum-mechanics/decoherence':'Air and light hide superpositions'}
    return [(LD.curl(LD.CONCEPT[c]['title']),short[c]) for c in LD.LESSON['teaches']]

def done(t=L,sfx=''):
    S=.36; W=round(640*S); H_=round(860*S)
    new=done_ideas()
    rows=''.join(f'<li style="display:flex;align-items:center;gap:8px;min-height:48px"><span style="flex:1;min-width:0"><b style="display:block;font-size:17px;line-height:22px;font-weight:650">{a}</b><span style="display:block;font-size:15px;line-height:20px;color:var(--soft)">{b}</span></span><button type="button" onClick="{{{{ t{i} }}}}" aria-pressed="{{{{ on{i} }}}}" aria-label="Save {a}" style="flex:none;width:48px;height:48px;margin-right:-12px;padding:0;border:0;background:none;color:var(--action);cursor:pointer;display:flex;align-items:center;justify-content:center">{cond(f"on{i}",SV.FILLED,"false")}{cond(f"off{i}",ic("save"),"true")}</button></li>' for i,(a,b) in enumerate(new))
    tag='position:absolute;top:452px;text-align:center;font-size:15px;line-height:20px;color:var(--soft)'
    body=f'''<div style="{PHONE}background:var(--sky)">
<h1 style="{H}position:absolute;left:24px;right:24px;top:62px;font-size:30px;line-height:35px">The sun is up.<br>One more idea is yours.</h1>
{horizon(416,curve=34)}
<div role="img" aria-label="The Nemwer bull with the whole sun between its horns" style="position:absolute;left:8px;top:142px;width:{W}px;height:{H_}px"><img src="{asset('bull-sun.webp')}" alt="" style="position:absolute;left:{(320-130)*S:.0f}px;top:0;width:{260*S:.0f}px;height:{260*S:.0f}px;transform:translateY(20px);animation:up 1.5s cubic-bezier(.2,.8,.2,1)"><img src="{asset('bull-front.webp')}" alt="" style="position:absolute;inset:0;width:100%;height:100%"></div>
<div role="img" aria-label="The cat of this chapter. Half of the raw stone is polished now." style="position:absolute;left:246px;top:246px;width:126px;height:198px"><img src="{asset('cat-stone-375.webp')}" alt="" style="position:absolute;inset:0;width:126px"><img src="{asset('cat-stone-500.webp')}" alt="" style="position:absolute;inset:0;width:126px;animation:gleam 1.3s 1.1s ease-out backwards"></div>
<p style="{tag};left:8px;width:{W}px;margin:0">Today, 3 of 3</p><p style="{tag};left:236px;width:146px;margin:0">The cat, 4 of 8</p>
<main style="position:absolute;left:24px;right:24px;top:492px">
<ul style="margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:4px">{rows}</ul>
<p style="margin:10px 0 14px;font-size:16px;line-height:23px;color:var(--soft)">They come back tomorrow for a short review, before they start to sink.</p>
{btn('Next: Which slit did it take?','Map'+sfx+'.dc.html',extra='width:100%;')}
{btn('That is enough for today','Main'+sfx+'.dc.html',kind='plain',extra='width:100%;min-height:48px;margin-top:4px;font-size:16px;')}
</main></div>'''
    logic='const s = this.state, t = (i) => () => this.setState({ [\'k\' + i]: !s[\'k\' + i] });\nreturn { '+', '.join(f"on{i}: !!s.k{i}, off{i}: !s.k{i}, t{i}: t({i})" for i in range(3))+' };'
    return page('Lesson finished',body,logic,state='{ k0: true }',t=t,css='@keyframes up{from{transform:translateY(118px)}}@keyframes gleam{from{opacity:0;filter:brightness(2.2)}60%{opacity:1;filter:brightness(1.7)}}')

if __name__=='__main__':
    for t,x in LOOKS:
        k=dict(t=t,sfx=x); add('Lesson'+x,lesson(**k)); add('LessonCoin'+x,lesson(2,title='An everyday picture',only=True,**k)); add('LessonGraph'+x,lesson(5,'v: 2',title='Moving a live graph',only=True,**k))
        add('LessonRight'+x,lesson(7,"v: 1, res: 'right', say: EX.hidden.options[1].say",title='A right answer',only=True,**k)); add('LessonWrong'+x,lesson(4,"v: '60', res: 'wrong', say: EX.square.wrong[0][1]",title='A wrong answer',only=True,**k)); add('LessonDone'+x,done(**k))
