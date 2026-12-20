"""Search for a simple quantity constant (mod k) on all single-peel-reducible lines of each size,
i.e. a candidate obstruction to reducibility. Features are sums over brackets (a,b) of monomials a^i b^j
(i+j<=3), sums over leaves / degree-2 vertices of slot^i, combined linearly mod k (k=2,3) with an m-dependent constant.
Linear algebra: Q(line) - Q0(m) = 0 for every reducible line; report the dimension of solutions that are NOT
also constant on all lines (those would be trivial)."""
import sys, itertools
import numpy as np
from lines import lines, single_peels, remove, degrees
M = int(sys.argv[1])
def reducible_sets(M):
    R = {2: {((0,1),)}}; ALL = {2: [((0,1),)]}
    for m in range(3, M+1):
        Lm = lines(m); ALL[m] = Lm; R[m] = set()
        for br in Lm:
            for x in single_peels(br, m):
                nb = tuple(sorted(remove(br, m, [x]), key=lambda t: t[1]-t[0]))
                if nb in R[m-1]: R[m].add(br); break
    return R, ALL
R, ALL = reducible_sets(M)
for m in range(3, M+1): print(m, "lines", len(ALL[m]), "single-reducible", len(R[m]))
mons = [(i,j) for i in range(4) for j in range(4) if i+j <= 3]
def feats(br, m):
    f = [sum(a**i * b**j for a,b in br) for i,j in mons]
    deg = degrees(br, m)
    for dg in (1,2):
        f += [sum(x**i for x in range(m) if deg[x]==dg) for i in range(3)]
    f += [sum(1 for x in range(m) if deg[x]==dg) for dg in (1,2,3)]
    return f
def rank_mod(A, p):
    A = A.copy() % p; r = 0; rows, cols = A.shape
    for c in range(cols):
        piv = next((i for i in range(r, rows) if A[i,c] % p), None)
        if piv is None: continue
        A[[r,piv]] = A[[piv,r]]; inv = pow(int(A[r,c]), -1, p); A[r] = (A[r]*inv) % p
        for i in range(rows):
            if i != r and A[i,c]: A[i] = (A[i] - A[i,c]*A[r]) % p
        r += 1
    return r
for p in (2, 3):
    for m in range(5, M+1):
        # Q constant on reducible lines of size m: differences of feature vectors span; solutions = nullspace
        Fr = np.array([feats(br, m) for br in R[m]], dtype=np.int64)
        Fa = np.array([feats(br, m) for br in ALL[m]], dtype=np.int64)
        Dr = (Fr - Fr[0]) % p; Da = (Fa - Fa[0]) % p
        nr = Fr.shape[1] - rank_mod(Dr, p); na = Fa.shape[1] - rank_mod(Da, p)
        print("mod", p, "m", m, "invariants on reducible lines", nr, "of which trivial (constant on all lines)", na)
