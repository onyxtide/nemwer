"""Reads the compact unit files (u*.txt) into a list of units."""
import re, glob, sys
LEVEL = dict(f='foundations', c='core', a='advanced', e='expert')
def split(line, n):
    parts = [p.strip() for p in line.split('|')]
    if len(parts) < n: parts += [''] * (n - len(parts))
    if len(parts) > n: raise SystemExit(f'too many parts: {line}')
    return parts
def items(text): return [t.strip() for t in text.split(',') if t.strip()]
def read(paths=None):
    units, unit, last = [], None, None
    for path in paths or sorted(glob.glob('units-*.txt')):
        for number, line in enumerate(open(path), 1):
            line = line.rstrip('\n')
            if not line.strip(): continue
            mark, rest = line[:2], line[2:].strip()
            if line.startswith('== '):
                ident, title = split(line[3:], 2)
                unit = dict(id=ident, title=title, concepts=[], lessons=[]); units.append(unit); last=None
            elif mark == '? ': unit['question'] = rest
            elif mark == '= ': unit['summary'] = rest
            elif mark == '@ ':
                m, n, s, l = split(rest, 4); unit['animal'] = dict(model=m, name=n, source=s, link=l)
            elif mark == '~ ': unit['animal']['where'] = rest
            elif mark == '> ': unit['animal']['story'] = rest
            elif mark == '* ':
                i, t, lev, needs, rel, ali, src = split(rest, 7)
                last = dict(id=i, title=t, level=LEVEL[lev], needs=items(needs), related=items(rel), aliases=items(ali), sources=items(src)); unit['concepts'].append(last)
            elif mark == '- ':
                i, t, short, teaches = split(rest, 4)
                last = dict(id=i, title=t, short=short or t, teaches=items(teaches)); unit['lessons'].append(last)
            elif mark == '! ':
                t, g = split(rest, 2); unit['checkpoint'] = dict(id=unit['id'] + '-checkpoint', title=t, short='Checkpoint', goal=g)
            elif mark == '  ':
                key = 'summary' if 'level' in last else 'goal'
                last[key] = (last.get(key, '') + ' ' + rest).strip()
            else: raise SystemExit(f'{path}:{number}: {line}')
    return units
def words(t): return len(t.split())
if __name__ == '__main__':
    us = read(sys.argv[1:] or None); over = 0; n = 0
    for u in us:
        if words(u['summary']) > 40: print('UNIT', u['id'], words(u['summary']))
        if words(u['animal']['story']) > 40: print('STORY', u['id'], words(u['animal']['story']))
        for c in u['concepts']:
            n += 1
            if words(c['summary']) > 25: over += 1; print(words(c['summary']), u['id'], c['id'])
        for l in u['lessons']:
            if words(l['goal']) > 25: print('GOAL', words(l['goal']), l['id'])
            if len(l['short']) > 28: print('SHORT', len(l['short']), l['id'], l['short'])
            if words(l['title']) > 8: print('TITLE', l['id'])
    print(len(us), 'units', n, 'concepts', over, 'over 25 words')
