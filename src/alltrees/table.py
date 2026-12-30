#!/usr/bin/env python3
"""table.py DIR   (DIR/<m1>x<m2>.../n<N>.txt from cordial_exc): failures by group and n, and how many are two-star trees."""
import sys, os, math
def deg_of(p):
    n = len(p) + 1; d = [0] * n; adj = [[] for _ in range(n)]
    for i, q in enumerate(p, 1): d[i] += 1; d[q] += 1; adj[i].append(q); adj[q].append(i)
    return d, adj
def shape(p):
    """('adjacent'|'middle'|None, d1, d2) for two stars; 'path'."""
    d, adj = deg_of(p); n = len(d)
    if max(d) <= 2: path = True
    else: path = False
    out = []
    for x in range(n):
        for y in adj[x]:
            if x < y and all(d[v] == 1 for v in range(n) if v not in (x, y)): out.append(('adjacent', max(d[x], d[y]), min(d[x], d[y])))
    for w in range(n):
        if d[w] == 2:
            x, y = adj[w]
            if all(d[v] == 1 for v in range(n) if v not in (x, y, w)): out.append(('middle', max(d[x], d[y]), min(d[x], d[y])))
    return path, out
for name, mods in [('2x2',[2,2]),('2x2x2',[2,2,2]),('4x2',[4,2]),('8',[8]),('3x3',[3,3]),('9',[9]),('6x2',[6,2]),('2x2x2x2',[2,2,2,2]),('4x4',[4,4]),('4x2x2',[4,2,2]),('8x2',[8,2])]:
    d = os.path.join(sys.argv[1], name); k = math.prod(mods); e = math.lcm(*mods)
    ns = []; rows = []
    n = 2
    while os.path.exists(os.path.join(d, f'n{n}.txt')):
        L = open(os.path.join(d, f'n{n}.txt')).read().split('\n')
        summ = [l for l in L if l.startswith('n ')]
        if not summ: break
        ns.append(n); total, fails = int(summ[0].split()[3]), int(summ[0].split()[5])
        if fails:
            ts = [[int(x) for x in l.split()[1:]] for l in L if l.startswith('FAIL')]
            sh = [shape(t) for t in ts]
            proved = []
            for path, out in sh:
                for kind, a, b in out:
                    if a % e == 0 and b % e == 0 and ((kind == 'adjacent' and n == k) or (kind == 'middle' and (n == k + 1 or (n == k - 1 and e == 2)))):
                        proved.append(f'{kind} ({a},{b})'); break
            rows.append((n, total, fails, len(proved), ', '.join(sorted(proved)), sum(p for p, _ in sh)))
        n += 1
    print(f'{name} |A|={k} checked n=2..{ns[-1]}')
    for r in rows: print('   n=%d trees=%d fails=%d two-star-proved=%d [%s] path=%d' % r)
