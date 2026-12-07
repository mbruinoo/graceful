# Worked examples: the catalogue of one placement, and smallest buildable placements where a vertex of each
# non-guaranteed class cannot receive a leaf.
import sys; sys.argv = [sys.argv[0], "2", "3"]
from check import catalogue, insert, removable, edges
from corona import placements
from corona2 import buildable
a = (1, 1, 0)          # brackets: length1 = 1-2, length2 = 1-3, length3 = 0-3  (path 2-1-3-0)
print('placement', edges(a), 'removable leaves', removable(a))
for g, t, r in catalogue(a):
    print(f'  gap {g} (between old labels {g-1} and {g}), length {r}, new leaf on old label {t} -> {sorted(insert(a, g, t), key=lambda e: e[1]-e[0])}')
def classes(a):
    m = len(a); E = edges(a); deg = [0]*(m+1); nb = [[] for _ in range(m+1)]
    for lo, hi in E: deg[lo] += 1; deg[hi] += 1; nb[lo].append(hi); nb[hi].append(lo)
    R = removable(a); out = {}
    for v in range(m+1):
        if v in (0, m): c = 'E'
        elif any(w in R for w in nb[v]): c = 'T'
        elif v in R: c = 'RL (removable leaf)'
        elif deg[v] == 1: c = 'NL (other leaf)'
        elif any(w in (0, m) for w in nb[v]): c = 'NB (neighbour of 0 or m)'
        else: c = 'I (other internal)'
        out[v] = c
    return out
found = {}
for n in range(3, 8):
    for a in placements(n):
        if not buildable(a): continue
        recv = set(t for g, t, r in catalogue(a))
        for v, c in classes(a).items():
            if v not in recv and c not in found: found[c] = (n, edges(a), v, removable(a))
for c, x in found.items(): print(f'{c}: smallest n={x[0]}, placement {x[1]}, vertex {x[2]} cannot receive; removable leaves {sorted(x[3])}')
