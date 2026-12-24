"""The example lesson, read from the data that the app gets (`nemwer build`), in the shape that the screens need.
No sentence of the lesson is typed here: when it changes, build the data again and run the screens again."""
import json, re, html
from kit import *
DATA='../../../build/app'   # from the root of the repository: uv run nemwer build --drafts --out build/app
DIR=DATA+'/lessons/quantum-mechanics/'
LESSON=json.load(open(DIR+'the-cat-in-the-box.json'))
INDEX=json.load(open(DATA+'/index.json'))
KEYS={'meet-the-cat':'meet','one-atom':'atom','spinning-coin':'coin','superposition':'word','square-rule':'square','waiting':'wait','halving':'halving','only-hidden':'hidden','blurred-cat':'blurred','still-open':'open','find-the-slip':'slip'}
STEP={KEYS[s['id']]:s for s in LESSON['steps']}; ORDER=list(STEP); assert len(STEP)==len(KEYS)==len(LESSON['steps'])
WORK={s['number']:s for s in LESSON['sources']}
CONCEPT={c.get('id'):c for c in INDEX['concepts']} if isinstance(INDEX['concepts'],list) else INDEX['concepts']
CARD={c['id']:c for c in LESSON['cards']}
PUA=0xE000   # stands in a text for everything that isn't plain text
NUMBER=['no','one','two','three','four','five','six','seven','eight','nine','ten']
def curl(s):
    s=re.sub(r'(^|[\s(\[])"',r'\1“',s).replace('"','”'); return re.sub(r"(^|[\s(\[“])'",r'\1‘',s).replace("'",'’')
SUP=str.maketrans('0123456789-+','⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺')
def tex(s):
    "the few formulas of this lesson in plain characters; e^(−λt) keeps its bracket, the page lifts it"
    s=s.replace(r'\lambda ','λ').replace(r'\lambda','λ'); s=re.sub(r'\\frac\{(\w+)\}\{(\w+)\}',r'\1/\2',s); s=re.sub(r'\\sqrt\{([^{}]+)\}',r'√(\1)',s)
    s=re.sub(r'\^\{([^{}]+)\}',lambda m:m[1].translate(SUP) if re.fullmatch(r'[-+\d]+',m[1]) else '^('+m[1].replace('-','−')+')',s); s=re.sub(r'\^([-\d])',lambda m:m[1].translate(SUP),s)
    assert '\\' not in s and '{' not in s,s; return s
def flat(nodes):
    "one string with a private sign for each number of a source, word with a meaning, formula or gap; neighbouring numbers are one"
    s=''; o=[]; last=None
    for n in nodes:
        t=n['type']
        if t=='text': s+=n['text']; last=None; continue
        if t=='cite':
            if last is None: last=[]; s+=chr(PUA+len(o)); o.append(('cite',last))
            last.append((n['source'],n['evidence'])); continue
        last=None; s+=chr(PUA+len(o)); o.append({'term':lambda:('term',n['term'],n['text']),'maths':lambda:('maths',tex(n['tex'])),'gap':lambda:('gap',n['index'])}[t]())
    return curl(s),o
def blocks(b): assert all(x['type']=='paragraph' for x in b),b; return [flat(x['content']) for x in b]
def one(b): r=blocks(b); assert len(r)==1,b; return r[0]
def plain(b):
    "the words alone, as somebody reads them"
    return ' '.join(''.join(c if ord(c)<PUA or ord(c)>PUA+999 else {'cite':lambda x:'','term':lambda x:x[2],'maths':lambda x:x[1],'gap':lambda x:'__'}[o[ord(c)-PUA][0]](o[ord(c)-PUA]) for c in s) for s,o in blocks(b))
def who(a): return a[0] if len(a)==1 else ' and '.join(a) if len(a)==2 else f'{a[0]} and {NUMBER[len(a)-1]} colleagues'
def number(on,n,label,size=13,color='var(--action)'):
    "a number behind a sentence: small to the eye, 48 px to the finger"
    return f'<button type="button" onClick="{{{{ {on} }}}}" aria-label="{label}" data-small="1" style="border:0;background:none;padding:10px 22px 25px 20px;margin:-10px -20px -25px -19px;color:{color};font-size:{size}px;line-height:1;font-weight:700;vertical-align:super;white-space:nowrap;cursor:pointer">{n}</button>'
def word(on,t): return f'<button type="button" onClick="{{{{ {on} }}}}" data-small="1" style="position:relative;z-index:1;border:0;background:none;padding:11px 0;margin:-11px 0;color:inherit;font:inherit;text-decoration:underline dotted 2px var(--action);text-underline-offset:5px;cursor:pointer">{t}</button>'
MATH="font-family:'STIX Two Text',Georgia,serif;font-size:1.06em"
def math_(t): return ''.join(f'<i style="{MATH}">{x}</i>' if re.fullmatch(r'[a-zλ]+',x) else f'<sup style="font-size:.72em;line-height:0">{math_(x[2:-1])}</sup>' if x.startswith('^(') else f'<span style="{MATH}">{x}</span>' for x in re.split(r'(\^\([^)]*\)|[a-zλ]+)',t) if x)
class Book:
    "what one page needs: it collects the sources and the words that this page really shows"
    def __init__(b,size=13): b.cites=[]; b.terms={}; b.size=size
    def cite(b,group):
        g=tuple(dict.fromkeys(group))
        if g not in b.cites: b.cites.append(g)
        return b.cites.index(g)
    def nums(b,g): n=list(dict.fromkeys(x for x,_ in g)); return ', '.join(map(str,n)),('Source ' if len(n)==1 else 'Sources ')+' and '.join([', '.join(map(str,n[:-1]))]*(len(n)>1)+[str(n[-1])])
    def term(b,k): b.terms.setdefault(k.replace('-','_'),k); return 'term.'+k.replace('-','_')
    def line(b,so):
        "one paragraph for the page; a number never starts a new line"
        s,o=so; out=''
        def piece(c):
            if not PUA<=ord(c)<PUA+999: return html.escape(c,quote=False)
            x=o[ord(c)-PUA]
            if x[0]=='cite': n,l=b.nums(x[1]); return number(f'src.c{b.cite(x[1])}',n,l,b.size)
            return word(b.term(x[1]),html.escape(x[2])) if x[0]=='term' else math_(x[1])
        for w in re.findall(r'\s+|\S+',s):
            h=''.join(map(piece,w)); out+=f'<span style="white-space:nowrap">{h}</span>' if '<button' in h else h
        return out
    def html(b,bl): return [b.line(x) for x in blocks(bl)]
    def say(b,bl):
        "one text for the script of the page: ⟦0⟧ is a number to open, ⟨t⟩ a formula"
        s,o=one(bl); return ''.join(c if not PUA<=ord(c)<PUA+999 else {'cite':lambda x:f'⟦{b.cite(x[1])}⟧','maths':lambda x:f'⟨{x[1]}⟩','term':lambda x:x[2]}[o[ord(c)-PUA][0]](o[ord(c)-PUA]) for c in s)
    def exercise(b,k,mix=None,keys=None):
        e=STEP[k]['exercise']; t=e['type']; S=b.say; o=dict(type=t,ask=S(e['ask']),hints=[S(h) for h in e['hints']])
        if 'right' in e: o['right']=S(e['right'])
        if 'otherwise' in e: o['otherwise']=S(e['otherwise'])
        if t=='order': o.update(items=[S(i) for i in e['items']],mix=mix); assert sorted(mix)==list(range(len(e['items'])))
        elif t=='fill':
            s,q=one(e['text']); assert [x[1] for x in q]==list(range(len(e['gaps'])))
            o.update(text=re.split('[\ue000-\ue3e7]',s),blanks=e['gaps'],tiles=mix,wrong=[[w['tile'],S(w['say'])] for w in e['wrong']]); assert sorted(mix)==sorted(e['tiles'])
        elif t=='number': o.update(unit=e['unit'],answer=e['answer'],tol=e['tolerance'],wrong=[[w['answer'],S(w['say'])] for w in e['wrong']])
        elif t=='formula': o.update(lead='',answer=e['answer'],keys=keys,wrong=[[w['answer'],S(w['say'])] for w in e['wrong']],note=[f'⟨{n}⟩: {curl(v["means"])}' for n,v in e['symbols'].items()])
        elif t=='choice': o['options']=[dict(text=S(q['text']),say=S(q['say']),**({'ok':True} if q['correct'] else {})) for q in (e['options'][i] for i in mix)]; assert sorted(mix)==list(range(len(e['options'])))
        elif t=='spot': o['lines']=[dict(text=S(q['text']),say=S(q['say']),**({'ok':True} if q['correct'] else {})) for q in e['lines']]
        elif t=='predict': o.update(change=S(e['change']),items=[dict(t=S(i['text']),ans=i['goes'],say=S(i['say'])) for i in e['items']])
        elif t=='sort': o.update(groups=[curl(g['name']) for g in e['groups']],items=[dict(t=S(i['text']),ans=n,say=S(i['say'])) for n,g in enumerate(e['groups']) for i in g['items']],mix=mix); assert sorted(mix)==list(range(len(o['items'])))
        elif t=='explore': c=e['controls'][0]; o['start']=c['start']
        return o
    def works(b,g):
        r={}
        for n,ev in g:
            w=WORK[n]; e=next(x for x in w['evidence'] if x['id']==ev); q=r.setdefault(n,dict(a=f"{who(w['authors'])}, {w['year']}",t=curl(w['title']),e=[])); q['e'].append(dict(x=b.say(e['says']),p=curl(e['where'])))
        return list(r.values())
    def js(b):
        "the words and the sources of this page as constants of its script"
        terms={n:[curl(LESSON['terms'][k]['term'][:1].upper()+LESSON['terms'][k]['term'][1:]),b.say(LESSON['terms'][k]['means'])] for n,k in b.terms.items()}
        cites=[dict(n=b.nums(g)[0],l=b.nums(g)[1],w=b.works(g)) for g in b.cites]; j=lambda v: json.dumps(v,ensure_ascii=False)
        return f'const TERMS = {j(terms)};\nconst CITES = {j(cites)};\n'
# ------------------------------------------------------------ what can stand next to the words
ROLE={'ink':'ink','ink-soft':'soft','blue':'blue','gold':'gold','white':'white','on-gold':'onsun','ground':'ground','wash':'sky','line':'line','ember':'emberf','leaf':'leaf','violet':'violet'}
CROP={'machine.svg':(12,24,326,252),'coin.svg':(18,-4,332,272),'squares.svg':(12,34,330,218),'dust.svg':(20,8,312,268)}   # the empty margin of a drawing is cut off
def drawing(v,css=''):
    s=open(DIR+'the-cat-in-the-box/'+v['file'].rsplit('/',1)[1]).read(); s=re.sub(r'<!--.*?-->|<title>.*?</title>','',s,flags=re.S); s=re.sub(r'\s*\n\s*','',s); s=re.sub(r' id="[^"]*"','',s)
    s=re.sub(r'var\(--nw-([\w-]+), [^)]*\)',lambda m:f'var(--{ROLE[m[1]]})',s); assert '--nw-' not in s
    x,y,w,h=CROP[v['file'].rsplit('/',1)[1]]
    return re.sub(r'^<svg [^>]*>',f'<svg viewBox="{x} {y} {w} {h}" width="100%" role="img" aria-label="{html.escape(curl(v["alt"]))}" font-size="14" style="display:block;font-family:Commissioner,sans-serif;{css}">',s)
def table(b,v,size=17):
    head=''.join(f'<th scope="col" style="padding:6px 10px 8px {0 if i==0 else 10}px;text-align:left;vertical-align:bottom;font-size:15px;line-height:19px;font-weight:600;color:var(--soft);border-bottom:2.5px solid var(--ink)">{html.escape(curl(c))}</th>' for i,c in enumerate(v['columns']))
    rows=''.join('<tr>'+''.join(f'<td style="padding:9px 10px 9px {0 if i==0 else 10}px;font-size:{size}px;line-height:22px;font-weight:{600 if i==0 else 400};border-bottom:1.5px solid var(--line)">{b.html(c)[0]}</td>' for i,c in enumerate(r))+'</tr>' for r in v['rows'])
    return f'<table style="width:100%;border-collapse:separate;border-spacing:0"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>'
