# Referee JJ: checks of gadget2/REPORT.md constructions, built from the text alone.
import sys, itertools
from collections import Counter
from jj_lib import *

def partition_perm(lam):
    """Ferrers diagram lam (rows, nonincreasing) via Lemma 21.11 with all b_i = 0:
    columns sorted nondecreasing heights = conjugate reversed."""
    conj = [sum(1 for r in lam if r >= j) for j in range(1, lam[0] + 1)]
    c = sorted(conj); b = [0] * len(c)
    return skew_perm_beta(b, c, len(lam))

def thm1(a):
    lam = list(range(a + 1, 1, -1))            # (a+1, a, ..., 2)
    mu = list(range(a, 0, -1)) + [1]           # (a, ..., 1, 1)
    r1, r2 = partition_perm(lam), partition_perm(mu)
    assert len(r1) == len(r2) == 2 * a + 1
    return interleave(r1, r2)

def halve_up(O, perm_half):
    """halving remark: Q(O) = (U R_{2c}) ⊔ 2Q(O/2); perm_half realises 2Q(O/2)."""
    rs = concat(*[reversal(b) for b in O])     # b = 2c, R_{2c}
    assert len(rs) == len(perm_half)
    return interleave(rs, perm_half)

# --- F(p,q) constructions, section 3 ---
def F_trivial(p, q):
    if p == 0: return reversal(2 * q)
    if q == p: return shuffle_P(2 * p)
    if q == p + 1: return shuffle_P(2 * p + 1)
def F_mult3(p, q):
    if p == 2 * q: t, N = 2 * q, 6 * q + 1
    elif p == 2 * q - 1: t, N = 2 * q - 1, 3 * (2 * q - 1) + 2
    else: return None
    return [(3 * x) % N for x in range(1, N)]
def F_q1_even(k):        # p = 2k+2
    N = 4 * k + 6; r = {}
    def pair(u, v): r[u] = v; r[v] = u
    for i in range(1, k + 2): pair(1 + i, N + 1 - i)
    for x in range(k + 3, 3 * k + 4):
        r[x] = (k + 3) + (3 * k + 3) - x
    assert r[2 * k + 3] == 2 * k + 3
    pair(2 * k + 3, 1)
    pair(3 * k + 4, 3 * k + 5)
    return [r[x] for x in range(1, N + 1)]
def F_q1_odd(k):         # p = 2k+1, k >= 1
    N = 4 * k + 4; r = {}
    def put(x, v):
        assert x not in r, ("domain clash", k, x); r[x] = v
    put(1, 2 * k + 1)
    for x in range(2, k + 3): put(x, N + 2 - x)
    for x in range(k + 3, 2 * k + 2): put(x, N - x)
    for x in range(3 * k + 4, 4 * k + 4): put(x, N - x)
    for x in range(2 * k + 2, 3 * k + 2): put(x, N - 2 - x)
    put(3 * k + 2, 3 * k + 3); put(3 * k + 3, 3 * k + 2)
    put(N, 2 * k + 2)
    return [r.get(x, 0) for x in range(1, N + 1)]
def F_hole(q):           # p = 2q-2
    N = 6 * q - 4; r = {}
    for x in range(1, 2 * q - 1): r[x] = 2 * q - 1 - x
    for x in range(2 * q, N + 1): r[x] = 2 * q + N - x
    c = 4 * q - 2; assert r[c] == c
    r[2 * q - 1] = c; r[c] = 2 * q - 1
    return [r[x] for x in range(1, N + 1)]

def F_any(p, q):
    if p == 0 or q in (p, p + 1): return F_trivial(p, q), 'triv'
    if p in (2 * q, 2 * q - 1): return F_mult3(p, q), 'x3'
    if q == 1:
        if p % 2 == 0: return F_q1_even((p - 2) // 2), 'q1e'
        return F_q1_odd((p - 1) // 2), 'q1o'
    if p == 2 * q - 2: return F_hole(q), 'hole'
    return None, None

def check_F(p, q, perm):
    return jumps(perm) == sorted(F(p, q))

if __name__ == "__main__":
    LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 120
    # Theorem 1
    for a in range(1, LIM + 1):
        assert jumps(thm1(a)) == sorted(2 * v for v in Q([a, a + 1])), a
    print(f"Theorem 1: {{a,a+1}} for a=1..{LIM}: all permutations check")
    # remark: both staircases conjugate-check of Ferrers multisets
    # halving corollary
    n_half = 0
    for a in range(1, LIM + 1):
        perm = thm1(a); O = [a, a + 1]
        while 2 * O[1] <= 4 * LIM:
            O = [2 * O[0], 2 * O[1]]; perm = halve_up(O, perm)
            assert jumps(perm) == sorted(2 * v for v in Q(O)), O; n_half += 1
    print(f"halving: {n_half} pairs {{2^j a, 2^j(a+1)}} with entries <= {4*LIM}: all check")
    # each section-3 case separately, every parameter in range
    cnt = Counter()
    for q in range(1, LIM + 1):
        cnt['triv'] += check_F(0, q, F_trivial(0, q)) or 1/0
        if q >= 1: assert check_F(q, q, F_trivial(q, q)); cnt['triv'] += 1
        assert check_F(q - 1, q, F_trivial(q - 1, q)); cnt['triv'] += 1
        assert check_F(2 * q, q, F_mult3(2 * q, q)); cnt['x3a'] += 1
        assert check_F(2 * q - 1, q, F_mult3(2 * q - 1, q)); cnt['x3b'] += 1
        assert check_F(2 * q - 2, q, F_hole(q)), q; cnt['hole'] += 1
    for k in range(0, LIM):
        assert check_F(2 * k + 2, 1, F_q1_even(k)), k; cnt['q1e'] += 1
    for k in range(1, LIM):
        assert check_F(2 * k + 1, 1, F_q1_odd(k)), k; cnt['q1o'] += 1
    try:
        F_q1_odd(0); print("q1 odd k=0 built?!")
    except AssertionError as e:
        print("q=1,p=2k+1 formula at k=0 is not a map (expected; statement excludes k=0):", e)
    print("section 3 cases checked:", dict(cnt))
    # mult by 3 general t
    for t in range(1, 3 * LIM):
        assert jumps([(3 * x) % (3 * t + 1) for x in range(1, 3 * t + 1)]) == sorted([2 * v for v in P(t)] + R(t))
        assert jumps([(3 * x) % (3 * t + 2) for x in range(1, 3 * t + 2)]) == sorted([2 * v for v in P(t)] + R(t + 1))
    print(f"multiplication by 3, both moduli, t=1..{3*LIM-1}: check")
    # Lemma 3 identity and {1,b}; count pairs a<b<=60 built from proved formulas
    proved = {}
    def gadget_perm(a, b):
        if b == a + 1: return thm1(a)
        if (a - b) % 2 == 0:
            f1, _ = F_any(b // 2, (a + 1) // 2); f2, _ = F_any(a // 2, (b + 1) // 2)
            if f1 is not None and f2 is not None:
                return interleave(f1, f2)
        if a % 2 == 0 and b % 2 == 0:
            h = gadget_perm(a // 2, b // 2)
            if h is not None: return halve_up([a, b], h)
        return None
    for a in range(1, 200):
        for b in range(a + 1, 200):
            if (a - b) % 2 == 0:
                assert Counter(Q([a, b])) == Counter(F(b // 2, (a + 1) // 2)) + Counter(F(a // 2, (b + 1) // 2))
                assert len(F(b // 2, (a + 1) // 2)) == len(F(a // 2, (b + 1) // 2))
    print("Lemma 3 multiset identity and equal sizes: all same-parity a<b<200")
    for b in range(3, 2 * LIM, 2):
        assert jumps(gadget_perm(1, b)) == sorted(2 * v for v in Q([1, b])), b
    print(f"{{1,b}} odd b=3..{2*LIM-1}: gadget permutations check")
    n = Counter()
    for a in range(1, 61):
        for b in range(a + 1, 61):
            g = gadget_perm(a, b)
            if g is not None:
                assert jumps(g) == sorted(2 * v for v in Q([a, b])); n['all'] += 1
    print("pairs a<b<=60 built from proved formulas:", n['all'], "(report says 164)")
