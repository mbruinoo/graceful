# S(K,2,M) (labels 0..K(M+2)) from a centre-0 placement of S(K-1,2,M): hub0 = 0 with leaves at the top M labels,
# its mid just below, the centre at 1, the rest = the centre-0 placement shifted up by 1. Checked against the
# definition (labels, lengths, longest-first growth) by checkall-style code.
import sys
from allj import placement
def build(K, M):
    J = K-1; mK = K*(M+2)
    edges = [(0, mK-t) for t in range(M)] + [(0, mK-M), (1, mK-M)]
    for mid, hub, lv in placement(J, M):
        edges += [(1, mid+1), (mid+1, hub+1)] + [(hub+1, x+1) for x in lv]
    return mK, edges
def ok(mK, E):
    labs = sorted({v for e in E for v in e})
    if labs != list(range(mK+1)) or len(E) != mK: return "labels"
    if sorted(abs(x-y) for x, y in E) != list(range(1, mK+1)): return "lengths"
    E = sorted(E, key=lambda e: -abs(e[0]-e[1])); placed = set(E[0])
    for x, y in E[1:]:
        if (x in placed) == (y in placed): return "growth"
        placed |= {x, y}
    return "ok"
bad = []
for K in range(5, 61):
    if K-1 == 6: continue
    for M in range(1 if (K-1) % 4 in (0, 1) else 2, 16):
        r = ok(*build(K, M))
        if r != "ok": bad.append((K, M, r))
print("opening K=5..60 (K != 7), M up to 15:", "all pass" if not bad else bad[:5])
