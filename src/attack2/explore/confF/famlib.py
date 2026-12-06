# Parse enumerated types, solve exactly, evaluate lengths, build permutations.
from fractions import Fraction as Fr
from Ftypes import nullspace_affine
from fold import unfold, check_F
import itertools

def parse(line):
    parts = line.split("|")
    a = parts[0].split(); K = int(a[1]); tgt = tuple(int(x) for x in a[2:2+K])
    kinds = tuple(int(x) for x in parts[1].split())
    odd = tuple(int(x) for x in parts[2].split()[1:])
    even = tuple(int(x) for x in parts[3].split()[1:])
    return (K, tgt, kinds, odd, even)

def eqs(T):
    K, tgt, kinds, odd, even = T
    nv = K+3
    def vec(): return [Fr(0)]*nv
    rows = []
    for i in range(K):
        U = vec(); U[-1] = Fr(1)
        for j in range(i): U[j] += 1
        Wv = vec(); Wv[-1] = Fr(1)
        for j in tgt[:tgt.index(i)]: Wv[j] += 1
        if kinds[i] == 0: r = [a-b for a, b in zip(Wv, U)]
        elif kinds[i] == 1: r = [b-a for a, b in zip(Wv, U)]
        else:
            r = vec(); r[K] += 2; r[K+1] += 2; r[-1] += 1
            r = [x-a-b for x, a, b in zip(r, U, Wv)]; r[i] -= 1; r[-1] += 1
        lst = odd if i in odd else even
        r[-1] -= 1 if i in odd else 2
        for j in lst[:lst.index(i)]: r[j] -= 2
        r[i] -= 1; r[-1] += 1
        rows.append(r)
    v = vec()
    for j in odd: v[j] += 1
    v[K+1] -= 1; rows.append(v)
    v = vec()
    for j in even: v[j] += 1
    v[K] -= 1; rows.append(v)
    return rows

def solve_type(T):
    """Express l_i as affine in (p, q, extra free l's). Order unknowns p,q first as free."""
    K = T[0]
    rows = eqs(T)
    # reorder columns: put p,q last among unknowns so they become free; l's pivot first
    sol = nullspace_affine(rows, K+3)
    return sol

def lengths(T, p, q, sol=None):
    """Return list of integer lengths >=1 for (p,q), searching extra free vars; or None."""
    K = T[0]
    part, basis, free = sol if sol else solve_type(T)
    extra = [f for f in free if f < K]
    fixed = {K: p, K+1: q}
    rng = range(1, p+q+1)
    for ev in itertools.product(rng, repeat=len(extra)):
        vals = dict(fixed); vals.update(zip(extra, ev))
        L = []
        ok = True
        for i in range(K):
            x = part[i] + sum(b[i]*vals[f] for b, f in zip(basis, free))
            if x.denominator != 1 or x < 1: ok = False; break
            L.append(int(x))
        if ok: return L
    return None

def build(T, L, p, q):
    K, tgt, kinds, odd, even = T
    n = p+q
    u = [1+sum(L[:i]) for i in range(K)]
    w = [0]*K; pos = 1
    for i in tgt: w[i] = pos; pos += L[i]
    tau = [0]*n; typ = ['']*n
    for i in range(K):
        for t in range(L[i]):
            x = u[i]+t
            if kinds[i] == 2: tau[x-1] = w[i]+t; typ[x-1] = 'A'
            else: tau[x-1] = w[i]+L[i]-1-t; typ[x-1] = 'D'
    return tau, typ
