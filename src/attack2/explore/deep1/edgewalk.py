"""edgewalk.py: exhaustive search, small trees.  For a tree T and a start edge (u, v) (u at label 0, v at 1),
is T built by L / D moves?  Options: walk (each move at a gap touching the points just inserted; the first move
at the middle gap 1), maxmu (D window width).  Embedding: each new leaf must be an unused T-neighbour of the image
of the vertex it hangs on (all choices tried)."""
import sys, itertools, pl
from functools import lru_cache

def search(n, adjT, u, v, walk=True, maxmu=1, allowD=True, allowL=True):
    m_final = n - 1
    sys.setrecursionlimit(10000)
    dead = set()
    def allowed(m, lp, g):
        if not walk: return True
        return any(g == p or g == p + 1 for p in lp)
    def rec(lo, mp, lp):
        m = len(lo) - 1
        if m == m_final: return True
        key = (lo, mp, lp)
        if key in dead: return False
        used = set(mp)
        # L
        if allowL:
            for g in range(0, m + 2):
                if not allowed(m, lp, g): continue
                r = pl.L_r(lo, g)
                if r is None: continue
                for t in (g - r, g + r - 1):
                    if not (0 <= t <= m): continue
                    U = mp[t]
                    for W in adjT[U]:
                        if W in used: continue
                        sh = lambda z: z + (z >= g)
                        E = [(sh(a), sh(b)) for a, b in pl.edges(lo)] + [(sh(t), g)]
                        nlo = pl.to_lo(E, m + 1)
                        nmp = [None] * (m + 2)
                        for z in range(m + 1): nmp[sh(z)] = mp[z]
                        nmp[g] = W
                        if rec(nlo, tuple(nmp), (g,)): return True
        if allowD and m + 2 <= m_final:
            for g1 in range(0, m + 2):
                for g2 in range(g1, min(m + 1, g1 + maxmu) + 1):
                    if not (allowed(m, lp, g1) or allowed(m, lp, g2)): continue
                    fr = pl.D_free(lo, g1, g2)
                    if fr is None: continue
                    X, Y = g1, g2 + 1
                    sh = lambda z: z + (z >= g1) + (z >= g2)
                    old_at = {sh(z): z for z in range(m + 1)}
                    for hx, hy in (fr, fr[::-1]):
                        for TX in (X - hx, X + hx):
                            for TY in (Y - hy, Y + hy):
                                if TX not in old_at or TY not in old_at: continue
                                tx, ty = old_at[TX], old_at[TY]
                                UX, UY = mp[tx], mp[ty]
                                for WX in adjT[UX]:
                                    if WX in used: continue
                                    for WY in adjT[UY]:
                                        if WY in used or WY == WX: continue
                                        E = [(sh(a), sh(b)) for a, b in pl.edges(lo)] + [(TX, X), (TY, Y)]
                                        nlo = pl.to_lo(E, m + 2)
                                        nmp = [None] * (m + 3)
                                        for z in range(m + 1): nmp[sh(z)] = mp[z]
                                        nmp[X] = WX; nmp[Y] = WY
                                        if rec(nlo, tuple(nmp), (X, Y)): return True
        dead.add(key)
        return False
    lo0 = (None, 0)
    # walk start: only the middle gap 1 of the edge; encode lp so that allowed = {1}: lp = (1,) allows 1 and 2;
    # use a sentinel: we special-case by lp = (0.5,) -> allowed gaps g == 0.5 or 1.5 never; so handle directly:
    return rec_start(rec, lo0, (u, v), walk)

def rec_start(rec, lo0, mp0, walk):
    # first move restricted to gap 1 in walk mode: emulate by lp = (1,) but forbid gap 2 via a wrapper:
    # gap 2 at the edge is an end gap; we simply allow lp=(1,) (gaps 1, 2); gap 2 is the right end of the edge.
    return rec(lo0, mp0, (1,) if walk else ())

def trees(n):
    import subprocess
    out = subprocess.run(['python3', '../../../gentrees.py', str(n)], capture_output=True, text=True).stdout
    for line in out.split('\n'):
        if not line.strip(): continue
        x = list(map(int, line.split()))
        yield [(x[i], x[i + 1]) for i in range(0, len(x), 2)]

if __name__ == '__main__':
    import collections
    N = int(sys.argv[1]); walk = sys.argv[2] == 'walk'; maxmu = int(sys.argv[3]); moves = sys.argv[4] if len(sys.argv) > 4 else 'LD'
    for n in range(3, N + 1):
        tot = 0; bad = []
        for E in trees(n):
            adjT = collections.defaultdict(list)
            for a, b in E: adjT[a].append(b); adjT[b].append(a)
            # edges up to orientation; try both orientations (u at 0 or v at 0): an edge counts as OK if either works
            for a, b in E:
                tot += 1
                ok = search(n, adjT, a, b, walk, maxmu, 'D' in moves, 'L' in moves) or search(n, adjT, b, a, walk, maxmu, 'D' in moves, 'L' in moves)
                if not ok: bad.append((E, (a, b)))
        print('n=%d (tree, edge) pairs %d, failing %d' % (n, tot, len(bad)))
        for E, e in bad[:3]: print('   ', E, 'start edge', e)
        sys.stdout.flush()
