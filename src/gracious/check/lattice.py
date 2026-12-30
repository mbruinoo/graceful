"""Checks the lattice step of ../STEP.md: the differences v(y) - v(y') over all neighbour patterns z
generate a subgroup of Z^(2k) with quotient Z^2 x Z_k, annihilated by the characters written there."""
from itertools import product
from math import gcd

def diag(M):                      # invariant factors of an integer matrix (Smith form)
    M = [r[:] for r in M if any(r)]; out = []
    while M:
        _, i, j = min((abs(v), i, j) for i, r in enumerate(M) for j, v in enumerate(r) if v)
        p = M[i][j]; clean = True
        for a in range(len(M)):
            if a != i and M[a][j]:
                q = M[a][j] // p; M[a] = [x - q * y for x, y in zip(M[a], M[i])]; clean &= not M[a][j]
        for b in range(len(M[0])):
            if b != j and M[i][b]:
                q = M[i][b] // p
                for r in M: r[b] -= q * r[j]
                clean &= not M[i][b]
        if not clean: continue
        bad = next((r for r in M if any(v % p for v in r)), None)
        if bad is not None:
            M[i] = [x + y for x, y in zip(M[i], bad)]; continue
        out.append(abs(p))
        M = [r[:j] + r[j+1:] for a, r in enumerate(M) if a != i]; M = [r for r in M if any(r)]
    return out

for k in range(2, 10):
    for deg in (1, 2):
        for s in (1, -1):
            def vec(y, z):
                v = [0] * (2 * k); v[y] += 1
                for a in z: v[k + s * (y - a) % k] += 1
                return v
            rows = {tuple(a - b for a, b in zip(vec(y, z), vec(0, z))) for z in product(range(k), repeat=deg) for y in range(1, k)}
            f = diag([list(r) for r in rows])
            assert len(f) == 2 * k - 2 and [x for x in f if x > 1] == [k], (k, deg, s, f)
            w = s * deg     # character: alpha(y) = -w*mu*y, beta(e) = mu*e, mu = 1/k
            assert all((sum(-w * y * r[y] for y in range(k)) + sum(e * r[k + e] for e in range(k))) % k == 0 for r in rows)
    print('k=%d: rank 2k-2, one torsion factor %d, degrees 1 and 2, both colours: ok' % (k, k))
