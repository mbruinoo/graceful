"""bld.py: which placements (m <= M) are buildable from the edge 0-1 by L and D (and by L alone),
by running the moves backwards (delete one leaf / two non-adjacent leaves, close up, still graceful)."""
import sys, pickle, pl

def adj(lo):
    m = len(lo) - 1; A = [[] for _ in range(m + 1)]
    for a, b in pl.edges(lo): A[a].append(b); A[b].append(a)
    return A

def close_up(lo, dels):
    m = len(lo) - 1; ds = sorted(dels)
    f = lambda z: z - sum(1 for x in ds if x < z)
    E = [(f(a), f(b)) for a, b in pl.edges(lo) if a not in dels and b not in dels]
    k = m - len(dels)
    return pl.to_lo(E, k) if pl.is_graceful(E, k) else None

def compute(M):
    bL = {1: set(pl.placements(1))}; bLD = {1: set(pl.placements(1))}
    allp = {1: pl.placements(1)}
    for m in range(2, M + 1):
        P = pl.placements(m); allp[m] = P
        bL[m] = set(); bLD[m] = set()
        for lo in P:
            A = adj(lo); leaves = [x for x in range(m + 1) if len(A[x]) == 1]
            okL = okD = False
            for x in leaves:
                q = close_up(lo, {x})
                if q is not None:
                    if q in bL[m - 1]: okL = True
                    if q in bLD[m - 1]: okD = True
            if not okD and m >= 3:
                for i, x in enumerate(leaves):
                    for y in leaves[i + 1:]:
                        if y in A[x]: continue
                        q = close_up(lo, {x, y})
                        if q is not None and q in bLD[m - 2]: okD = True; break
                    if okD: break
            if okL: bL[m].add(lo)
            if okD: bLD[m].add(lo)
        print(m, len(P), 'L-buildable', len(bL[m]), 'LD-buildable', len(bLD[m]), file=sys.stderr)
    return allp, bL, bLD

if __name__ == '__main__':
    M = int(sys.argv[1])
    allp, bL, bLD = compute(M)
    pickle.dump((allp, bL, bLD), open('bld%d.pkl' % M, 'wb'))
