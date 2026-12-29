"""Shared pieces of the Nemwer screens. var(--name) becomes a plain colour when a screen is written, so every screen stays editable by hand."""
import re, json, os, html, signs as SG
from signs import T
L=dict(sky='#E3EEFA',sky2='#D3E3F5',ground='#FFFFFF',ink='#0B1730',soft='#4A5872',line='#C3D0E0',edge='#6B7F9C',action='#1D5FB0',onaction='#FFFFFF',blue='#2F7FD6',gold='#E0A02C',sun='#E9B44C',onsun='#0B1730',ember='#B5402A',emberf='#C2452D',leaf='#0F8A73',violet='#7656C9',white='#FFFFFF',panel='#FFFFFF',emberwash='#F9E4DF',goldwash='#FBEFD6',scrim='rgba(11,23,48,.35)')
D=dict(sky='#14264A',sky2='#1C3260',ground='#0B1730',ink='#F3EBDD',soft='#A9B6CC',line='#2F4470',edge='#7F93B5',action='#7DB4F0',onaction='#0B1730',blue='#4F9AE8',gold='#E9B44C',sun='#E9B44C',onsun='#0B1730',ember='#F08A6C',emberf='#E0664C',leaf='#2BA58C',violet='#9C80E6',white='#F7F3EA',panel='#14264A',emberwash='#3A2230',goldwash='#3A3320',scrim='rgba(4,9,20,.6)')
LOOKS=((D,''),(L,'Day'))   # Nemwer opens dark; the same page by day ends in Day
FONT="https://fonts.googleapis.com/css2?family=Commissioner:FLAR,wght@0..100,100..900&amp;family=STIX+Two+Text:ital,wght@0,400..700;1,400..700&amp;display=swap"
L['goldline']='#A8741A'; D['goldline']=D['gold']   # on white and on light sky, gold alone is too pale to see for everyone
def theme(s,t):
    if t is L:   # so by day every sun gets a thin darker edge (3 to 1 or more); the logo has its own fixed colours and stays as it is
        edge=' stroke="var(--goldline)" stroke-width="1.5" vector-effect="non-scaling-stroke"'
        s=re.sub(r'<(circle|path)( [^<>]*?)fill="var\(--(?:gold|sun)\)"([^<>]*?)/>',lambda m:m[0] if 'stroke=' in m[0] or (m[1]=='path' and 'A' not in re.search(r' d="([^"]*)"',m[0])[1]) or 'opacity="' in m[0] else f'<{m[1]}{m[2]}fill="var(--gold)"{edge}{m[3]}/>',s)
        s=s.replace('<g fill="var(--gold)">',f'<g fill="var(--gold)"{edge}>')
        s=s.replace('border-radius:50%;background:var(--gold);box-shadow:','border-radius:50%;background:var(--gold);box-shadow:inset 0 0 0 1.5px var(--goldline),')
        s=re.sub(r'border-radius:50%;background:var\(--gold\)(?!;box-shadow)','border-radius:50%;background:var(--gold);box-shadow:inset 0 0 0 1.5px var(--goldline)',s)
    return re.sub(r'var\(--(\w+)\)',lambda m:t[m[1]],s)
def asset(n): return 'img/'+n   # the pictures lie next to the pages, in design/screens/pages/img
def sun(state,size=24,g='var(--gold)',e='var(--edge)',ink='var(--ink)'):
    rays=''.join(f'<path d="{r}"/>' for r in RAYS)
    b={'new':f'<circle cx="16" cy="16" r="8.6" fill="none" stroke="{e}" stroke-width="2.6"/>',
     'ready':f'<circle cx="16" cy="13.6" r="8.4" fill="none" stroke="var(--action)" stroke-width="2.8"/><path d="M2 25.4H30" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>',
     'part':f'<path d="M6 21A10 10 0 0 1 26 21Z" fill="{g}"/><path d="M2 22.4H30" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>',
     'learned':f'<circle cx="16" cy="16" r="10" fill="{g}"/>',
     'fading':f'<path d="M6.4 14.6A9.6 9.6 0 0 1 25.6 14.6Z" fill="{g}"/><path d="M6.6 18.8A9.6 9.6 0 0 0 25.4 18.8" fill="none" stroke="{e}" stroke-width="2.4" stroke-linecap="round"/><path d="M2 16.7H30" stroke="{ink}" stroke-width="2.6" stroke-linecap="round"/>',
     'mastered':f'<g fill="{g}"><circle cx="16" cy="16" r="7.4"/>{rays}</g>'}[state]
    return f'<svg width="{size}" height="{size}" viewBox="0 0 32 32" aria-hidden="true" style="display:block;flex:none">{b}</svg>'
import math
RAYS=[]
for k in range(8):
    a=math.radians(45*k); u=(math.sin(a),-math.cos(a)); RAYS.append(T([(16+u[0]*9.8,16+u[1]*9.8),(16+u[0]*15.4,16+u[1]*15.4)],3.2,.9))
_i=lambda parts,disc,fill:f'<svg width="28" height="28" viewBox="0 0 64 64" fill="currentColor" aria-hidden="true" style="display:block">{"".join(f"<path d={chr(34)}{p}{chr(34)}/>" for p in parts)}{disc(fill)}</svg>'
def _disc(cx,cy,r): return lambda f: f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="var(--gold)"/>' if f else f'<circle cx="{cx}" cy="{cy}" r="{r-2}" fill="none" stroke="currentColor" stroke-width="4.4"/>'
TABS={'today':([T([(3,47),(18,44.4),(32,43.6),(46,44.4),(61,47)],1.4,5,5.4,5,1.4),T([(20,56),(32,55.4),(44,56)],1.2,4.4,1.2)],lambda f:f'<path d="M17 38A15 15 0 0 1 47 38Z" fill="{"var(--gold)" if f else "none"}" {"" if f else "stroke=%scurrentColor%s stroke-width=%s4.4%s stroke-linejoin=%sround%s"%((chr(34),)*6)}/>'),
 'subjects':([SG.leaf((6,28),(28,6),15),SG.leaf((36,6),(58,28),15),SG.leaf((6,36),(28,58),15)],_disc(47,47,11)),
 'review':([SG.arc(32,33,23.5,23.5,-28,250,5,5,5,1.2),'M45.2 26.6L63.4 27.4L55.6 11.2Z'],_disc(32,33,10.4)),
 'profile':([T([(7,58),(14,47.5),(32,40.5),(50,47.5),(57,58)],1.4,5.6,8.6,5.6,1.4)],_disc(32,20,12)),
 'collection':([T([(9,12),(8.4,27),(17,40),(32,45.4),(47,40),(55.6,27),(55,12)],1.2,5.4,8,10.4,8,5.4,1.2),T([(22,58),(32,57),(42,58)],1.4,5,1.4)],_disc(32,21,10.5))}
LABEL=dict(today='Today',subjects='Subjects',review='Review',profile='Profile'); HREF=dict(today='Main',subjects='Subjects',review='Review',profile='Profile')
def icon(n,on=False): return _i(*TABS[n],on)
def tabbar(active,sfx=''):
    "the menu of the app: it fills the lower edge, with a pill behind the sign of the open page; the last 20 px belong to the back gesture"
    o=''
    for n in LABEL:
        on=n==active; cur=' aria-current="page"' if on else ''; col='var(--ink)' if on else 'var(--soft)'
        o+=f'<a href="{HREF[n]}{sfx}.dc.html"{cur} style="flex:1;height:64px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;text-decoration:none;color:{col};font-size:12px;line-height:16px;font-weight:{650 if on else 500}"><span style="width:60px;height:32px;border-radius:16px;display:flex;align-items:center;justify-content:center;background:{"var(--sky2)" if on else "transparent"}">{icon(n,on)}</span>{LABEL[n]}</a>'
    return f'<nav aria-label="Main" style="position:absolute;left:0;right:0;bottom:0;height:88px;padding:4px 4px 20px;box-sizing:border-box;display:flex;background:var(--sky)">{o}</nav>'
IC={'look':'<circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 1 0 16z" fill="currentColor"/>','back':'<path d="M15 5l-7 7 7 7"/>','close':'<path d="M6 6l12 12M18 6L6 18"/>','search':'<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>','check':'<path d="M5 12.5l4.5 4.5L19 7"/>','up':'<path d="M12 19V5M6 11l6-6 6 6"/>','down':'<path d="M12 5v14M6 13l6 6 6-6"/>','same':'<path d="M5 9h14M5 15h14"/>','more':'<path d="M9 5l7 7-7 7"/>','undo':'<path d="M9 14L4 9l5-5M4 9h10a6 6 0 0 1 0 12h-3"/>','flag':'<path d="M6 21V4h11l-2 4 2 4H6"/>','out':'<path d="M14 4h6v6M20 4l-9 9M18 14v5H5V6h5"/>','turn':'<path d="M4 12a8 8 0 1 0 2.5-5.8M4 4v4.5h4.5"/>','del':'<path d="M9 6h11v12H9l-6-6zM12.5 9.5l5 5M17.5 9.5l-5 5"/>','play':'<path d="M8 5l11 7-11 7z"/>','book':'<path d="M4 19h16M6 15h12M8 11h8M10 7h4"/>','save':'<path d="M7 4h10v16l-5-4.4L7 20z"/>','set':'<path d="M4 7.5h7M17.5 7.5H20M4 16.5h2.5M13 16.5h7"/><circle cx="14.2" cy="7.5" r="2.7"/><circle cx="9.8" cy="16.5" r="2.7"/>','lamp':'<path d="M9.4 17.5h5.2M10.4 21h3.2M12 3.2a6.2 6.2 0 0 0-3.7 11.2c.8.6 1.1 1.4 1.1 3.1h5.2c0-1.7.3-2.5 1.1-3.1A6.2 6.2 0 0 0 12 3.2z"/>','pen':'<path d="M4.5 19.5l1-4.2L15.8 5l3.2 3.2L8.7 18.5z"/>','rise':'<path d="M3 18.5h18M6.5 18.5a5.5 5.5 0 0 1 11 0M12 5v4M5.2 8.4l2.4 2.4M18.8 8.4l-2.4 2.4"/>','bin':'<path d="M5 7h14M10 7V4.2h4V7M7 7l.9 13h8.2L17 7"/>','bell':'<path d="M5.5 17h13c-1.4-1.6-1.6-3-1.6-6a4.9 4.9 0 0 0-9.8 0c0 3-.2 4.4-1.6 6zM10.4 20.4h3.2"/>'}
def ic(n,size=24,w=2.2,style=''): return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="display:block;flex:none;{style}">{IC[n]}</svg>'
BTN='display:flex;align-items:center;justify-content:center;gap:8px;min-height:54px;padding:0 24px;box-sizing:border-box;border:0;border-radius:27px;font-weight:650;font-size:17px;line-height:22px;text-decoration:none;cursor:pointer;'
def btn(label,href=None,on=None,kind='main',extra=''):
    c={'main':'background:var(--action);color:var(--onaction);','quiet':'background:var(--sky);color:var(--action);','dark':'background:#0B1730;color:#FFFFFF;','plain':'background:transparent;color:var(--action);','sky':'background:var(--ground);color:var(--action);'}[kind]
    return f'<a href="{href}" style="{BTN}{c}{extra}">{label}</a>' if href else f'<button type="button" onClick="{{{{ {on} }}}}" style="{BTN}{c}{extra}">{label}</button>'
H="font-variation-settings:'FLAR' 100;font-weight:680;letter-spacing:-.01em;margin:0;text-wrap:balance;"
def sign(n,size=48,started=True,ink='var(--blue)',label=False):
    return SG.svg(n,size,ink,'var(--gold)',started)
def page(title,body,logic='return {};',state='',pre='',props=None,w=390,h=844,t=L,css='',dark=False,web=False,methods=''):
    pv=dict(props or {}); pv['$preview']={'width':w,'height':h}
    root=body
    s=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="{FONT}">
<style>
body{{margin:0;background:var(--ground)}}
a{{color:var(--action)}}a:hover{{color:var(--ink)}}
button,input,a{{font-family:inherit}}
button:disabled{{cursor:default}}
[data-check]:disabled{{background:var(--sky)!important;color:var(--soft)!important;opacity:1!important}}
::placeholder{{color:var(--soft);opacity:1}}
:focus-visible{{outline:3px solid var(--action);outline-offset:2px}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}}}
</style>
</helmet>
{root}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{json.dumps(pv,ensure_ascii=False).replace("&","&amp;").replace("'","&#39;")}'>
{pre}
class Component extends DCLogic {{
{('state = '+state+';') if state else ''}
{methods}
renderVals() {{
{logic}
}}
}}
</script>
</body>
</html>
'''
    return theme(s,t)
PHONE="position:relative;width:390px;height:844px;overflow:hidden;box-sizing:border-box;color:var(--ink);font-family:Commissioner,'Segoe UI',system-ui,sans-serif;font-size:17px;line-height:1.5;"
def horizon(top,h=900,c='var(--ground)',curve=56,over=70): return f'<div aria-hidden="true" style="position:absolute;left:-{over}px;right:-{over}px;top:{top}px;height:{h}px;background:{c};border-radius:50% 50% 0 0 / {curve}px {curve}px 0 0"></div>'
