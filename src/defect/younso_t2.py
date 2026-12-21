"""Younso, hexagon:2612.01473v1, Theorem 2 donor (edges 12, 24, 03, 04, plus s pendant edges at 0), new leaf at
vertex 2: defect of every insertion, and the least number of label swaps to a graceful line of the target.
python3 younso_t2.py SMAX"""
import sys
from younso import graceful_bijections, defect

def swapdist(p, q):
    """least number of transpositions turning bijection p into q"""
    n = len(p); inv = {s: v for v, s in enumerate(q)}; seen = [False]*n; cyc = 0
    for v in range(n):
        if seen[v]: continue
        cyc += 1; w = v
        while not seen[w]: seen[w] = True; w = inv[p[w]]
    return n - cyc

for s in range(int(sys.argv[1]) + 1):
    m = 5 + s
    E = [(1, 2), (2, 4), (0, 3), (0, 4)] + [(0, 5 + i) for i in range(s)]
    donor = list(range(m))                       # vertex i on slot i
    new = m; Et = E + [(2, new)]
    G = graceful_bijections(m + 1, Et)
    row = []
    for g in range(m + 1):
        p = [t + (t >= g) for t in donor] + [g]
        row.append((g, defect(p, Et), min(swapdist(p, q) for q in G)))
    print(f"s={s}: target has {len(G)} graceful bijections; insert gap: (defect, least swaps) ",
          ' '.join(f"{g}:({d},{w})" for g, d, w in row))
