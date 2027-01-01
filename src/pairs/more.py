# sharper forms of the surviving column property, and the moves (up to n nodes)
import sys, common as c
nmax = int(sys.argv[1])
props = {
 "every b has a with a <= b":       lambda g, N: all(any(g[a] >> b & 1 for a in range(b+1)) for b in range(N)),
 "every b has a with a >= b":       lambda g, N: all(any(g[a] >> b & 1 for a in range(b, N)) for b in range(N)),
 "every b has a with a = b mod 2":  lambda g, N: all(any(g[a] >> b & 1 for a in range(b % 2, N, 2)) for b in range(N)),
 "every b has two or more a":       lambda g, N: all(sum(g[a] >> b & 1 for a in range(N)) >= 2 for b in range(N)),
 "some a works for every b":        lambda g, N: any(r == (1 << N) - 1 for r in g),
}
first = {k: [0, None] for k in props}
mindiag = []
above_bad = leaf_bad = 0
prev = {}
for n in range(2, nmax + 1):
    T = c.trees(n); G = c.grids(T); N = n; cur = dict(zip(T, G))
    md = min(sum(g[i] >> i & 1 for i in range(N)) for g in G); mindiag.append((n, md))
    for t, g in cur.items():
        for k, f in props.items():
            if not f(g, N):
                first[k][0] += 1
                if first[k][1] is None: first[k][1] = (n, c.name(t))
    # the two proved moves, checked as inclusions
    for t, g in prev.items():
        P = c.pairs(g); m = N - 2
        up = c.pairs(cur[(t,)]); above_bad += not {(m+2-a, b) for a, b in P} <= up
        lf = c.pairs(cur[tuple(sorted(t + ((),)))])
        want = set(P) | ({(m+2, m+2)} if any(a == b for a, b in P) else set())
        leaf_bad += not want <= lf
    prev = cur
for k, v in first.items(): print(f"{k:34s} failures {v[0]:6d} first {v[1]}")
print("fewest (b,b) over all rooted trees, by n:", mindiag)
print("inclusion failures: new root above", above_bad, " leaf at v", leaf_bad)
