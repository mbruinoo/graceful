import sys, itertools, time
from itertools import combinations_with_replacement as cwr, permutations
from collections import Counter
from dm import is_dm
from cons import *
def exact_cover(J, sz, cache):
    k = (J - 1) // 2
    seen = set()
    for perm in set(permutations(sz)):
        d = tuple(v - 2 for v in perm)           # d[j] for half-shift j-k
        if d[::-1] in seen: continue            # reflection symmetry
        seen.add(d)
        if sum(dj * (j - k) for j, dj in enumerate(d)) != 0: continue
        if d in cache: r = cache[d]
        else:
            vals = []
            for j, dj in enumerate(d): vals += [2 * (j - k)] * dj
            N = len(vals)
            r = is_dm(vals) if N <= 2 or True else False
            cache[d] = r
        if r: return True
    return False
for J, H in [(5, 8), (7, 5), (9, 4), (11, 3)]:
    t0 = time.time(); cache = {}
    n = 0; deal = 0; one = 0; onecov = 0; u5 = 0; u6w = 0; u6 = 0
    notcov = []
    for sz in cwr(range(H, 1, -1), J):
        sz = list(sz); n += 1
        c = Counter(sz); odd = [v for v in c if c[v] % 2]
        cov = exact_cover(J, sz, cache)
        deal += cov
        if build_U5(J, sz) is not None: u5 += 1
        if len(odd) == 1:
            one += 1; onecov += cov
            d = u6_data(J, sz)
            k, cc, p = d; pp = p + [2]
            O = [a for a in range(1, k + 1) if (pp[a - 1] - pp[a]) % 2]
            if len(O) <= cc - 2: u6w += 1
            if find_split(p, cc) is not None: u6 += 1
            if not cov: notcov.append(tuple(sz))
    # alpha / beta
    def alpha(sz): return set(sz) <= {2, 3} and sz.count(3) > 0 and sz.count(3) % 2 == 0
    def beta(sz):
        s = sorted(sz, reverse=True); return s[0] == s[1] >= 3 and s[0] % 2 == 1 and all(x == 2 for x in s[2:])
    ab = [s for s in cwr(range(H, 1, -1), J) if (alpha(list(s)) or beta(list(s))) and len(set(v for v in s if s.count(v) % 2)) == 1 and sum(1 for v in set(s) if s.count(v) % 2) == 1]
    print("J", J, "H", H, "vectors", n, "U5", u5, "U6(Ow=O)", u6w, "U6 full", u6, "Deal exact", deal, "1odd", one, "of those covered", onecov,
          "| 1-odd not covered == alpha/beta:", sorted(notcov) == sorted(ab), len(notcov), len(ab), "%.0fs" % (time.time() - t0), flush=True)
    # alpha/beta never deal-covered (all, not only 1-odd)
    for s in cwr(range(H, 1, -1), J):
        if alpha(list(s)) or beta(list(s)):
            assert not exact_cover(J, list(s), cache), s
    print("  alpha/beta vectors all uncovered by the Deal Lemma with the 22.8 core: OK", flush=True)
