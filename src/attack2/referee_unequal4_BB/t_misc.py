from itertools import combinations_with_replacement as cwr, permutations
from collections import Counter
from dm import is_dm
from cons import *
# U.4: even multiset DM  <=> halves split into two DMs of sizes ceil/floor
def dm_small(vals):
    return is_dm(list(vals))
cache = {}
def DMc(v):
    v = tuple(sorted(v))
    if v not in cache: cache[v] = is_dm(list(v))
    return cache[v]
from itertools import combinations
bad = 0; n = 0
for D in range(1, 9):
    for hv in cwr(range(-(D - 1) // 2 - 1, (D - 1) // 2 + 2), D):
        hv = list(hv); lhs = DMc([2 * h for h in hv]); n += 1
        # exists sub-multiset Y1 of size ceil(D/2) with Y1 and rest both DM
        rhs = False
        idx = range(D); seen = set()
        for sub in combinations(idx, (D + 1) // 2):
            Y1 = tuple(sorted(hv[i] for i in sub))
            if Y1 in seen: continue
            seen.add(Y1)
            rest = list(hv)
            for y in Y1: rest.remove(y)
            if DMc(Y1) and DMc(rest): rhs = True; break
        if lhs != rhs: bad += 1; print("U4 mismatch", hv, lhs, rhs)
print("U.4 equivalence tested on", n, "half-shift multisets D<=8; mismatches", bad)
# U.5 vectors satisfy c-2 >= |O| (so lie in U.6 with Ow=O)
cnt = 0
for J in (5, 7, 9, 11):
    for sz in cwr(range(7 if J < 9 else 5, 1, -1), J):
        sz = list(sz)
        if build_U5(J, sz) is None: continue
        k, c, p = u6_data(J, sz); pp = p + [2]
        O = [a for a in range(1, k + 1) if (pp[a - 1] - pp[a]) % 2]
        assert len(O) <= c - 2, (sz); cnt += 1
print("U.5 vectors with c-2>=|O|:", cnt)
# example (4,4,3,3,2)
assert is_dm([1, 1, -2]) and is_dm([-1, -1, 2])
print("(4,4,3,3,2) U6 build:", build_U6(5, [4, 4, 3, 3, 2]))
# pieces are DMs
for a in range(1, 40):
    P = piece_P(a); assert sorted(x[1] for x in P) == list(range(1, 2 * a + 1)) == sorted(x[2] for x in P) and all(pi - sg == h for h, sg, pi in P)
for n in range(1, 40):
    R = piece_R(n); assert sorted(x[1] for x in R) == list(range(1, n + 1)) == sorted(x[2] for x in R) and all(pi - sg == h for h, sg, pi in R)
    assert sorted([h for h, _, _ in piece_R(n + 1)] + [h for h, _, _ in piece_R(n)]) == list(range(-n, n + 1))
for a in range(2, 60):
    rho = Q_perm(a); assert sorted(rho.values()) == list(range(1, 2 * a + 1))
    S = skeleton_shift_set(2 * a + 6)  # big enough
    assert sorted(rho[x] - x for x in rho) == sorted(t for t in S if abs(t) <= 2 * a - 1), a
print("pieces P_a, R_n, Q_a verified as permutations with the stated displacement multisets")
