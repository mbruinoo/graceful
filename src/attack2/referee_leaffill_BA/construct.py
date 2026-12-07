"""Referee BA: build the Step 2 / Step 3 blocks of leaffill Theorem F from own CP solutions.
CP(h,s) is solved in README's convention (permutation of 1..n, n=2h+1-s, c=n+1, sums =
[c-h,c+h] minus comb {c-s+1,c-s+3,...,c+s-1}) and then shifted to 0..n-1."""
import sys
sys.setrecursionlimit(100000)
def cp_target(h, s):
    n = 2*h+1-s; c = n+1
    comb = set(range(c-s+1, c+s, 2))
    T = [x for x in range(c-h, c+h+1) if x not in comb]
    assert len(T) == n
    return n, T
def solve_cp(h, s):
    """own solver: assign the target sums one at a time, most constrained first."""
    n, T = cp_target(h, s)
    dom = set(range(1, n+1)); img = set(range(1, n+1)); sig = {}
    def opts(t): return [i for i in dom if (t-i) in img]
    def rec(rem):
        if not rem: return True
        best = None
        for t in rem:
            o = opts(t)
            if best is None or len(o) < len(best[1]): best = (t, o)
            if len(o) <= 1: break
        t, o = best
        for i in o:
            dom.discard(i); img.discard(t-i); sig[i] = t-i
            if rec(rem - {t}): return True
            dom.add(i); img.add(t-i); del sig[i]
        return False
    assert rec(frozenset(T)), (h, s)
    sigma = [sig[i] for i in range(1, n+1)]
    assert sorted(i+1+sigma[i] for i in range(n)) == sorted(T)
    return sigma
def shifted(sigma):
    return [v-1 for v in sigma]
def explicit(j, odd):
    """own closed forms (shifted to 0..n-1). odd: CP(j,0), n=2j+1, sums [j,3j].
    even: CP(j+1,1), n=2j+2, sums [j,3j+2] minus {2j+1}.
    p(i) = 2j-2i for i<=j (sums 2j-i fill [j,2j]); for i>j, p(i) = 4j+1-2i (odd) or
    4j+3-2i (even), the odd values, sums filling [2j+1,3j] or [2j+2,3j+2]."""
    n = 2*j+1 if odd else 2*j+2
    return [2*j-2*i if i <= j else (4*j+1-2*i if odd else 4*j+3-2*i) for i in range(n)]
def check_block(m, a, b, legs, leaves):
    N = a+2*b
    lab = sorted([x for l in legs for x in l] + leaves)
    ln = sorted([f for f, s in legs] + [abs(f-s) for f, s in legs] + leaves)
    assert len(legs) == b and len(leaves) == a
    assert lab == list(range(m+1, m+N+1)) and ln == lab, (m, a, b)
    assert all(abs(f-s) < f for f, s in legs)
def build(m, b, extra, p):
    legs = [(2*m+2+i+p[i], m+1+i) for i in range(b)]
    j = (b-1)//2; a0 = m-j; top = m+a0+2*b
    used = {x for l in legs for x in l}
    leaves = [x for x in range(m+1, top+1) if x not in used] + list(range(top+1, top+1+extra))
    return legs, leaves, a0
M = int(sys.argv[1]); MS = int(sys.argv[2]); cnt = 0; cache = {}
for m in range(1, M+1):
    for j in range(0, m):
        for b, (h, s, target) in ((2*j+1, (j, 0, set(range(j, 3*j+1)))),
                                  (2*j+2, (j+1, 1, set(range(j, 3*j+3)) - {2*j+1}))):
            ps = [explicit(j, b % 2 == 1)]
            if h >= 1:
                n, T = cp_target(h, s)
                # README-convention check of the explicit form: sums over 1..n, unshifted
                q = [v+1 for v in ps[0]]
                assert sorted(q) == list(range(1, n+1)) and sorted(i+1+q[i] for i in range(n)) == sorted(T)
                if m <= MS:
                    if (h, s) not in cache: cache[(h, s)] = shifted(solve_cp(h, s))
                    ps.append(cache[(h, s)])
            elif b == 1: ps.append([0])
            for p in ps:
                assert sorted(p) == list(range(b))
                # the report's shifted sum set must equal the README's set shifted by -2
                assert sorted(i+p[i] for i in range(b)) == sorted(target), (m, j, b)
                for extra in range(3):
                    legs, leaves, a0 = build(m, b, extra, p)
                    check_block(m, a0+extra, b, legs, leaves); cnt += 1
print("blocks built and checked from the definition:", cnt, "for m <=", M)
# the optional formula in Step 2: p(i) = (j + i(j+1)) mod (2j+1)
bad = []
for j in range(0, 30):
    n = 2*j+1; p = [(j + i*(j+1)) % n for i in range(n)]
    if sorted(i+p[i] for i in range(n)) != list(range(j, 3*j+1)): bad.append(j)
print("report's formula fails for j in", bad[:10], "... (", len(bad), "of j<30 )")
# search affine forms p(i) = (al + be*i) mod n that work for all j<=40
good = []
for al_k in range(-3, 4):
    for be_k in range(-3, 4):
        for al_c in (0, 1):  # al = al_c*j + al_k, be = be_c ... keep it simple
            for be_c in (0, 1):
                ok = True
                for j in range(1, 41):
                    n = 2*j+1; al = al_c*j+al_k; be = be_c*j+be_k
                    p = [(al+be*i) % n for i in range(n)]
                    if sorted(p) != list(range(n)) or sorted(i+p[i] for i in range(n)) != list(range(j, 3*j+1)): ok = False; break
                if ok: good.append((al_c, al_k, be_c, be_k))
print("affine closed forms (alpha = a1*j+a0, beta = b1*j+b0) valid for 1<=j<=40:", good)
