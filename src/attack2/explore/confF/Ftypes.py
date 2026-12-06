# Combinatorial type of a folded design (interval exchange with D/A blocks and value chunks),
# and the affine family of (lengths, p, q) realising the same type.
import sys, json, itertools
from fractions import Fraction as Fr
from fold import solve, blocks, unfold, check_F

def type_of(tau, typ, p, q):
    B = blocks(tau, typ); n = p+q; W = 2*n+1
    K = len(B)
    tgt_order = sorted(range(K), key=lambda i: min(B[i][2], B[i][3]))
    info = []
    for i, (a, b, ta, tb, k) in enumerate(B):
        vals = [abs(tau[x-1]-x) if k == 'D' else W-(tau[x-1]+x) for x in range(a, b+1)]
        par = vals[0] % 2
        sign = 0
        if k == 'D': sign = 1 if tau[a-1] > a else -1
        info.append((k, par, sign, min(vals)))
    # chunk order within parity
    odd = sorted([i for i in range(K) if info[i][1] == 1], key=lambda i: info[i][3])
    even = sorted([i for i in range(K) if info[i][1] == 0], key=lambda i: info[i][3])
    # length-1 blocks: record type as given
    return (K, tuple(tgt_order), tuple((k, s) for k, par, s, _ in info), tuple(odd), tuple(even))

def equations(T):
    """Rows over unknowns (l_1..l_K, p, q, 1)."""
    K, tgt, kinds, odd, even = T
    nv = K+3
    def vec(): return [Fr(0)]*nv
    rows = []
    # u_i = 1 + sum_{j<i} l_j ; w_i = 1 + sum_{j before i in tgt} l_j
    def u(i):
        v = vec(); v[-1] = Fr(1)
        for j in range(i): v[j] += 1
        return v
    def w(i):
        v = vec(); v[-1] = Fr(1)
        for j in tgt[:tgt.index(i)]: v[j] += 1
        return v
    def chunk_centre(i):
        lst = odd if i in odd else even
        v = vec(); v[-1] = Fr(1 if i in odd else 2)
        for j in lst[:lst.index(i)]: v[j] += 2
        v[i] += 1; v[-1] -= 1          # s + l - 1
        return v
    for i in range(K):
        k, s = kinds[i]; c = chunk_centre(i); U = u(i); Wv = w(i)
        if k == 'D':
            lhs = [s*(a-b) for a, b in zip(Wv, U)]
        else:
            lhs = vec(); lhs[K] += 2; lhs[K+1] += 2; lhs[-1] += 1   # W = 2p+2q+1
            for t in range(nv): lhs[t] -= U[t] + Wv[t]
            lhs[i] -= 1; lhs[-1] += 1
        rows.append([a-b for a, b in zip(lhs, c)])
    v = vec()
    for j in odd: v[j] += 1
    v[K+1] -= 1; rows.append(v)
    v = vec()
    for j in even: v[j] += 1
    v[K] -= 1; rows.append(v)
    return rows

def nullspace_affine(rows, nv):
    """Solve rows * (x,1) = 0. Return (particular, basis) over the first nv-1 unknowns, or None."""
    A = [r[:] for r in rows]; m = nv-1
    piv = []; r = 0
    for c in range(m):
        pr = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if pr is None: continue
        A[r], A[pr] = A[pr], A[r]
        pv = A[r][c]; A[r] = [x/pv for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0:
                f = A[i][c]; A[i] = [a-f*b for a, b in zip(A[i], A[r])]
        piv.append(c); r += 1
    for i in range(r, len(A)):
        if A[i][-1] != 0: return None
    free = [c for c in range(m) if c not in piv]
    part = [Fr(0)]*m
    for i, c in enumerate(piv): part[c] = -A[i][-1]
    basis = []
    for f in free:
        b = [Fr(0)]*m; b[f] = Fr(1)
        for i, c in enumerate(piv): b[c] = -A[i][f]
        basis.append(b)
    return part, basis, free

if __name__ == "__main__":
    pass
