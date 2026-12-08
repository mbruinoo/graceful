# draw.py FILE TAG : print a found build step by step as a rail of labels 0..m.  Each rail cell shows the
# target-tree vertex at that label once it is known (final map, pulled back through the steps); '*' marks
# the points inserted by this step, and the new edges are listed with their lengths.
import sys
for line in open(sys.argv[1]):
    if line.split()[0] != sys.argv[2]: continue
    F = dict(t.split('=', 1) for t in line.split()[1:] if '=' in t)
    E = [tuple(map(int, e.split('-'))) for e in F['start'].split(':', 1)[1].split(',')]
    m = len(E); ids = list(range(m + 1)); nxt = m + 1   # ids: stable point names
    hist = [(None, list(ids), list(E))]
    for step in F['steps'].split(','):
        k, gs, es = step.split(':'); gaps = list(map(int, gs.split('/')))
        newE = [tuple(map(int, p.split('-'))) for p in es.split(';') if not p.startswith('-')]
        pts = [gaps[0]] if len(gaps) == 1 else [gaps[0], gaps[1] + 1]
        nid = [None] * (m + 1 + len(pts))
        for z in range(m + 1): nid[z + sum(1 for g in gaps if z >= g)] = ids[z]
        for p in pts: nid[p] = nxt; nxt += 1
        ids = nid; m += len(pts)
        E = [(a + sum(1 for g in gaps if a >= g), b + sum(1 for g in gaps if b >= g)) for a, b in E] + newE
        hist.append((step, list(ids), pts))
    fm = list(map(int, F['final'].split(',')))
    name = {ids[x]: fm[x] for x in range(len(ids))}
    sym = lambda v: '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'[v]
    print(sys.argv[2], 'tree:', line.split('tree=')[1].strip())
    for h in hist:
        step, I, pts = h
        if step is None: print('start      ', ' '.join(sym(name[i]) for i in I)); continue
        k, gs, es = step.split(':')
        rail = ' '.join(('*' if x in pts else ' ')[0:0] + sym(name[I[x]]) for x in range(len(I)))
        mark = ' '.join('^' if x in pts else ' ' for x in range(len(I)))
        lens = ' '.join(f'{a}-{b}(len {abs(a-b)})' for a, b in (tuple(map(int, p.split('-'))) for p in es.split(';') if not p.startswith('-')))
        print(f'{k} gaps {gs:7s}', rail, '   new:', lens); print(' ' * 18 + mark)
