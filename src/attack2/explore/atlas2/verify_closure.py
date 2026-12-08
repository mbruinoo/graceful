# verify_closure.py M : independent closure by brute force (insert points, hang leaves, test graceful directly),
# compare counts and flags with atlas.cpp output (data dir arg 2) via the query module.
import sys
from itertools import product
def graceful(E, mm):
    return sorted(abs(a-b) for a,b in E) == list(range(1, mm+1))
def canonE(E): return frozenset((min(a,b),max(a,b)) for a,b in E)
def Lkids(E, m):
    out = set()
    for g in range(m+2):
        sh = lambda z: z + (z >= g)
        NE = [(sh(a), sh(b)) for a,b in E]
        for u in range(m+1):
            F = NE + [(g, sh(u))]
            if graceful(F, m+1): out.add(canonE(F))
    return out
def Dkids(E, m):
    out = set()
    for g1 in range(m+2):
        for g2 in range(g1, m+2):
            sh = lambda z: z + (z >= g1) + (z >= g2)
            NE = [(sh(a), sh(b)) for a,b in E]; X, Y = g1, g2+1
            for u in range(m+1):
                for v in range(m+1):
                    F = NE + [(X, sh(u)), (Y, sh(v))]
                    if graceful(F, m+2): out.add(canonE(F))
    return out
M = int(sys.argv[1])
lev = {1: {canonE([(0,1)]): 7}, 2: {canonE([(0,2),(2,1)]): 6, canonE([(2,0),(0,1)]): 6}}
for m in range(1, M+1):
    lev.setdefault(m, {})
    for E, f in list(lev[m].items()):
        if m+1 <= M:
            for c in Lkids(E, m): lev.setdefault(m+1, {}); lev[m+1][c] = lev[m+1].get(c, 0) | 4 | (f & 1)
        if m+2 <= M:
            for c in Dkids(E, m): lev.setdefault(m+2, {}); lev[m+2][c] = lev[m+2].get(c, 0) | 4 | (f & 2)
sys.path.insert(0, '.')
import atlasq
A = atlasq.Atlas(sys.argv[2])
for m in range(1, M+1):
    mine = {canonE(p.edges): p.flags & 7 for p in A.placements(m)}
    print(m, len(lev[m]), len(mine), 'MATCH' if mine == lev[m] else 'MISMATCH')
