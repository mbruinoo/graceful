"""src/defect/WRITEUP.md section 1: Younso's two-edge arm. Own enumeration."""
from collections import Counter
V = ['A', 'B', 'C', 'D', 'u', 'r', 'l1', 'l2', 'l3', 'l4']
E = [('A', 'B'), ('B', 'C'), ('B', 'D'), ('C', 'u'), ('D', 'r')] + [('A', 'l%d' % i) for i in range(1, 5)]
n = len(V)
def orders():
    """all bijections V -> 0..n-1 with edge differences 1..n-1 distinct"""
    nb = {v: [] for v in V}
    for a, b in E: nb[a].append(b); nb[b].append(a)
    seq = ['A', 'B', 'C', 'D', 'u', 'r', 'l1', 'l2', 'l3', 'l4']  # each after a neighbour
    out = []; lab = {}; used = set(); diffs = set()
    def rec(i):
        if i == n: out.append(dict(lab)); return
        v = seq[i]
        for t in range(n):
            if t in used: continue
            nd = [abs(t - lab[u]) for u in nb[v] if u in lab]
            if len(set(nd)) < len(nd) or any(d in diffs for d in nd): continue
            lab[v] = t; used.add(t); diffs.update(nd); rec(i + 1); diffs.difference_update(nd); used.discard(t); del lab[v]
    rec(0); return out
def lengths(lab, edges): return sorted(abs(lab[a] - lab[b]) for a, b in edges)
def ins(lab, g, v):
    nl = {w: (t + 1 if t >= g else t) for w, t in lab.items()}; nl[v] = g; return nl
O = orders(); print('graceful orders of P:', len(O))
first = [(o, g) for o in O for g in range(n + 1) if lengths(ins(o, g, 'x'), E + [('r', 'x')]) == list(range(1, n + 1))]
print('graceful first insertions of x at r:', len(first), ' over', len({id(o) for o, g in first}), 'orders')
second = sum(1 for o, g in first for h in range(n + 2) if lengths(ins(ins(o, g, 'x'), h, 'y'), E + [('r', 'x'), ('x', 'y')]) == list(range(1, n + 2)))
print('graceful second insertions of y at x:', second)
E2 = E + [('r', 'x'), ('x', 'y')]
joint = []
for o in O:
    for px in range(n + 2):
        for py in range(n + 2):
            if px == py: continue
            lab = {w: t + (t >= min(px, py) - 0 and 0) for w, t in o.items()}
            # place x, y at final slots px, py: old dots fill the remaining slots in order
            rest = [s for s in range(n + 2) if s not in (px, py)]
            inv = sorted(o, key=lambda w: o[w]); lab = {w: rest[i] for i, w in enumerate(inv)}; lab['x'] = px; lab['y'] = py
            if lengths(lab, E2) == list(range(1, n + 2)): joint.append((o, px, py, lab))
adj = [j for j in joint if abs(j[1] - j[2]) == 1]
print('joint insertions: total', len(joint), 'adjacent', len(adj), 'orders admitting a separated one', len({id(j[0]) for j in joint if abs(j[1] - j[2]) > 1}))
# split each joint move: line after x alone
shapes = Counter(); allB2 = True
for o, px, py, lab in joint:
    mid = {w: t for w, t in lab.items() if w != 'y'}; slots = sorted(mid.values()); mid = {w: slots.index(t) for w, t in mid.items()}
    Em = E + [('r', 'x')]; L = lengths(mid, Em); c = Counter(L)
    dbl = [d for d in c if c[d] == 2]; miss = [d for d in range(1, n + 1) if c[d] == 0]
    up_w1 = len(dbl) == 1 and len(miss) == 1 and dbl[0] == miss[0] + 1 and all(c[d] <= 2 for d in c)
    # y's gap in mid: y at final slot py -> gap py in mid; shadow; B2 with width 1: shadow = {lengths >= e} minus one D-bracket
    g = py; br = [(min(mid[a], mid[b]), max(mid[a], mid[b])) for a, b in Em]
    sh = sorted(h - l for l, h in br if l < g <= h); e = abs(lab['y'] - lab['x']); M = miss[0] if miss else None; D = dbl[0] if dbl else None
    allL = sorted(h - l for l, h in br)
    want = sorted([d for d in allL if d >= e]); want.remove(D) if D in want else None
    b2 = up_w1 and e <= M and sh == want
    allB2 &= b2
    # creation shadow in P (x's gap): x at final slot px; in P its gap is px minus (1 if py < px)
    gx = px - (1 if py < px else 0); brP = [(o[a], o[b]) for a, b in E] if True else None
    brP = [(min(o[a], o[b]), max(o[a], o[b])) for a, b in E]; shP = sorted(h - l for l, h in brP if l < gx <= h)
    shapes[(D, M, tuple(shP), abs(mid['x'] - mid['r']), e, abs(px - py))] += 1
print('every joint move: middle line is an up band of width 1 and y repairs it by B2:', allB2)
for k, v in sorted(shapes.items()): print('  doubled %d missing %d | shadow of x gap in P %s | x-bracket %d y-bracket %d | slots apart %d : %d' % (k + (v,)))
