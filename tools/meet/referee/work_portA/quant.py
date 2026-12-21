"""Witness search for 'ours does not imply his' (src/defect/WRITEUP.md 1.4): for each 12-dot tree T without a chain of
single inserts, and each way of writing T = P' + r-x-y (y a leaf, x of degree 2), is there a graceful line of P' that
takes x at r and then y at x, both single graceful inserts?  Also: is Younso's target among the four?"""
import json
from lemma_brute import graceful_lines
from stuck12 import canon
stuck = json.load(open('stuck12.json'))
lines11 = graceful_lines(10)
def grace(m, E): return sorted(abs(a - b) for a, b in E) == list(range(1, m))
def ins(E, g, p):
    sh = lambda s: s + 1 if s >= g else s
    return [(sh(a), sh(b)) for a, b in E] + [(g, sh(p))], sh
# Younso target
P = [(0, 1), (1, 2), (1, 3), (2, 4), (3, 5), (0, 6), (0, 7), (0, 8), (0, 9)]; tgt = canon(12, P + [(5, 10), (10, 11)])
print("Younso's target among the four:", tgt in stuck)
by_canon = {}
for E in lines11: by_canon.setdefault(canon(10, E), []).append(E)
for c, E in stuck.items():
    E = [tuple(e) for e in E]; adj = {}
    for a, b in E: adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    for y in range(12):
        if len(adj[y]) != 1: continue
        x = adj[y][0]
        if len(adj[x]) != 2: continue
        r = [v for v in adj[x] if v != y][0]
        # P' = T - {x, y}; rooted canonical: mark r by a pendant marker is awkward; test all lines of P' and all r-images
        rem = [v for v in range(12) if v not in (x, y)]; idx = {v: i for i, v in enumerate(rem)}
        Pe = [(idx[a], idx[b]) for a, b in E if a not in (x, y) and b not in (x, y)]
        cP = canon(10, Pe); cT = canon(12, E); found = 0; tried = 0
        for L in by_canon.get(cP, []):
            for rs in range(10):                      # candidate slot of r: accept if attaching x-y there gives T
                L2 = L + [(rs, 10), (10, 11)]
                if canon(12, L2) != cT: continue
                tried += 1
                for g in range(11):
                    E1, sh = ins(L, g, rs)
                    if not grace(11, E1): continue
                    for h in range(12):
                        E2, sh2 = ins(E1, h, g)
                        if grace(12, E2): found += 1
        print('tree', E, '| y=%d x=%d r=%d | (line of P\', r) pairs tried %d | x-then-y successes %d' % (y, x, r, tried, found))
