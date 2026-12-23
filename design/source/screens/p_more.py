"""Review, sources, collection and one figure (phone)."""
from exkit import *
from p_app import add, PHONE
from p_lesson import h1, p, src, SCROLL
import math
import saving as SV
# ---------------------------------------------------------------- review: the sky of what you know
KNOW=[('The cat in the box','Quantum mechanics',74,0),('Electrons make waves','Quantum mechanics',195,0),('Vectors','Mathematics',316,0),
 ('Slopes','Mathematics',128,1),('Cell membranes','Cell biology',262,1),('Light comes in packets','Quantum mechanics',52,4),('How leaves catch light','Botany',172,6),('Atoms and elements','Chemistry',300,5),
 ('Powers','Mathematics',104,16),('What a gene is','Genetics',232,12),('Newton’s second law','Physics',344,14),('Waves','Physics',158,40),('The water cycle','Agriculture',286,34)]
def review(t=L,sfx=''):
    HZ=452; up=lambda d: round(HZ-58*math.log2(1+d) if d else HZ)
    lines=''.join(f'<path d="M0 {up(d)+9}Q195 {up(d)-9} 390 {up(d)+9}" fill="none" stroke="var(--line)" stroke-width="1.5" stroke-dasharray="2 7" stroke-linecap="round"/><text x="12" y="{up(d)-1}" font-size="13" fill="var(--soft)">{n}</text>' for d,n in((1,'tomorrow'),(7,'in a week'),(30,'in a month')))
    data=json.dumps([[n,s,x,(HZ-2 if not d else up(d)),{0:'today',1:'tomorrow'}.get(d,f'in {d} days')] for n,s,x,d in KNOW],ensure_ascii=False)
    body=f'''<div style="{PHONE}background:var(--sky)">
<header style="position:absolute;left:24px;right:24px;top:62px"><h1 style="{H}font-size:30px;line-height:35px">Three ideas are sinking</h1></header>
<svg viewBox="0 0 390 460" width="390" height="460" aria-hidden="true" style="position:absolute;left:0;top:0;font-family:Commissioner,sans-serif">{lines}</svg>
<sc-for list="{{{{ suns }}}}" as="s" hint-placeholder-count="13"><button type="button" onClick="{{{{ s.pick }}}}" aria-label="{{{{ s.label }}}}" aria-pressed="{{{{ s.on }}}}" style="position:absolute;left:{{{{ s.x }}}}px;top:{{{{ s.y }}}}px;width:48px;height:48px;margin:-24px 0 0 -24px;padding:0;border:0;background:none;cursor:pointer;display:flex;align-items:center;justify-content:center"><span style="width:{{{{ s.d }}}}px;height:{{{{ s.d }}}}px;border-radius:50%;background:var(--gold);box-shadow:0 0 0 4px var(--sky),0 0 0 {{{{ s.ring }}}}px var(--action)"></span></button></sc-for>
<div aria-hidden="true" style="position:absolute;left:-70px;right:-70px;top:{HZ-8}px;height:500px;background:var(--ground);border-radius:50% 50% 0 0 / 34px 34px 0 0;pointer-events:none"></div>
<svg viewBox="0 0 390 60" width="390" height="60" aria-hidden="true" style="position:absolute;left:0;top:{HZ-8}px">{''.join(f'<path d="M{x-17} {y}A17 17 0 0 0 {x+17} {y}" fill="none" stroke="var(--edge)" stroke-width="2.4" stroke-linecap="round"/>' for x,y in((74,11),(195,6),(316,11)))}</svg>
<main style="position:absolute;left:24px;right:24px;top:500px">
<p aria-live="polite" style="margin:0;min-height:50px;font-size:17px;line-height:25px"><b style="font-weight:650">{{{{ name }}}}</b><br><span style="color:var(--soft)">{{{{ info }}}}</span></p>
<p style="margin:14px 0 18px;font-size:16px;line-height:23px;color:var(--soft);text-wrap:pretty">Each sun is an idea you know. When one touches the horizon, a short review lifts it again. Late? It only sinks a little more.</p>
{btn('Lift them, 5 cards','ReviewCard'+sfx+'.dc.html',extra='width:100%;')}
</main>
{tabbar('review',sfx)}
</div>'''
    logic='''const p = this.state.p, k = KNOWN[p];
return { name: k[0], info: k[1] + ', comes back ' + k[4],
  suns: KNOWN.map((n, i) => ({ x: n[2], y: n[3], d: i < 3 ? 36 : 28, on: i === p, ring: i === p ? 7 : 0, label: n[0] + ', ' + n[1] + ', comes back ' + n[4], pick: () => this.setState({ p: i }) })) };'''
    return page('Review',body,logic,state='{ p: 1 }',pre='const KNOWN = '+data+';',t=t)
# ---------------------------------------------------------------- a card
def rate(i):
    cy=[50,42,28,14][i]; s=f'<circle cx="38" cy="{cy}" r="10.6" fill="var(--gold)"/>'
    if i==0: s='<path d="M27 46A11 11 0 0 0 49 46" fill="none" stroke="var(--edge)" stroke-width="2.6" stroke-linecap="round"/>'
    if i==1: s='<path d="M27 42A11 11 0 0 1 49 42Z" fill="var(--gold)"/>'
    return f'<svg viewBox="0 0 76 60" width="100%" height="60" preserveAspectRatio="xMidYMid meet" aria-hidden="true" style="display:block">{s}</svg>'
CARDS='''const CARDS = [
['What is a superposition?', 'A combination of possible states, with one amplitude for each.', 'The cat in the box'],
['An amplitude is 0.5. What is the chance of finding that state?', '25%. Square the amplitude, 0.5 × 0.5 = 0.25.', 'The cat in the box'],
['Electrons go through two slits, one at a time. What builds up on the screen?', 'Bright and dark stripes, the pattern that waves make.', 'Electrons make waves'],
['Why does nobody ever see a cat in a superposition?', 'Air and light keep hitting it and carry away traces of its state. This is decoherence.', 'The cat in the box'],
['An arrow goes 3 to the right and 4 up. How long is it?', '5. Square both, add them and take the root: 9 + 16 = 25.', 'Vectors']];
const RATE = [['Forgot', '10 minutes'], ['Hard', 'tomorrow'], ['Good', '2 days'], ['Easy', '8 days']];
'''
def card(shown=False,t=L,sfx=''):
    rates=''.join(f'<button type="button" onClick="{{{{ r{i} }}}}" style="flex:1;min-width:0;padding:0 0 8px;border:0;background:none;color:var(--ink);cursor:pointer;position:relative"><span style="display:block;border-bottom:2.5px solid var(--ink);margin-bottom:19px;height:44px;overflow:visible">{rate(i)}</span><span style="display:block;font-size:17px;line-height:21px;font-weight:650">{n}</span><span style="display:block;font-size:13px;line-height:18px;color:var(--soft)">{d}</span></button>' for i,(n,d) in enumerate((('Forgot','10 minutes'),('Hard','tomorrow'),('Good','2 days'),('Easy','8 days'))))
    fin=''.join(f'<li style="display:flex;align-items:center;gap:12px;min-height:44px;font-size:17px">{sun("learned",30)}<span>{n}</span></li>' for n in('The cat in the box','Electrons make waves','Vectors'))
    body=f'''<div style="{PHONE}background:var(--sky)">
<div aria-hidden="true" style="position:absolute;left:135px;top:{{{{ sunTop }}}}px;width:120px;height:120px;border-radius:50%;background:var(--gold);transition:top .8s cubic-bezier(.3,1.2,.4,1)"></div>
{horizon(270,h=640)}
<div aria-hidden="true" style="position:absolute;left:135px;top:{{{{ sunTop }}}}px;width:120px;height:120px;box-sizing:border-box;border-radius:50%;border:3px solid var(--line);clip-path:inset({{{{ cut }}}}px 0 0 0);opacity:{{{{ hollow }}}}"></div>
<header style="position:absolute;left:12px;right:20px;top:50px;display:flex;align-items:center;gap:8px"><a href="Review{sfx}.dc.html" aria-label="Leave the review" style="width:48px;height:48px;display:flex;align-items:center;justify-content:center;color:var(--ink)">{ic('close')}</a><span style="flex:1"></span><span style="font-size:16px;font-weight:600">{{{{ count }}}}</span>{cond('going',SV.savebtn(label='Save this card'),'true')}</header>
<div style="position:absolute;z-index:1;left:0;right:0;top:102px">{SV.strip('Saved'+sfx+'.dc.html')}</div>
<sc-if value="{{{{ going }}}}" hint-placeholder-val="{{{{ true }}}}"><main style="position:absolute;left:24px;right:24px;top:350px;bottom:34px;display:flex;flex-direction:column">
<p style="margin:0 0 4px;font-size:16px;line-height:22px;color:var(--soft)">{{{{ idea }}}}</p><h1 style="{H}font-size:26px;line-height:32px">{{{{ q }}}}</h1>
<sc-if value="{{{{ shown }}}}" hint-placeholder-val="{{{{ {"true" if shown else "false"} }}}}"><p style="margin:16px 0 0;font-size:20px;line-height:29px;text-wrap:pretty">{{{{ a }}}}<a href="Sources{sfx}.dc.html" style="margin-left:8px;font-size:16px;font-weight:600;text-decoration:none;white-space:nowrap" data-small="1">Source</a></p>
<div style="flex:1"></div><p style="margin:0 0 6px;font-size:16px;line-height:22px;color:var(--soft)">How well did you know it? It comes back in</p><div role="group" aria-label="How well did you know it?" style="display:flex">{rates}</div></sc-if>
<sc-if value="{{{{ hidden }}}}" hint-placeholder-val="{{{{ {"false" if shown else "true"} }}}}"><p style="margin:14px 0 0;color:var(--soft)">Say it in your own words first.</p><div style="flex:1"></div>{btn('Show the answer',on='show',extra='width:100%;')}</sc-if>
</main></sc-if>
<sc-if value="{{{{ over }}}}" hint-placeholder-val="{{{{ false }}}}"><main style="position:absolute;left:24px;right:24px;top:350px;bottom:34px;display:flex;flex-direction:column"><h1 style="{H}font-size:28px;line-height:34px">Three suns are back up</h1><ul style="margin:14px 0 0;padding:0;list-style:none">{fin}</ul><p style="margin:12px 0 0;font-size:16px;line-height:23px;color:var(--soft)">The next ones come down tomorrow, two ideas and three cards.</p><div style="flex:1"></div>{btn('Back to today','Main'+sfx+'.dc.html',extra='width:100%;')}</main></sc-if>
</div>'''
    methods='componentWillUnmount() { clearTimeout(this.t); }'
    logic='''const s = this.state, put = (p) => this.setState(p), ck = 'c' + s.i, c = CARDS[Math.min(s.i, 4)], over = s.i > 4, tops = [256, 206, 158, 112];
const rate = (n) => () => { if (s.r !== null) return; this.setState({ r: n }); this.t = setTimeout(() => this.setState({ i: s.i + 1, r: null, shown: false }), 900); };
'''+SV.logic('ck')+'''
const top = over ? 100 : s.r === null ? 214 : tops[s.r];
return { q: c[0], a: c[1], idea: c[2], sv, count: over ? '' : 'Card ' + (s.i + 1) + ' of 5', going: !over, over, shown: s.shown, hidden: !s.shown, show: () => this.setState({ shown: true }),
  sunTop: top, cut: Math.max(0, 273 - top), hollow: top > 152 ? 1 : 0, r0: rate(0), r1: rate(1), r2: rate(2), r3: rate(3) };'''
    return page('Review card',body,logic,state=f"{{ i: 1, r: null, shown: {'true' if shown else 'false'}, {SV.STATE} }}",pre=CARDS,t=t,methods=methods)
# ---------------------------------------------------------------- sources
SOURCES=[('Erwin Schrödinger','Die gegenwärtige Situation in der Quantenmechanik','Die Naturwissenschaften, 1935','Not open, so we only cite it','The story of the cat, and why he told it.','Section 5, page 812','https://doi.org/10.1007/BF01491891'),
 ('John Watrous','Understanding Quantum Information and Computation','IBM Quantum, 2025','CC BY-SA 4.0, open','What a superposition is, how an amplitude becomes a chance, and the test with H.','Lesson 1, Single systems','https://arxiv.org/abs/2507.11536'),
 ('Saul Beceiro-Novo and OpenStaxCollege','Introductory Physics for the Health and Life Sciences II','Michigan State University Libraries, 2023','CC BY 4.0, open','A nucleus does not grow old. After each half-life, half of what was left remains.','Half-life and activity','https://openbooks.lib.msu.edu/collegephysics2/'),
 ('Maximilian Schlosshauer','Quantum decoherence','Physics Reports, 2019','Not open, so we only cite it','Air and light carry away traces. The times for a grain of dust.','Section 2 and table 1','https://doi.org/10.1016/j.physrep.2019.10.001'),
 ('Jonte R. Hance and Sabine Hossenfelder','What does it take to solve the measurement problem?','Journal of Physics Communications, 2022','CC BY 4.0, open','The measurement problem is real and still needs a solution.','Abstract and section 3','https://doi.org/10.1088/2399-6528/ac96cf'),
 ('Sebastian Pedalino and five colleagues','Probing quantum mechanics with nanoparticle matter-wave interferometry','Nature, 2026','CC BY 4.0, open','Quantum theory has passed every test so far, now with particles of more than 7,000 atoms.','Abstract and conclusion','https://doi.org/10.1038/s41586-025-09917-9')]
def sources(t=L,sfx=''):
    li=''
    for i,(who,title,where,lic,say,place,link) in enumerate(SOURCES):
        li+=f'''<li style="border-top:1.5px solid var(--line)"><button type="button" onClick="{{{{ t{i} }}}}" aria-expanded="{{{{ o{i} }}}}" style="display:flex;gap:14px;width:100%;min-height:64px;padding:13px 0;border:0;background:none;color:var(--ink);text-align:left;cursor:pointer"><span style="flex:none;width:16px;font-size:17px;line-height:23px;font-weight:700;color:var(--action)">{i+1}</span><span style="flex:1"><span style="display:block;font-size:17px;line-height:23px;font-weight:600;text-wrap:pretty">{title}</span><span style="display:block;font-size:15px;line-height:21px;color:var(--soft)">{who}. {where}.</span></span></button>
<sc-if value="{{{{ o{i} }}}}" hint-placeholder-val="{{{{ {"true" if i==0 else "false"} }}}}"><div style="padding:0 0 16px 30px"><p style="margin:0;font-size:17px;line-height:25px;text-wrap:pretty">{say}</p><dl style="margin:10px 0 0;display:grid;grid-template-columns:auto 1fr;gap:3px 14px;font-size:15px;line-height:21px"><dt style="color:var(--soft)">Where</dt><dd style="margin:0">{place}</dd><dt style="color:var(--soft)">Licence</dt><dd style="margin:0">{lic}</dd></dl><div style="display:flex;align-items:center;gap:22px;margin-bottom:-12px"><a href="{link}" target="_blank" rel="noopener" style="display:flex;align-items:center;gap:7px;min-height:48px;font-size:16px;font-weight:600;text-decoration:none">Open the original {ic('out',19)}</a><button type="button" onClick="{{{{ k{i} }}}}" aria-pressed="{{{{ on{i} }}}}" style="display:flex;align-items:center;gap:5px;min-height:48px;margin:0;padding:0;border:0;background:none;color:var(--action);font-size:16px;font-weight:600;cursor:pointer">{cond(f"on{i}",ic("save",20,2.4,"fill:currentColor")+"Saved","false")}{cond(f"off{i}",ic("save",20)+"Save","true")}</button></div></div></sc-if></li>'''
    body=f'''<div style="{PHONE}background:var(--ground)"><div style="position:absolute;inset:0;{SCROLL}">
<header style="background:var(--sky);padding:52px 24px 64px 24px"><a href="Lesson{sfx}.dc.html" aria-label="Back to the lesson" style="width:48px;height:48px;margin-left:-12px;display:flex;align-items:center;justify-content:center;color:var(--ink)">{ic('back')}</a><h1 style="{H}font-size:30px;line-height:35px;margin-top:2px">What this lesson stands on</h1><p style="margin:8px 0 0;font-size:16px;line-height:23px;color:var(--soft)">The cat in the box. Every fact in it comes from one of these six works, checked on 22 December 2026.</p></header>
<main style="position:relative;margin-top:-34px;padding:26px 24px 48px;background:var(--ground);border-radius:50% 50% 0 0 / 30px 30px 0 0">
<ol style="margin:0;padding:0;list-style:none;border-bottom:1.5px solid var(--line)">{li}</ol>
<h2 style="margin:28px 0 6px;font-size:20px;line-height:26px;font-weight:650">What we changed</h2><p style="margin:0;font-size:17px;line-height:25px;text-wrap:pretty">We rewrote the course by John Watrous in everyday words, with a cat and a coin in place of qubits and vectors. The numbers and the exercises are new.</p>
<h2 style="margin:26px 0 6px;font-size:20px;line-height:26px;font-weight:650">Who made it</h2><p style="margin:0;font-size:17px;line-height:25px;text-wrap:pretty">Drafted by AI. No expert has checked it yet. You may copy, change and share it, with credit, under CC BY-SA 4.0.</p>
<div style="margin-top:18px">{btn('Report a mistake',on='report',kind='quiet',extra='width:100%;')}</div><p role="status" style="margin:12px 0 0;min-height:24px;font-size:16px;color:var(--soft)">{{{{ thanks }}}}</p>
</main></div></div>'''
    logic='const s = this.state, t = (i) => () => this.setState({ open: s.open === i ? -1 : i });\nreturn { '+', '.join(f"o{i}: s.open === {i}, t{i}: t({i}), on{i}: !!s.kept[{i}], off{i}: !s.kept[{i}], k{i}: () => this.setState({{ kept: {{ ...s.kept, [{i}]: !s.kept[{i}] }} }})" for i in range(6))+", report: () => this.setState({ thanks: 'This would open a short form for the step you came from.' }), thanks: s.thanks };"
    return page('Sources of a lesson',body,logic,state="{ open: 0, thanks: '', kept: {} }",t=t)
# ---------------------------------------------------------------- collection
WAIT=[('physics','The frog that floats','Magnets and matter'),('cell-biology','The salamander','How a cell divides'),('genetics','The fruit fly','Genes on a chromosome'),('astrophysics','Two pigeons','The oldest light'),('botany','The hawk moth','How flowers find a partner'),('chemistry','The snake in a ring','Rings of carbon')]
def collection(t=L,sfx=''):
    wait=''.join(f'<li style="display:flex;align-items:center;gap:14px;min-height:62px"><span style="flex:none;width:44px;display:flex;justify-content:center">{sign(k,38,False)}</span><span><span style="display:block;font-size:17px;line-height:22px;font-weight:600">{a}</span><span style="display:block;font-size:15px;line-height:20px;color:var(--soft)">{SG.NAMES[k]}, “{u}”</span></span></li>' for k,a,u in WAIT)
    cap=lambda x,w,a,b:f'<span style="position:absolute;left:{x}px;width:{w}px;top:0;text-align:center"><span style="display:block;font-size:17px;line-height:22px;font-weight:650">{a}</span><span style="display:block;font-size:15px;line-height:20px;color:var(--soft)">{b}</span></span>'
    body=f'''<div style="{PHONE}background:var(--ground)"><div style="position:absolute;inset:0;{SCROLL}">
<div style="position:relative;height:536px;background:var(--sky);overflow:hidden">
<header style="padding:52px 24px 0"><a href="Profile{sfx}.dc.html" aria-label="Back to your profile" style="width:48px;height:48px;margin-left:-12px;display:flex;align-items:center;justify-content:center;color:var(--ink)">{ic('back')}</a><h1 style="{H}font-size:30px;line-height:35px;margin-top:-2px">Your animals</h1><p style="margin:6px 0 0;font-size:16px;line-height:23px;color:var(--soft);text-wrap:pretty">Every chapter has one, of raw stone. Each idea you learn polishes a part. With the last one, it wakes up.</p></header>
{horizon(424,h=300,curve=44)}
<a href="Figure{sfx}.dc.html" aria-label="Schrödinger’s cat, awake. See it from all sides." style="position:absolute;left:0;top:206px;width:226px;height:330px;color:var(--ink);text-decoration:none"><img src="{asset('cat-live.webp')}" alt="" style="position:absolute;left:-6px;top:0;width:226px"><span style="position:absolute;left:0;top:272px;width:226px">{cap(0,226,'Schrödinger’s cat','Awake since 14 January')}</span></a>
<a href="Map{sfx}.dc.html" aria-label="Fibonacci’s rabbit, half polished. Go to its chapter." style="position:absolute;left:226px;top:246px;width:156px;height:290px;color:var(--ink);text-decoration:none"><img src="{asset('stone-rabbit-half.webp')}" alt="" style="position:absolute;left:16px;top:0;width:124px"><span style="position:absolute;left:0;top:232px;width:156px">{cap(0,156,'Fibonacci’s rabbit','5 of 10 ideas')}</span></a>
</div>
<main style="padding:10px 24px 120px"><h2 style="margin:0 0 6px;font-size:20px;line-height:26px;font-weight:650">Still raw stone</h2>
<ul style="margin:0;padding:0;list-style:none">{wait}</ul><p style="margin:10px 0 0;font-size:15px;line-height:21px;color:var(--soft);text-wrap:pretty">Each one has a true story in the history of its subject.</p></main></div>
{tabbar('profile',sfx)}</div>'''
    return page('Your animals',body,t=t)
# ---------------------------------------------------------------- one animal, turn it round
def figure(t=L,sfx=''):
    body=f'''<div style="{PHONE}background:var(--sky)">
{horizon(392,h=560)}
<header style="position:absolute;z-index:1;left:12px;top:50px"><a href="Collection{sfx}.dc.html" aria-label="Back to your animals" style="width:48px;height:48px;display:flex;align-items:center;justify-content:center;color:var(--ink)">{ic('back')}</a></header>
<div onPointerDown="{{{{ down }}}}" onPointerMove="{{{{ move }}}}" onPointerUp="{{{{ up }}}}" onPointerCancel="{{{{ up }}}}" role="img" aria-label="A blue cat with golden eyes and a gold collar, seen from {{{{ side }}}}" style="position:absolute;left:15px;top:44px;width:360px;height:446px;overflow:hidden;cursor:grab;touch-action:pan-y"><img src="{asset('cat-turn.webp')}" alt="" draggable="false" style="position:absolute;width:2160px;height:1784px;max-width:none;left:{{{{ x }}}}px;top:{{{{ y }}}}px;user-select:none;pointer-events:none"></div>
<main style="position:absolute;left:24px;right:24px;top:482px">
<label style="display:flex;align-items:center;gap:12px;font-size:15px;color:var(--soft)"><span>Turn</span><input type="range" min="0" max="23" step="1" value="{{{{ f }}}}" onInput="{{{{ turn }}}}" style="flex:1;height:48px;margin:0;accent-color:var(--action)"></label>
<h1 style="{H}font-size:30px;line-height:35px;margin-top:0">Schrödinger’s cat</h1>
<p style="margin:8px 0 0;font-size:17px;line-height:25px;text-wrap:pretty">Erwin Schrödinger made this cat up in 1935, to show how absurd quantum theory sounds when it decides over an everyday animal. No real cat was ever put in the box.</p>
<p style="margin:10px 0 16px;font-size:15px;line-height:21px;color:var(--soft)">Awake since 14 January, 8 of 8 ideas</p>
{btn('Open the box again','Lesson'+sfx+'.dc.html',kind='quiet',extra='width:100%;')}
</main></div>'''
    logic='''const f = this.state.f, set = (n) => this.setState({ f: ((n % 24) + 24) % 24 });
return { f, x: -(f % 6) * 360, y: -Math.floor(f / 6) * 446, side: ['the front', 'the right', 'behind', 'the left'][Math.floor(((f + 3) % 24) / 6)],
  turn: (e) => set(+e.target.value), down: (e) => { this.d = { x: e.clientX, f }; e.currentTarget.setPointerCapture && e.currentTarget.setPointerCapture(e.pointerId); }, move: (e) => { if (this.d) set(this.d.f + Math.round((e.clientX - this.d.x) / 11)); }, up: () => { this.d = null; } };'''
    return page('An animal and its story',body,logic,state='{ f: 0 }',t=t)
if __name__=='__main__':
    for t,x in LOOKS: add('Review'+x,review(t,x)); add('ReviewCard'+x,card(False,t,x)); add('ReviewAnswer'+x,card(True,t,x)); add('Sources'+x,sources(t,x)); add('Collection'+x,collection(t,x)); add('Figure'+x,figure(t,x))
