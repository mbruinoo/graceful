"""pl.py: placements (graceful tree labellings) and the moves L and D, from the definitions.
A placement on labels 0..m is a list lo[1..m] (lo[0] unused): bracket d = [lo[d], lo[d]+d]."""
import sys
from functools import lru_cache

def placements(m):
    """all graceful tree labellings with m edges (as tuples lo with lo[0]=None)."""
    out = []
    par = list(range(m + 1))
    def find(x):
        while par[x] != x: x = par[x]
        return x
    lo = [None] * (m + 1)
    def rec(d):
        if d == 0:
            out.append(tuple(lo)); return
        for a in range(0, m - d + 1):
            ra, rb = find(a), find(a + d)
            if ra == rb: continue
            par[ra] = rb; lo[d] = a
            rec(d - 1)
            par[ra] = ra
    rec(m)
    return out

def edges(lo):
    m = len(lo) - 1
    return [(lo[d], lo[d] + d) for d in range(1, m + 1)]

def is_graceful(E, m):
    if len(E) != m: return False
    L = sorted(abs(a - b) for a, b in E)
    if L != list(range(1, m + 1)): return False
    par = list(range(m + 1))
    def find(x):
        while par[x] != x: x = par[x]
        return x
    for a, b in E:
        ra, rb = find(a), find(b)
        if ra == rb: return False
        par[ra] = rb
    return True

def to_lo(E, m):
    lo = [None] * (m + 1)
    for a, b in E:
        a, b = min(a, b), max(a, b); lo[b - a] = a
    return tuple(lo)

def crossing(lo, g):
    m = len(lo) - 1
    return [d for d in range(1, m + 1) if lo[d] < g <= lo[d] + d]

def L_r(lo, g):
    """r if gap g is L-usable (crossing set = r..m), else None."""
    m = len(lo) - 1
    C = crossing(lo, g)
    r = m + 1 - len(C)
    return r if C == list(range(r, m + 1)) else None

def L_moves(lo):
    """yield (g, receiver_old_label, new_lo)."""
    m = len(lo) - 1
    for g in range(0, m + 2):
        r = L_r(lo, g)
        if r is None: continue
        for t in (g - r, g + r - 1):
            if 0 <= t <= m:
                sh = lambda z: z + (z >= g)
                E = [(sh(a), sh(b)) for a, b in edges(lo)] + [(sh(t), g)]
                assert is_graceful(E, m + 1)
                yield g, t, to_lo(E, m + 1)

def word(lo, g1, g2):
    m = len(lo) - 1
    return ''.join(str((lo[d] < g1 <= lo[d] + d) + (lo[d] < g2 <= lo[d] + d)) for d in range(1, m + 1))

import re
WRE = re.compile(r'^(0*)(?:1|20)*(2*)$')
def D_free(lo, g1, g2):
    """(a+1, m-b+2) if the stretch word has the IC2 form, else None.  (a, b as in PROOF_IC2: leading 0s, trailing 2s
    after the (1|20)* part; we compute by the collision test directly.)"""
    m = len(lo) - 1
    seen = set()
    for d in range(1, m + 1):
        L = d + (lo[d] < g1 <= lo[d] + d) + (lo[d] < g2 <= lo[d] + d)
        if L in seen: return None
        seen.add(L)
    miss = [v for v in range(1, m + 3) if v not in seen]
    return tuple(miss)

def D_moves(lo, maxmu=None):
    """yield (g1, g2, tx, ty, new_lo): new points X=g1, Y=g2+1 (new labels), hung on old labels tx, ty."""
    m = len(lo) - 1
    for g1 in range(0, m + 2):
        for g2 in range(g1, m + 2):
            if maxmu is not None and g2 - g1 > maxmu: continue
            fr = D_free(lo, g1, g2)
            if fr is None: continue
            X, Y = g1, g2 + 1
            sh = lambda z: z + (z >= g1) + (z >= g2)
            old_at = {sh(z): z for z in range(m + 1)}
            for hx, hy in (fr, fr[::-1]):
                for TX in (X - hx, X + hx):
                    for TY in (Y - hy, Y + hy):
                        if TX in old_at and TY in old_at:
                            E = [(sh(a), sh(b)) for a, b in edges(lo)] + [(TX, X), (TY, Y)]
                            assert is_graceful(E, m + 2), (lo, g1, g2, TX, TY)
                            yield g1, g2, old_at[TX], old_at[TY], to_lo(E, m + 2)
