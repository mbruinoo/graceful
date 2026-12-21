"""Item 4, logic: a tree with no single-insert chain (ours holds) for which Younso's statement fails for a
decomposition T = P + r-x-y (some graceful line of P takes x at r and then y at x).  Own code."""
import sys
from younso_check import labellings, grace, peel_ok
edges = [tuple(e.split('-')) for e in "0-6 0-1 1-2 2-3 3-4 3-5 6-7 7-8 7-10 8-9 10-11".split()]
names = sorted({v for e in edges for v in e}, key=int)
TL = labellings(names, edges)
print('tree', ' '.join('-'.join(e) for e in edges), ': graceful lines', len(TL), ', reducible to an edge:', sum(peel_ok(l, edges) for l in TL))
deg = {v: sum(v in e for e in edges) for v in names}
for y in names:
    if deg[y] != 1: continue
    x = [a if b == y else b for a, b in edges if y in (a, b)][0]
    if deg[x] != 2: continue
    r = [a if b == x else b for a, b in edges if x in (a, b) and y not in (a, b)][0]
    EP = [e for e in edges if x not in e and y not in e]; Pn = [v for v in names if v not in (x, y)]
    EX = EP + [(r, x)]; ET = edges
    PL = labellings(Pn, EP); succ = adj = 0; ex = None
    for ln in PL:
        for g in range(len(ln) + 1):
            m1 = ln[:g] + [x] + ln[g:]
            if not grace(m1, EX): continue
            for h in range(len(m1) + 1):
                m2 = m1[:h] + [y] + m1[h:]
                if grace(m2, ET): succ += 1; ex = ex or (ln, m1, m2)
        for i in range(len(ln) + 1):
            for a, b in ((x, y), (y, x)):
                fin = ln[:i] + [a, b] + ln[i:]
                if grace(fin, ET): adj += 1
    print('arm r=%s x=%s y=%s: graceful lines of P %d, successive x then y: %d, adjacent joint: %d' % (r, x, y, len(PL), succ, adj))
    if ex: print('   example P line', ex[0], '->', ex[1], '->', ex[2])
