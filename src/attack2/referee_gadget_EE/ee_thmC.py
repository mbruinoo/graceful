# ee_thmC.py -- referee EE: Theorem C of unequal4b/REPORT.md, written statement vs corrected statement
# vs exact JM decision, over all arrangements e (half-shift h -> e_h extra leaves) in small ranges.
import sys
from collections import Counter
from itertools import product
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from ee_exact import is_JM

def rot_decomps(pos, neg):
    """all multisets of rotation sizes u+v over decompositions of {+u^pos[u]} u {-v^neg[v]} into Rot(u,v)={u^v,(-v)^u}"""
    pos = +pos; neg = +neg
    if not pos and not neg: return {()}
    if not pos or not neg: return set()
    u = max(pos); out = set()
    for v in list(neg):
        if pos[u] >= v and neg[v] >= u:
            p2 = pos.copy(); n2 = neg.copy(); p2[u] -= v; n2[v] -= u
            for r in rot_decomps(p2, n2): out.add(tuple(sorted(r + (u + v,))))
    return out

def balance(sizes, base):
    return any(abs(base + sum(s * x for s, x in zip(sg, sizes))) <= 1 for sg in product((1, -1), repeat=len(sizes)))

def thmC(k, e, corrected):
    g = [min(e[a], e[-a]) for a in range(1, k + 1)] + [0]
    if any(g[i] < g[i + 1] for i in range(k)): return False
    O = [b for b in range(1, k + 1) for _ in range(g[b - 1] - g[b])]
    z = e[0]
    pos = Counter({a: e[a] - e[-a] for a in range(1, k + 1) if e[a] > e[-a]})
    neg = Counter({a: e[-a] - e[a] for a in range(1, k + 1) if e[-a] > e[a]})
    exc = z == 0 and (len(O) == 1 or (len(O) % 2 == 1 and set(O) == {1}))
    for R in rot_decomps(pos, neg):
        if corrected and exc:
            if balance(list(R) + [2 * b for b in O], 0): return True
        else:
            if balance(list(R), (2 * sum(O) + z) % 2): return True
    return False

for J, E in [(5, 6), (7, 3)]:
    k = (J - 1) // 2; st = Counter(); smallest = None
    for t in product(range(E + 1), repeat=J):
        e = {h: t[h + k] for h in range(-k, k + 1)}
        if sum(h * n for h, n in e.items()): continue
        w, c = thmC(k, e, False), thmC(k, e, True)
        if not (w or c): continue
        truth = is_JM(Counter({2 * h: n for h, n in e.items() if n}))
        st[(w, c, truth)] += 1
        if w and not truth:
            D = sum(t)
            if smallest is None or D < smallest[0]: smallest = (D, t)
    print("J=%d, e_h<=%d: (written,corrected,exact) counts %s; smallest written-but-false %s" % (J, E, dict(st), smallest))
