"""Theorem B itself for n/4 <= d < n/3 on every shift of every tree of n nodes (direct count)."""
import os, sys, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'longest_check'))
from trees import trees, adj, code
exe = sys.argv[1]
for n, d in ((7, 2), (8, 2), (10, 3), (11, 3)):
    T = trees(n)
    lines = []
    for t in T:
        a = adj(n, t)
        order, new, par = [0], {0: 0}, []
        for u in order:
            for v in a[u]:
                if v not in new:
                    new[v] = len(order); order.append(v); par.append(new[u])
        lines.append("%d %d %s\n" % (n, d, " ".join(map(str, par))))
    m = [int(x) for x in subprocess.run([exe], input="".join(lines), capture_output=True, text=True).stdout.split()]
    M = {code(adj(n, t)): x for t, x in zip(T, m)}
    shifts = bad = 0
    for t in T:
        a = adj(n, t)
        for x in range(n):
            st = [(w, x, [x]) for w in a[x]]
            while st:
                y, p, path = st.pop()
                q = path + [y]
                if len(a[x]) >= 2 and len(a[y]) >= 2:
                    move = [v for v in a[y] if v != p]
                    new = [e for e in t if not (y in e and (e[0] + e[1] - y) in move)] + [(x, v) for v in move]
                    shifts += 1
                    bad += M[code(adj(n, t))] < M[code(adj(n, new))]
                if len(a[y]) == 2:
                    st.extend((w, y, q) for w in a[y] if w != p)
    print("n", n, "d", d, "trees", len(T), "shifts", shifts, "shifts raising the miss count", bad, flush=True)
