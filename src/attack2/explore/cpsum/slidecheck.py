import sys
from slide import params, choices, build
from template import ok
N = int(sys.argv[1])
bad = tot = 0
for q in range(2, N):
    for n in range(2*q-1, N+1):
        for u, t in choices(q):
            s = build(n, q, u, t)
            if s is None: continue
            tot += 1
            if not ok(s, n, q): bad += 1; print("FAIL", n, q, u, t)
print("all combos with m>=0 checked:", tot, "failures:", bad)
# smallest n from which every n is covered, per q
for q in range(2, 40):
    Q, e, r, p = params(q)
    cov = [n for n in range(2*q-1, 12*q) if any(build(n, q, u, t) is not None for u, t in choices(q))]
    miss = [n for n in range(2*q-1, 12*q) if n not in cov]
    print(q, "p", p, "first covered", cov[0] if cov else None, "last missed", max(miss) if miss else None, "#missed", len(miss), "ratio lastmiss/q %.2f" % (max(miss)/q if miss else 0))
