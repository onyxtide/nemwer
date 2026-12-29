# Compares the links between cell biology and the maps on other branches: python3 xlinks.py REF SUBJECT
import subprocess, sys, yaml, pathlib
root = pathlib.Path(__file__).resolve().parents[2]
LV = {'foundations': 0, 'core': 1, 'advanced': 2, 'expert': 3}
def mine():
    out = {}
    for f in (root/'curriculum/cell-biology').glob('*.yaml'):
        d = yaml.safe_load(f.read_text())
        for c in d.get('concepts') or []: out[c['id']] = c
    return out
def theirs(ref, subject):
    names = subprocess.run(['git', '-C', str(root), 'ls-tree', '-r', '--name-only', ref, f'curriculum/{subject}'], capture_output=True, text=True).stdout.split()
    out = {}
    for n in names:
        d = yaml.safe_load(subprocess.run(['git', '-C', str(root), 'show', f'{ref}:{n}'], capture_output=True, text=True).stdout)
        for c in d.get('concepts') or []: out[c['id']] = c
    return out
me = mine()
if len(sys.argv) < 3:
    want = {}
    for c in me.values():
        for kind in ('needs', 'related'):
            for x in c.get(kind) or []:
                if '/' in x: want.setdefault(x, []).append(f"{c['id']}[{kind}]")
    for x in sorted(want): print(x, '<-', ', '.join(want[x]))
    sys.exit()
ref, subject = sys.argv[1:3]
them = theirs(ref, subject)
alias = {a: k for k, c in them.items() for a in c.get('aliases') or []}
print(len(them), 'concepts in', subject)
for c in me.values():
    for kind in ('needs', 'related'):
        for x in c.get(kind) or []:
            if x.startswith(subject + '/'):
                i = x.split('/')[1]
                t = them.get(i) or them.get(alias.get(i))
                if not t: print('MISSING', c['id'], kind, x)
                elif kind == 'needs' and LV[t['level']] > LV[c['level']]: print('TOO HARD', c['id'], c['level'], x, t['level'])
                else: print('ok', c['id'], kind, x, t['level'], '(alias)' if i not in them else '')
myalias = {a: k for k, c in me.items() for a in c.get('aliases') or []}
for c in them.values():
    for kind in ('needs', 'related'):
        for x in c.get(kind) or []:
            if x.startswith('cell-biology/'):
                i = x.split('/')[1]
                t = me.get(i) or me.get(myalias.get(i))
                if not t: print('THEY MISS', c['id'], kind, x)
                elif kind == 'needs' and LV[t['level']] > LV[c['level']]: print('THEY NEED TOO HARD', c['id'], c['level'], x, t['level'])
                else: print('they link', c['id'], kind, x, t['level'])
