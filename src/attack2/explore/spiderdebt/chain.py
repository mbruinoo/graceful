# Which centre-0 optimal builds for k contain an optimal build for k-3 after deleting three legs?
# Usage: python3 chain.py k   (uses enum0's pattern sets)
import sys, itertools, subprocess
def sols(k):
    out = subprocess.run(['python3', 'enum0.py', str(k), str(k // 3), '100000000'], capture_output=True, text=True).stdout
    return [eval(l) for l in out.splitlines() if l.startswith('[')]
def ok(trip, k, D):
    # trip: list of (tip, len, mid) with centre 0. Check graceful + growth + debt.
    m = 2 * k
    labs = sorted([t for t, _, _ in trip] + [x for _, _, x in trip])
    if labs != list(range(1, m + 1)): return False
    lens = sorted([x for _, _, x in trip] + [abs(x - t) for t, _, x in trip])
    if lens != list(range(1, m + 1)): return False
    br = {}
    for t, _, x in trip:
        br[x] = (0, x); br[abs(x - t)] = (x, t)
    used = {0}
    for L in range(m, 0, -1):
        a, b = br[L]
        if a not in used or b in used: return False
        lo, hi = min(a, b), max(a, b)
        if sum(1 for z in used if lo < z < hi) > D: return False
        used.add(b)
    return True
k = int(sys.argv[1]); D = k // 3
S = sols(k); small = set(tuple(sorted(s)) for s in sols(k - 3))
print(len(S), "solutions for k", k, ";", len(small), "for k-3")
hits = 0
for s in S:
    for R in itertools.combinations(range(k), 3):
        rem = [s[i] for i in range(k) if i not in R]
        dele = sorted(sum(([s[i][0], s[i][2]] for i in R), []))
        f = lambda v: v - sum(1 for d in dele if d < v)
        t2 = [(f(t), None, f(x)) for t, _, x in rem]
        t2 = [(t, abs(x - t), x) for t, _, x in t2]
        if ok(t2, k - 3, D - 1):
            hits += 1
            if hits <= 15: print("deleted legs", [s[i] for i in R], "labels", dele, "from", s)
print("hits", hits)
