"""Statement B: direct count and the 7-term formula on all trees of 6..nmax nodes; each inequality."""
import sys, math, subprocess
from trees import trees, adj
exe, lo, nmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
for n in range(lo, nmax + 1):
    T = trees(n)
    inp = "".join("%d 3 7 %s\n" % (n, " ".join("%d %d" % e for e in t)) for t in T)
    d = [int(x) for x in subprocess.run([exe], input=inp, capture_output=True, text=True).stdout.split()]
    # direct count is L/(n-6)!, so L/(n-4)! = count/((n-4)(n-5))
    q = (n - 4) * (n - 5)
    path = (8 * (n - 3) - 4)
    fail = {}
    low, second, atpath, tau1 = None, None, 0, 0
    for t, x in zip(T, d):
        a = adj(n, t); deg = [len(v) for v in a]
        dist2 = [[w for u in a[z] for w in a[u] if w != z] for z in range(n)]
        tz = [len(v) for v in dist2]; tp = [sum(deg[w] > 1 for w in v) for v in dist2]
        S3 = sum(k * (k - 1) * (k - 2) for k in deg)
        W1 = sum((deg[z] - 1) * (deg[z] - 2) * tz[z] for z in range(n))
        inner = [(u, v) for u, v in t if deg[u] > 1 and deg[v] > 1]
        p4 = sum((deg[u] - 1) * (deg[v] - 1) for u, v in inner)
        p5 = sum((deg[a[v][i]] - 1) * (deg[a[v][j]] - 1) for v in range(n) for i in range(deg[v]) for j in range(i))
        # N(W2): spider 1,2,2 ; N(B): double star with two leaves at each end
        W2 = 0
        for z in range(n):
            for u in a[z]:
                for v in a[z]:
                    if u != v:
                        W2 += (deg[u] - 1) * (deg[v] - 1) * (deg[z] - 2)
        B = sum(2 * (deg[u]-1)*(deg[u]-2)*(deg[v]-1)*(deg[v]-2) for u, v in t)
        # times (n-4)(n-5)
        rhs = (2 * S3 + 8 * p4) * q - (6 * W1 + 4 * p5) * (n - 5) + 2 * W2 + B
        def f(name, ok):
            if not ok: fail[name] = fail.get(name, 0) + 1
        f("formula", rhs == x)
        val = (x, q)
        if max(deg) == 2:
            f("path value", x == path * q); continue
        f("path strictly lowest", x > path * q)
        if max(deg) == n - 1:
            f("star", x == 2 * (n - 1) * (n - 2) * (n - 3) * q); continue
        delta = p4 - (n - 3)
        f("delta>=0", delta >= 0)
        f("p5", 2 * p5 <= sum((deg[z] - 1) ** 2 * tp[z] for z in range(n)))
        f("sum(d-1)t=2p4", sum((deg[z] - 1) * tz[z] for z in range(n)) == 2 * p4)
        f("sum(d-1)t'<=2p4-2", sum((deg[z] - 1) * tp[z] for z in range(n)) <= 2 * p4 - 2)
        R4 = sum((deg[z]-1)*(deg[z]-2)*(2*deg[z]*(n-4) - 6*tz[z] - 2*tp[z]) for z in range(n))  # R*(n-4)
        f("main bound", x >= (path*(n-4) + delta*(8*(n-4)-4) + R4) * (n - 5))
        f("t<=n-1-d", all(tz[z] <= n - 1 - deg[z] for z in range(n)))
        tau1 += any(deg[z] == 3 and tz[z] == n - 4 for z in range(n))
        if n >= 17:
            f("R>0", R4 > 0)
            bad = [z for z in range(n) if deg[z] == 3 and 4 * tz[z] >= 3 * (n - 4)]
            groups = {}
            for z in bad:
                w = max(a[z], key=lambda y: deg[y]); h = deg[w] - 1
                f("h", h >= 4 and 4 * h >= n - 4); groups.setdefault(w, []).append(z)
            for w, g in groups.items():
                f("m-1<=h/2", 8 * (len(g) - 1) <= n - 4)
    print("n", n, "trees", len(T), "failures", fail, "trees with a degree-3 node at tau=1:", tau1, flush=True)
