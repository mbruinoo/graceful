"""D steps in the explicit T(a,b,L) chains (src/families/tail.py for L = 2 mod 3, src/families1/gen.py for L = 1 mod 3).
For each two-leaf step: is it essential (neither single leaf can be inserted first, gracefully), the letter word
(J/j, middle letters s, l, B, I/i) and the intermediate defects (deltaA, deltaB) of dmine.cpp.
usage: python3 dchains.py AMAX LMAX"""
import sys, os
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'families'))
import tail
sys.path.insert(0, os.path.join(here, '..', 'families1'))
import gen

def lengths_ok(line, adj):
    pos = {v: i for i, v in enumerate(line)}; seen = set()
    for v in line:
        for u in adj[v]:
            if u in pos and pos[u] > pos[v]:
                l = pos[u] - pos[v]
                if l in seen: return False
                seen.add(l)
    return len(seen) == len(line) - 1

def analyse_D(new, adj, x1v, x2v):
    """new: line after the step (list of vertices); x1v, x2v: the two new leaves."""
    n = len(new); pos = {v: i for i, v in enumerate(new)}
    br = {}
    for v in new:
        for u in adj[v]:
            if u in pos and pos[u] > pos[v]: br[pos[u] - pos[v]] = (pos[v], pos[u])
    def par(x): return [u for u in adj[x] if u in pos][0]
    da, db = abs(pos[x1v] - pos[par(x1v)]), abs(pos[x2v] - pos[par(x2v)])
    xs, xl = (pos[x1v], pos[x2v]) if da < db else (pos[x2v], pos[x1v]); d1, d2 = min(da, db), max(da, db)
    over = lambda d, x: br[d][0] < x < br[d][1]
    I, J = int(over(d2, xs)), int(over(d1, xl))
    lw = ''; sa = str(J); sb = ''; v = d1 + 1
    while v < d2:
        k = over(v, xs) + over(v, xl)
        if k == 1:
            o = over(v, xs); lw += 's' if o else 'l'; sa += '0' if o else '1'; sb += '1' if o else '0'; v += 1
        else:
            assert k == 0 and over(v + 1, xs) and over(v + 1, xl); lw += 'B'; sa += '01'; sb += '01'; v += 2
    sb += str(I)
    runs = lambda s, c: sum(1 for q in range(len(s)) if s[q] == c and (q == 0 or s[q - 1] != c))
    dA, dB = runs(sa, '1'), runs(sb, '0')
    one_a = lengths_ok([u for u in new if u != x2v], adj); one_b = lengths_ok([u for u in new if u != x1v], adj)
    ess = not one_a and not one_b
    assert ess == (dA >= 1 and dB >= 1), (new, x1v, x2v)
    return ('J' if J else 'j') + lw + ('I' if I else 'i'), dA, dB, ess

def replay(edges, start, steps, stats, tag):
    adj = {}
    for u, v in edges: adj.setdefault(u, []).append(v); adj.setdefault(v, []).append(u)
    line = list(start)
    for st in steps:
        for (v, s) in sorted(st, key=lambda t: t[1]): line.insert(s, v)
        assert lengths_ok(line, adj), (tag, line)
        if len(st) == 2:
            lw, dA, dB, ess = analyse_D(line, adj, st[0][0], st[1][0])
            stats['D'] += 1; stats['ess'] += ess; stats['d%d,%d' % (dA, dB)] += 1
            if ess and min(dA, dB) > 1: stats['ess_noone'] += 1; stats.setdefault('ex', tag)
            stats['w:' + lw] += 1

if __name__ == "__main__":
    AM, LM = int(sys.argv[1]), int(sys.argv[2]); stats = Counter(); trees = 0
    for L in range(1, LM + 1):
        for a in range(0, AM + 1):
            for b in range(a, AM + 1):
                if L % 3 == 2: r = tail.build(a, b, L)
                elif L % 3 == 1 and gen.is_open(a, b, L): r = gen.build(a, b, L)
                else: continue
                if r is None: continue
                trees += 1; replay(*r, stats, (a, b, L))
    print("trees", trees); [print(k, v) for k, v in sorted(stats.items(), key=lambda t: str(t[0]))]
