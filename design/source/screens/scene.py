"""The box of the example lesson. A finger turns it, and its lid shuts and opens like a small film.
The pictures come from design/3d (figure cat_in_box). In the app the 3D file itself does all of this."""
from kit import *
from exkit import cond
FRONT=6; VIEWS=13                      # box-turn.webp: 13 views, 6 degrees apart, five in a row
def _at(i): return f'{-12.5*(i%8):g}%,{-25*(i//8)}%'   # box-film.webp: 32 pictures, eight in a row; 0 to 15 the lid comes down over the cat awake, 16 to 31 it rises over the cat asleep
def _film(name,parts):
    "parts: (first, last, seconds) or (picture, None, seconds) for a rest"
    total=sum(p[2] for p in parts); t=0; k=[]
    for a,z,s in parts:
        seq=[a] if z is None else list(range(a,z+(1 if z>a else -1),1 if z>a else -1))
        for n,i in enumerate(seq): k.append((100*(t+s*n/len(seq))/total,i))
        t+=s
    return f'@keyframes {name}{{'+''.join(f'{p:.1f}%{{visibility:visible;transform:translate({_at(i)})}}' for p,i in k)+f'to{{visibility:visible;transform:translate({_at(k[-1][1])})}}}}',total
STORY=[(0,None,.8),(0,15,1.05),(15,None,.95),(16,31,1.05)]      # the whole hour of the lesson: a look, shut, wait, open
FILMS={'down':[(0,15,1.05)],'up':[(15,0,1.05)],'open':[(16,31,1.05)],'shut':[(31,16,1.05)]}   # for the box to play with: over the cat awake, and over the cat asleep
STORYCSS=''.join(_film(n,STORY)[0] for n in('storyA','storyB'))+'@keyframes lateA{0%,100%{visibility:hidden}}@keyframes lateB{0%,100%{visibility:hidden}}@keyframes firstA{0%,100%{visibility:visible}}@keyframes firstB{0%,100%{visibility:visible}}'
FILMCSS=''.join(_film(n,p)[0] for n,p in FILMS.items())+'@keyframes late{0%,100%{visibility:hidden}}@keyframes first{0%,100%{visibility:visible}}'
LONG=_film('x',STORY)[1]
FADE='-webkit-mask-image:linear-gradient(transparent,#000 12%);mask-image:linear-gradient(transparent,#000 12%);'   # the lid comes out of the sky, not out of an edge
_i='position:absolute;inset:0;width:100%;height:100%;pointer-events:none;user-select:none;'
CUT='clip-path:inset(16.8% 0 0 0);'    # the waiting lid of an open box stays out of the picture
def _still(n,style): return f'<img src="{asset(n)}" alt="" draggable="false" style="{_i}{style}">'
def _strip(style): return f'<img src="{asset("box-film.webp")}" alt="" draggable="false" style="position:absolute;left:0;top:0;width:800%;height:400%;max-width:none;visibility:hidden;pointer-events:none;{style}">'
def turning(css,alt):
    "the open box: drag it, or let the button lead you round"
    return f'''<div role="img" aria-label="{alt}" onPointerDown="{{{{ box.down }}}}" onPointerMove="{{{{ box.move }}}}" onPointerUp="{{{{ box.up }}}}" onPointerCancel="{{{{ box.up }}}}" style="position:relative;aspect-ratio:5/4;overflow:hidden;cursor:grab;touch-action:pan-y;{css}"><img src="{asset('box-turn.webp')}" alt="" draggable="false" style="position:absolute;left:{{{{ box.x }}}}%;top:{{{{ box.y }}}}%;width:500%;height:300%;max-width:none;pointer-events:none;user-select:none">{_still('box-awake.webp',CUT+'visibility:{{ box.front }};')}</div>'''
def story(css,alt):
    "one hour of the lesson as a film: it plays when the step opens; with less motion only its last picture shows"
    return f'''<div role="img" aria-label="{alt}" style="position:relative;aspect-ratio:5/4;overflow:hidden;{FADE}{css}">{_still('box-awake.webp',CUT+f'visibility:hidden;animation:first{{{{ box.ab }}}} 1s;')}{_still('box-asleep.webp',CUT+f'animation:late{{{{ box.ab }}}} {LONG:.2f}s;')}{_strip(f'animation:story{{{{ box.ab }}}} {LONG:.2f}s step-end;')}</div>'''
def play(css):
    "the box of the home page: shut it for an hour, open it, and nobody can say what you will find"
    s=''.join(_still(f'box-{n}.webp',('' if n=='closed' else CUT)+f'visibility:{{{{ box.{v} }}}};animation:{{{{ box.{v}a }}}};') for n,v in(('awake','aw'),('closed','cl'),('asleep','as')))
    return f'<div role="img" aria-label="{{{{ box.alt }}}}" style="position:relative;aspect-ratio:5/4;overflow:hidden;{FADE}{css}">{s}{_strip("animation:{{ box.film }};")}</div>'
ROUND='width:48px;height:48px;padding:0;border:0;border-radius:50%;background:var(--ground);color:var(--action);cursor:pointer;display:flex;align-items:center;justify-content:center;'
def turnbtn(css): return f'<button type="button" onClick="{{{{ box.spin }}}}" aria-label="Turn the box" style="{ROUND}{css}">{ic("turn",24)}</button>'
def againbtn(css): return f'<button type="button" onClick="{{{{ box.again }}}}" style="min-height:48px;padding:0 18px 0 14px;border:0;border-radius:24px;background:var(--ground);color:var(--action);font-size:16px;font-weight:650;cursor:pointer;display:flex;align-items:center;gap:8px;{css}">{ic("play",20)}Play again</button>'
# state and script; `put` changes the state
STATE='view: 6, ab: "A"'
METHODS='componentWillUnmount() { clearInterval(this.turning); }\n'
LOGIC='''const calm = () => typeof matchMedia === 'function' && matchMedia('(prefers-reduced-motion: reduce)').matches, still = () => { clearInterval(this.turning); this.turning = null; };
const box = { x: -(s.view % 5) * 100, y: -Math.floor(s.view / 5) * 100, front: s.view === 6 ? 'visible' : 'hidden', ab: s.ab, again: () => put({ ab: s.ab === 'A' ? 'B' : 'A' }),
  down: (e) => { still(); this.drag = { x: e.clientX, view: s.view }; e.currentTarget.setPointerCapture && e.currentTarget.setPointerCapture(e.pointerId); },
  move: (e) => { if (!this.drag) return; const v = Math.max(0, Math.min(12, this.drag.view + Math.round((e.clientX - this.drag.x) / 22))); if (v !== s.view) put({ view: v }); }, up: () => { this.drag = null; },
  spin: () => { still(); if (calm()) return put({ view: s.view < 6 ? 6 : s.view < 12 ? 12 : 0 }); let v = s.view, d = 1; this.turning = setInterval(() => { v += d; if (v >= 12 || v <= 0) d = -d; put({ view: v }); if (v === 6 && d > 0) still(); }, 62); } };
'''
PLAY="""const LID = { shut: ['down', 'shut'], awake: 'up', asleep: 'open' }, film = s.film ? s.film + ' 1.05s step-end' : 'none';
const see = (n) => (s.box === n ? 'visible' : 'hidden'), wait = (n) => (!s.film ? 'none' : s.box === n ? 'late 1.05s' : s.film === 'down' && n === 'awake' || s.film === 'shut' && n === 'asleep' ? 'first .3s' : 'none');
const box = { film, aw: see('awake'), cl: see('shut'), as: see('asleep'), awa: wait('awake'), cla: wait('shut'), asa: wait('asleep'), alt: { awake: 'The open box. The blue cat is wide awake beside the machine.', shut: 'The closed box, dark blue, with a golden sun on the front.', asleep: 'The open box. The flask is broken and the cat is asleep.' }[s.box],
  label: { awake: 'Shut the box for an hour', shut: 'Open the box', asleep: 'Try it again' }[s.box],
  tap: () => { if (s.box !== 'shut') return put({ box: 'shut', film: s.box === 'awake' ? 'down' : 'shut' }); const n = Math.random() < 0.5 ? 'awake' : 'asleep'; put({ box: n, film: LID[n] }); } };
"""
