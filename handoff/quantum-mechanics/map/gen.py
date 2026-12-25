"""Write the unit files of the map from part1.py, part2.py and part3.py."""
import os, re, sys, textwrap, yaml
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1]
units = []
LEVEL = {'F': 'foundations', 'C': 'core', 'A': 'advanced', 'E': 'expert'}
def U(id, title, question, summary, animal):
    units.append(dict(id=id, title=title, question=question, summary=summary, animal=animal, C=[], L=[], K=None))
def C(id, title, summary, level, needs, sources, related=(), aliases=()):
    units[-1]['C'].append(dict(id=id, title=title, summary=summary, level=LEVEL[level], needs=list(needs), related=list(related), aliases=list(aliases), sources=list(sources)))
def L(id, title, short, goal, teaches):
    units[-1]['L'].append(dict(id=id, title=title, short=short, goal=goal, teaches=list(teaches)))
def K(title, goal):
    units[-1]['K'] = (title, goal)
for part in ('part1.py', 'part2.py', 'part3.py'):
    exec(open(os.path.join(S, 'map', part), encoding='utf-8').read())

def q(text):
    """A plain scalar where YAML allows it, otherwise double quotes."""
    text = re.sub(r'\s+', ' ', text.strip())
    plain = text and text[0] not in '-?:,[]{}#&*!|>\'"%@`' and ': ' not in text and ' #' not in text and not text.endswith(':')
    if plain and yaml.safe_load(text) == text:
        return text
    return '"' + text.replace('\\', '\\\\').replace('"', '\\"') + '"'
def flow(items):
    return '[' + ', '.join(items) + ']'
def folded(text, indent):
    pad = ' ' * indent
    return '>-\n' + '\n'.join(textwrap.wrap(re.sub(r'\s+', ' ', text.strip()), 100 - indent, initial_indent=pad, subsequent_indent=pad, break_on_hyphens=False, break_long_words=False))

missing = []
for u in units:
    if u['id'] == 'first-look':
        continue
    path = os.path.join(S, 'drafts', 'animals', u['animal'] + '.yaml')
    if os.path.exists(path):
        a = yaml.safe_load(open(path, encoding='utf-8'))['animal']
    else:
        missing.append(u['animal'])
        a = dict(model=u['animal'], name=u['animal'], story='STORY MISSING.', source='nist-codata-constants-2022', where='-')
    o = ['format: unit/1', f"id: {u['id']}", f"title: {q(u['title'])}", f"question: {q(u['question'])}", f"summary: {q(u['summary'])}", '']
    o += ['animal:', f"  model: {a['model']}", f"  name: {q(a['name'])}", f"  story: {folded(a['story'], 4)}", f"  source: {a['source']}", f"  where: {q(a['where'])}"]
    if a.get('link'):
        o.append(f"  link: {q(a['link'])}")
    o += ['', 'concepts:']
    for c in u['C']:
        o += [f"  - id: {c['id']}", f"    title: {q(c['title'])}", f"    summary: {q(c['summary'])}", f"    level: {c['level']}", f"    needs: {flow(c['needs'])}"]
        if c['related']:
            o.append(f"    related: {flow(c['related'])}")
        if c['aliases']:
            o.append(f"    aliases: {flow(c['aliases'])}")
        o.append(f"    sources: {flow(c['sources'])}")
    o += ['', 'lessons:']
    for l in u['L']:
        o += [f"  - id: {l['id']}", f"    title: {q(l['title'])}", f"    short: {q(l['short'])}", f"    goal: {q(l['goal'])}", f"    teaches: {flow(l['teaches'])}"]
    o += ['', 'checkpoint:', f"  id: {u['id']}-checkpoint", f"  title: {q(u['K'][0])}", '  short: Checkpoint', f"  goal: {q(u['K'][1])}"]
    open(os.path.join(OUT, u['id'] + '.yaml'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
with open(os.path.join(OUT, 'map.yaml'), 'w', encoding='utf-8') as f:
    f.write('format: map/1\nsubject: quantum-mechanics\ncomplete: true\nunits:\n' + ''.join(f"  - {u['id']}\n" for u in units))
print(len(units), 'units;', sum(len(u['C']) for u in units), 'concepts and', sum(len(u['L']) for u in units), 'lessons outside first-look; animals missing:', missing)
