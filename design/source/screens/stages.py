"""The chapter's animal from raw stone to life: nine pictures of the stone cat in one frame and the living cat on top. State: { n, up }."""
from kit import *
STONES=['cat-stone-0','cat-stone-125','cat-stone-250','cat-stone-375','cat-stone-500','cat-stone-625','cat-stone-750','cat-stone-875','cat-stone']
def cat(css='',label='{{ g.pic }}'):
    st=''.join(f'<img src="{asset(n+".webp")}" alt="" style="position:absolute;left:11.1%;top:-3.5%;width:79.6%;opacity:{{{{ g.o{i} }}}};transition:opacity {{{{ g.t{i} }}}}">' for i,n in enumerate(STONES))
    return f'<div role="img" aria-label="{label}" style="position:relative;aspect-ratio:800/940;{css}">{st}<img src="{asset("cat-live.webp")}" alt="" style="position:absolute;inset:0;width:100%;opacity:{{{{ g.live }}}};transition:opacity .8s"></div>'
def suns(size=34): return '<div aria-hidden="true" style="display:flex;justify-content:space-between">'+''.join(f'<svg width="{size}" height="{size}" viewBox="0 0 32 32" style="display:block"><circle cx="16" cy="16" r="9" fill="none" stroke="var(--edge)" stroke-width="2.6"/><circle cx="16" cy="16" r="10.3" fill="var(--gold)" style="opacity:{{{{ g.s{i} }}}};transition:opacity .3s"/></svg>' for i in range(1,9))+'</div>'
def slider(label='Ideas learned'): return f'<input type="range" min="0" max="8" step="1" value="{{{{ g.n }}}}" onInput="{{{{ g.set }}}}" aria-label="{label}" aria-valuetext="{{{{ g.say }}}}" style="display:block;width:100%;height:48px;margin:0;accent-color:var(--action)">'
STATE='n: 3, up: false'
LOGIC='''const g = { n: s.n, live: s.up ? 1 : 0, say: s.n === 0 ? 'Raw stone' : s.n === 8 ? 'All 8 ideas' : s.n + ' of 8 ideas', more: ['Learn the first idea and the paws begin to shine.', 'One part is polished. Seven to go.', 'Two parts are polished.', 'Three parts are polished.', 'Half of the cat is polished.', 'Five parts are polished.', 'Six parts are polished.', 'Only the ears and the eyes are left.', 'The eyes open, and it wakes up.'][s.n], pic: s.n === 8 ? 'A living blue cat with golden eyes and a gold collar' : 'A cat of dark raw stone, ' + s.n + ' of 8 parts polished to blue facets with gold lines',
  set: (e) => { const n = +e.target.value; clearTimeout(this.wake); this.setState({ n, up: false }); if (n === 8) this.wake = setTimeout(() => this.setState({ up: true }), 900); } };
for (let i = 0; i < 9; i++) { g['o' + i] = s.up ? 0 : i <= s.n ? 1 : 0; g['t' + i] = s.up ? '.4s .5s' : '.35s'; g['s' + i] = i <= s.n ? 1 : 0; }
'''
