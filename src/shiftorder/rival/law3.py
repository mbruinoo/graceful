"""python3 law3.py N : as law.py, but one number may be used three times (on one side), in the rows and columns of notes/proofs/midpoint_B.md section B.
Once it is: pieces k with k(k+1) <= 2j-2, places 1+q with q(q-1) <= 2j-2.  Rows and columns are kept apart (this only adds choices)."""
import sys
n = int(sys.argv[1]); cur = {((0,) * n, (0,) * n)}
for j in range(1, n - 1):
    nx = set()
    for r, c in cur:
        t = 3 in r
        for x in range(j):
            y = j - 1 - x
            if c[y] < 2 and (r[x] < 2 or (r[x] == 2 and not t)): a = list(r); b = list(c); a[x] += 1; b[y] += 1; nx.add((tuple(a), tuple(b)))
    cur = nx; T = [(r, c) for r, c in cur if 3 in r]
    if not T: continue
    m = max(sum(r[x] < 2 and c[j - x] < 2 for x in range(j + 1)) for r, c in T); k = max(sum(v > 0 for v in r + c) - j for r, c in T)
    q = 1
    while (q + 1) * q <= 2 * j - 2: q += 1
    K = 0
    while (K + 1) * (K + 2) <= 2 * j - 2: K += 1
    assert m <= 1 + q and k <= K; print(f"j={j}: places {m} <= {1+q}, pieces {k} <= {K}", flush=True)
