"""The save button of a lesson step, an exercise or a card, and the strip that answers it."""
from kit import *
from exkit import cond
FILLED=ic('save',24,2.2,'fill:currentColor')
def savebtn(k='sv',label='Save this step',css=''): return f'<button type="button" onClick="{{{{ {k}.tap }}}}" aria-pressed="{{{{ {k}.on }}}}" aria-label="{label}" style="flex:none;width:48px;height:48px;padding:0;border:0;background:none;color:var(--action);cursor:pointer;display:flex;align-items:center;justify-content:center;{css}">'+cond(k+'.on',FILLED,'false')+cond(k+'.off',ic('save'),'true')+'</button>'
_t='flex:none;min-height:48px;padding:0 14px;border:0;border-radius:24px;background:none;color:var(--action);font-size:16px;line-height:20px;font-weight:650;cursor:pointer;'
def strip(profile='Saved.dc.html',css='margin:0 12px 6px;'):
    return cond('sv.strip',f'<div role="status" style="flex:none;box-sizing:border-box;display:flex;align-items:center;gap:8px;min-height:56px;padding:4px 6px 4px 18px;border-radius:28px;background:var(--sky2);color:var(--ink);font-size:16px;line-height:21px;{css}">'
      +cond('sv.once',f'<span style="flex:1">Saved in <a href="{profile}" data-small="1" style="font-weight:650;text-decoration:none">your profile</a></span><button type="button" onClick="{{{{ sv.more }}}}" style="{_t}">Remember it too</button>','true')
      +cond('sv.twice',f'<span style="display:flex;flex:1;align-items:center;gap:10px">{sun("learned",24)}It comes back in 2 days</span><button type="button" onClick="{{{{ sv.less }}}}" style="{_t}">Undo</button>','false')+'</div>','false')
STATE='kept: {}, strip: null'
def logic(key='k'): return f"const kp = s.kept[{key}] || 0, keep = (n) => put({{ kept: {{ ...s.kept, [{key}]: n }}, strip: n ? {key} : null }}), sv = {{ on: kp > 0, off: !kp, strip: s.strip === {key} && kp > 0, once: kp === 1, twice: kp === 2, tap: () => keep(kp ? 0 : 1), more: () => keep(2), less: () => keep(1) }};"
