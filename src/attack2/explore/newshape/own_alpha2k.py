"""Does the spider with k legs of length 2 have an alpha-labelling? Brute force, k = 3..5.
alpha: graceful and some lam with min(f(u),f(v)) <= lam < max(f(u),f(v)) on every edge."""
import itertools, sys
for k in (3, 4, 5):
    n = 2*k; found = False
    # centre c, middles a_i, tips b_i. bipartition: {c, tips} vs {middles}
    for c in range(n+1):
        rest = [x for x in range(n+1) if x != c]
        def rec(i, used, lens, pairs):
            global found
            if found: return
            if i == k:
                lo = max(min(e) for e in pairs); hi = min(max(e) for e in pairs)
                if lo < hi: found = True
                return
            for a in rest:
                if a in used or abs(a-c) in lens: continue
                if i and a < last[i-1]: continue
                for b in rest:
                    if b in used or b == a: continue
                    d1, d2 = abs(a-c), abs(a-b)
                    if d2 in lens or d1 == d2: continue
                    last[i] = a
                    rec(i+1, used | {a, b}, lens | {d1, d2}, pairs + [(a, c), (a, b)])
        last = [0]*k
        rec(0, frozenset([c]), frozenset(), [])
    print("k =", k, "alpha-labelling exists:", found)
