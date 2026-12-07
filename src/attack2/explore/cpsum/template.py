"""Translation templates.  A solution made of k translation pieces (interval -> interval, shift d)
is described by its template: the order of the pieces in the domain, in the image, and in the
sum line (which band each piece's sums lie in, and in what order).  Given a template, the piece
lengths solve a linear system in (n, Q); here we solve it per (n,q) with CP-SAT (lengths >= 0)."""
import sys, re
from ortools.sat.python import cp_model
from mind import target

def bands(n, q):
    Q, e = q // 2, q % 2
    lo = 2*Q + 1 + 2*e                     # first low odd
    return {'L': (lo, Q), 'E': (2*Q + 2, n - 2*Q), 'H': (2*n + 2 - (lo + 2*Q - 2), Q)}

def template_of(sig, n, q):
    P = []; i = 1
    while i <= n:
        d = sig[i]-i; j = i
        while j+1 <= n and sig[j+1]-(j+1) == d: j += 1
        P.append((i, j-i+1, d)); i = j+1
    k = len(P)
    img = sorted(range(k), key=lambda t: P[t][0] + P[t][2])
    B = bands(n, q); band = {}
    for t, (a, l, d) in enumerate(P):
        s = 2*a + d
        for nm, (st, ln) in B.items():
            if st <= s <= st + 2*ln - 2 and (s - st) % 2 == 0: band[t] = nm
    order = {nm: sorted([t for t in range(k) if band[t] == nm], key=lambda t: 2*P[t][0]+P[t][2]) for nm in 'LEH'}
    return (k, tuple(img), tuple(order['L']), tuple(order['E']), tuple(order['H']))

def apply(tpl, n, q, minlen=0):
    """lengths for template at (n,q) via CP-SAT, or None."""
    k, img, oL, oE, oH = tpl
    B = bands(n, q)
    M = cp_model.CpModel()
    l = [M.NewIntVar(minlen, n, "") for _ in range(k)]
    M.Add(sum(l) == n)
    D = [1 + sum(l[:t]) for t in range(k)]
    I = [None]*k
    for pos, t in enumerate(img): I[t] = 1 + sum(l[u] for u in img[:pos])
    for nm, od in (('L', oL), ('E', oE), ('H', oH)):
        st, ln = B[nm]
        cur = st
        for t in od:
            M.Add(D[t] + I[t] == cur); cur = cur + 2*l[t]
        M.Add(cur == st + 2*ln)
    S = cp_model.CpSolver(); S.parameters.num_workers = 1; S.parameters.max_time_in_seconds = 5
    if S.Solve(M) not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    L = [S.Value(x) for x in l]
    sig = {}
    Ds = [1 + sum(L[:t]) for t in range(k)]
    Is = [0]*k
    for pos, t in enumerate(img): Is[t] = 1 + sum(L[u] for u in img[:pos])
    for t in range(k):
        for u in range(L[t]): sig[Ds[t]+u] = Is[t]+u
    return sig

def ok(sig, n, q):
    T = target(n, q)
    return sorted(sig) == list(range(1, n+1)) and sorted(sig.values()) == list(range(1, n+1)) and sorted(i+s for i, s in sig.items()) == sorted(T)

def parse(line):
    f = line.split(); n, q = int(f[0]), int(f[1]); sig = {}
    for tok in f[4:]:
        m = re.match(r"\[(\d+),(\d+)\]([+-]\d+)", tok); a, b, d = int(m[1]), int(m[2]), int(m[3])
        for i in range(a, b+1): sig[i] = i + d
    return n, q, sig
