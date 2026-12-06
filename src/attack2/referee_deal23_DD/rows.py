import random
from deal import *
def rev(N): return [N+1-x for x in range(1, N+1)]                  # R_N
def sandwich(rho):                                                  # Y -> Y + {+-v}, v=len+1
    n = len(rho); v = n+1
    return [v+1] + [r+1 for r in rho] + [1]
def Y(N):                                                           # even N>=4
    r = [2, 4, 3, 1]
    while len(r) < N: r = sandwich(r)
    assert len(r) == N
    return r
QUAD = [3, 4, 1, 2]
def jumps(rho): return sorted(r-x for x, r in zip(range(1, len(rho)+1), rho))
def window(radius, full):
    """Lemma 21.4 as stated; returns rho (list) with jumps = [-r,r] (full) or [-r,r]\\{0}"""
    r = radius
    if full:
        k = 2*r+1; rho = [None]*k
        for t in range(-r, r+1):
            s, pi = (t+1, 2*t+1) if t >= 0 else (t+2*r+2, 2*t+2*r+2)
            rho[s-1] = pi
    else:
        k = 2*r; rho = [None]*k
        for t in list(range(-r, 0))+list(range(1, r+1)):
            s, pi = (t, 2*t) if t > 0 else (t+2*r+1, 2*t+2*r+1)
            rho[s-1] = pi
    assert None not in rho and sorted(rho) == list(range(1, k+1)), (radius, full, rho)
    return rho
def sizes_info(sizes):
    vs = sorted(set(sizes), reverse=True)
    n = [sizes.count(v) for v in vs]
    N = []; s = 0
    for x in n: s += x; N.append(s)
    return vs, n, N
def apply_rows(base, p, c, rows, check_each=False):
    """rows: list of rho lists; inserted one after another at seam (p,c)"""
    st = base
    hs = hubshifts(st, c)
    for rho in rows:
        st = insert_row(st, p, c, rho, hs)
        if check_each:
            r = check(st)
            assert r is None, r
    return st
# ---------- Theorem F -------------
def thmF_rows(J, sizes):
    """returns (rows, case) or None if hypotheses (a),(b),(c) fail. J=2k, k odd>=5, sizes>=2"""
    k = J//2
    vs, n, N = sizes_info(sizes); r = len(vs)
    Ns = N[:r-1]
    ca = all(x % 2 == 1 and x <= k for x in Ns)
    cb = all(x == 1 or (x % 2 == 0 and 4 <= x <= k-1) for x in Ns)
    cc = (r >= 2 and N[0] == 2 and (vs[0]-vs[1]) % 2 == 0 and all(x % 2 == 1 and 3 <= x <= k for x in Ns[1:]))
    rows = []
    def chain(Nj, case):
        if case == 'a': return rev(Nj)
        if Nj == 1: return [1]
        return Y(Nj)
    if ca or cb:
        case = 'a' if ca else 'b'
        for j in range(r-1):
            for _ in range(vs[j]-vs[j+1]): rows.append(chain(Ns[j], case))
        return rows, case
    if cc:
        for j in range(r-1):
            if j == 0: rows += [QUAD]*((vs[0]-vs[1])//2)
            else: rows += [rev(Ns[j])]*(vs[j]-vs[j+1])
        return rows, 'c'
    return None
def thmF(J, sizes, check_each=False):
    base = base_(J, min(sizes))
    p, c = 2*J, J
    res = thmF_rows(J, sizes)
    if res is None: return None
    rows, case = res
    st = apply_rows(base, p, c, rows, check_each)
    return st, case
from bases import base as base_
# ---------- Theorem G -------------
def thmG_rows(J, sizes):
    k = (J-1)//2
    vs, n, N = sizes_info(sizes); r = len(vs)
    if vs[-1] != 1: return None
    Ns = N[:r-1]
    # no even N_j follows an odd one
    for a, b in zip(Ns, Ns[1:]):
        if a % 2 == 1 and b % 2 == 0: return None
    if Ns and Ns[-1] > J-4: return None
    rows = []
    for j in range(r-1):
        Nj = Ns[j]
        w = window((Nj-1)//2, True) if Nj % 2 == 1 else window(Nj//2, False)
        rows += [w]*(vs[j]-vs[j+1])
    return rows
def thmG(J, sizes, check_each=False):
    rows = thmG_rows(J, sizes)
    if rows is None: return None
    base = base_(J, 1)
    return apply_rows(base, 2*J-1, J, rows, check_each)
