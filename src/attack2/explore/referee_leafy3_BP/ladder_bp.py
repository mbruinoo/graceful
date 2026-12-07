# Referee BP: Ladder lemma on ALL graceful tree placements with n <= N vertices (not only buildable ones),
# every usable gap 0..m+1, both sides, block lengths 1..X. Everything recomputed from scratch.
# Usage: python3 ladder_bp.py N X
import sys
from bp import usable, checked_insert, insert, is_graceful

def tree_placements(m):
    """all graceful placements on labels 0..m whose graph is a tree (edge of length d chosen for d = m..1)."""
    out = []
    parent = list(range(m + 1))
    def find(x):
        while parent[x] != x: x = parent[x]
        return x
    edges = []
    def rec(d):
        if d == 0:
            out.append(list(edges)); return
        for a in range(0, m - d + 1):
            b = a + d
            ra, rb = find(a), find(b)
            if ra == rb: continue
            parent[ra] = rb; edges.append((a, b))
            rec(d - 1)
            edges.pop(); parent[ra] = ra
    rec(m)
    return out

def check(E, X, stats):
    m = len(E)
    names = list(range(m + 1))
    for g in range(0, m + 2):
        r = usable(E, g)
        if r is None: continue
        for side in 'ab':
            t = g - r if side == 'a' else g + r - 1
            if not (0 <= t <= m): continue
            fedname = names[t]
            for x in range(1, X + 1):
                F, N, gg = E, names, g
                for k in range(x):
                    F, N, fed, gg = checked_insert(F, N, gg, side, r, ('new', k))
                    assert fed == fedname
                M = len(F)
                for i in range(x + 1):
                    if side == 'a':
                        G = g + i; L = g - r; R = g + r + 2 * i - 1
                    else:
                        G = g + x - i; L = g + x - r - 2 * i; R = g + x + r - 1
                    rr = usable(F, G)
                    assert rr == r + i, ('rung', E, g, r, side, x, i, rr)
                    assert G - rr == L and G + rr - 1 == R
                    # the fed vertex is the receiver on its side
                    if side == 'a': assert N[L] == fedname
                    else: assert N[R] == fedname
                    for rec in (L, R):
                        if 0 <= rec <= M:
                            F2, _ = insert(F, N, G, rec, 'z')
                            assert is_graceful(F2)
                            stats['recv'] += 1
                        else:
                            stats['missing'] += 1
                    stats['rungs'] += 1

if __name__ == '__main__':
    N = int(sys.argv[1]); X = int(sys.argv[2])
    for n in range(2, N + 1):
        P = tree_placements(n - 1)
        stats = {'rungs': 0, 'recv': 0, 'missing': 0}
        for E in P: check(E, X, stats)
        print(f'n={n}: {len(P)} tree placements, {stats["rungs"]} rungs, {stats["recv"]} receiver insertions checked, '
              f'{stats["missing"]} receivers off the ends (not checked), 0 failures')
