# gadget2.py -- explicit constructions for gadgets {a,b}, built from formulas and verified.
#
# A jump multiset (JM) of size D is {rho(x)-x : x in [1,D]} for a permutation rho of [1,D].
# Q(O) = union of P_b = {+-1..+-b}, b in O.  O is a gadget if 2Q(O) is a JM; by the parity split
# this is the same as Q(O) = Y1 + Y2 with Y1, Y2 JMs of size |Q(O)|/2, and the permutation for
# 2Q(O) is the interleaving rho(2i-1) = 2 rho1(i) - 1, rho(2i) = 2 rho2(i).
#
# Usage: python3 gadget2.py N     (builds and checks everything with entries <= N; prints coverage)
import sys
from collections import Counter

# ---------- basic permutations (lists, rho[i-1] = image of i) ----------
def jumps(rho): return Counter(r - i - 1 for i, r in enumerate(rho))
def is_perm(rho): return sorted(rho) == list(range(1, len(rho) + 1))
def concat(*rs):                       # union of JMs: blocks side by side
    out, off = [], 0
    for r in rs:
        out += [x + off for x in r]; off += len(r)
    return out
def interleave(r1, r2):                # 2*Y1 u 2*Y2  (|Y1| = |Y2|)
    assert len(r1) == len(r2)
    out = []
    for a, b in zip(r1, r2): out += [2*a - 1, 2*b]
    return out
def reversal(n): return list(range(n, 0, -1))                     # R_n
def shuffle(b): return [2*x if x <= b else 2*x - 2*b - 1 for x in range(1, 2*b + 1)]  # P_b
def times3(t, extra):                  # x -> 3x mod (3t+1+extra) on [1, 3t+extra]
    N = 3*t + 1 + extra
    return [3*x % N for x in range(1, N)]

# ---------- Lemma 21.11 (skew shapes) and the Ferrers case ----------
def skew(b, c):
    alpha = len(b); beta = c[-1] if c else 0
    rho = {}
    for i in range(alpha):
        rho[i + 1 + b[i]] = i + 1 + c[i]
    for y in range(beta):
        rho[y + 1 + sum(1 for x in b if x <= y)] = y + 1 + sum(1 for x in c if x <= y)
    return [rho[k] for k in range(1, alpha + beta + 1)]
def conj(parts):
    parts = sorted(parts, reverse=True)
    return [sum(1 for x in parts if x > i) for i in range(parts[0])] if parts else []
def ferrers(lam):                      # JM  lam' u (-lam)
    cols = sorted(conj(lam))
    return skew([0]*len(cols), cols)

# ---------- Theorem 1: {a, a+1} ----------
def T_consecutive(a):
    lam = list(range(a + 1, 1, -1))            # (a+1, a, ..., 2)
    mu = list(range(a, 0, -1)) + [1]           # (a, ..., 1, 1)
    return interleave(ferrers(lam), ferrers(mu))

# ---------- the two-parity sets F(p,q) = 2P_p u R_{2q} ----------
def F_target(p, q):
    return Counter([2*s*v for v in range(1, p+1) for s in (1, -1)] + [s*(2*v-1) for v in range(1, q+1) for s in (1, -1)])
def pairs_to_perm(N, pairs):
    rho = [0]*N
    for x, y in pairs: rho[x-1] = y; rho[y-1] = x
    return rho
def F_q1_even(p):                      # p = 2k+2 >= 2: frame + hole
    k = (p - 2)//2; N = 2*p + 2; pairs = []
    for i in range(1, k + 2): pairs.append((1 + i, N + 1 - i))          # frame
    s = k + 3                                                            # R_{2k+1} on [s, s+2k]
    for i in range(k): pairs.append((s + i, s + 2*k - i))
    hole = s + k; pairs.append((1, hole))
    pairs.append((3*k + 4, 3*k + 5))                                     # R_2
    return pairs_to_perm(N, pairs)
def F_q1_odd(p):                       # p = 2k+1, k >= 1: seven reversed blocks
    k = (p - 1)//2; N = 4*k + 4; rho = {}
    rho[1] = 2*k + 1
    for x in range(2, k + 3): rho[x] = N + 2 - x
    for x in range(k + 3, 2*k + 2): rho[x] = N - x
    for x in range(2*k + 2, 3*k + 2): rho[x] = N - 2 - x
    rho[3*k + 2] = 3*k + 3; rho[3*k + 3] = 3*k + 2
    for x in range(3*k + 4, 4*k + 4): rho[x] = N - x
    rho[N] = 2*k + 2
    return [rho[x] for x in range(1, N + 1)]
def F_hole_chain(q):                   # p = 2q-2: R_{2q-2}, a point, R_{4q-3} whose centre is paired with it
    p = 2*q - 2; N = 2*(p + q); pairs = []
    for i in range(q - 1): pairs.append((1 + i, 2*q - 2 - i))
    x = 2*q - 1; s = 2*q; L = 4*q - 3
    for i in range((L - 1)//2): pairs.append((s + i, s + L - 1 - i))
    pairs.append((x, s + (L - 1)//2))
    return pairs_to_perm(N, pairs)
def F_build(p, q):
    """explicit realisation of F(p,q) when one of the proved families applies, else None"""
    if q < 1: return None
    if p == 0: return reversal(2*q)
    if q == p: return shuffle(2*p)
    if q == p + 1: return shuffle(2*p + 1)
    if p == 2*q: return times3(2*q, 0)
    if p == 2*q - 1: return times3(2*q - 1, 1)
    if q == 1: return F_q1_even(p) if p % 2 == 0 else F_q1_odd(p)
    if p == 2*q - 2: return F_hole_chain(q)
    return None

# ---------- gadgets {a, b} ----------
def Q2(O): return Counter(2*s*v for b in O for v in range(1, b+1) for s in (1, -1))
_memo = {}
def T_build(a, b):
    """(rho, route) for the gadget {a,b}, a<b, or None"""
    if (a, b) in _memo: return _memo[a, b]
    res = None
    if b == a + 1: res = (T_consecutive(a), "consecutive")
    elif a % 2 == 0 and b % 2 == 0:
        sub = T_build(a//2, b//2)
        if sub:   # halving: Q(a,b) = (R_a u R_b) + 2Q(a/2,b/2)
            res = (interleave(concat(reversal(a), reversal(b)), sub[0]), "halve(" + sub[1] + ")")
    if res is None and a % 2 == b % 2:
        r1 = F_build(b//2, (a + 1)//2); r2 = F_build(a//2, (b + 1)//2)
        if r1 and r2: res = (interleave(r1, r2), "F-split")
    _memo[a, b] = res
    return res

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    bad = 0
    # F families
    nF = 0
    for p in range(0, 2*N + 1):
        for q in range(1, 2*N + 1):
            r = F_build(p, q)
            if r is None: continue
            nF += 1
            if not (is_perm(r) and jumps(r) == F_target(p, q)): bad += 1; print("BAD F", p, q)
    print("F(p,q) built and checked: %d (p, q <= %d)" % (nF, 2*N))
    # Ferrers halves directly
    for a in range(1, N):
        r = T_consecutive(a)
        if not (is_perm(r) and jumps(r) == Q2((a, a+1))): bad += 1; print("BAD consecutive", a)
    routes = Counter(); missing = []
    for a in range(1, N):
        for b in range(a + 1, N + 1):
            t = T_build(a, b)
            if t is None: missing.append((a, b)); continue
            rho, route = t
            if not (is_perm(rho) and jumps(rho) == Q2((a, b))): bad += 1; print("BAD T", a, b, route)
            routes[route.split("(")[0] if not route.startswith("halve") else "halve"] += 1
    tot = N*(N-1)//2
    print("pairs a<b<=%d: %d; built %d (%s); not covered %d" % (N, tot, tot - len(missing), dict(routes), len(missing)))
    print("failures:", bad)
