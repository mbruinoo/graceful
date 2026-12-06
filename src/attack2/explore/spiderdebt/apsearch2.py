# Search for explicit centre-0 builds of S(2^k), k = 3D, made of three classes of D legs each,
# where in every class tips and mids run along arithmetic progressions whose start is aD+b.
# A class is (tip start (a,b), tip step, mid start (a,b), mid step).  Tests D0 and D0+1 jointly,
# then reports the families that work for all D in 2..Dmax.
import sys, itertools
D0 = int(sys.argv[1]); Dmax = int(sys.argv[2]); SLACK = int(sys.argv[3])
STEPS = [1, -1, 2, -2, 3, -3]
def legs(cls, D):
    (ta, tb, ts, xa, xb, xs) = cls
    return [(ta * D + tb + ts * i, xa * D + xb + xs * i) for i in range(D)]
def masks(cls, D):
    m = 2 * D * 3
    lab = 0; ln = 0
    for t, x in legs(cls, D):
        if not (1 <= t <= m and 1 <= x <= m): return None
        l = abs(x - t)
        if l == 0 or x <= l: return None          # growth: mid placed before its tip
        for v in (t, x):
            if lab >> v & 1: return None
            lab |= 1 << v
        for v in (l, x):                           # lengths used: tip length l, centre length x
            if ln >> v & 1: return None
            ln |= 1 << v
    return lab, ln
def debt_ok(L, D):
    k = len(L); m = 2 * k
    br = {}
    for t, x in L: br[x] = (0, x); br[abs(x - t)] = (x, t)
    if sorted(br) != list(range(1, m + 1)): return False
    used = [False] * (m + 1); used[0] = True
    for l in range(m, 0, -1):
        a, b = br[l]
        if not used[a] or used[b]: return False
        lo, hi = min(a, b), max(a, b)
        if sum(used[lo + 1:hi]) > D: return False
        used[b] = True
    return True
classes = []
for ta in range(0, 6):
    for tb in range(-3, 4):
        for ts in STEPS:
            for xa in range(0, 7):
                for xb in range(-3, 4):
                    for xs in STEPS:
                        c = (ta, tb, ts, xa, xb, xs)
                        A = masks(c, D0); B = masks(c, D0 + 1)
                        if A and B and (A[0] & 2 * 0 == 0): classes.append((c, A, B))
print("classes", len(classes), file=sys.stderr)
full = lambda D: (1 << (6 * D + 1)) - 2
byLow = {}
for c in classes:
    lowbit = (c[1][0] & -c[1][0]).bit_length() - 1
    byLow.setdefault(lowbit, []).append(c)
found = set()
def rec(chosen, labA, lenA, labB, lenB):
    if len(chosen) == 3:
        if labA == full(D0) and lenA == full(D0) and labB == full(D0 + 1) and lenB == full(D0 + 1):
            key = tuple(sorted(c[0] for c in chosen))
            if key in found: return
            Ls = lambda D: sum((legs(c[0], D) for c in chosen), [])
            if all(debt_ok(Ls(D), D + SLACK) for D in range(2, Dmax + 1)):
                found.add(key); print("FAMILY", key, flush=True)
        return
    free = full(D0) & ~labA
    low = (free & -free).bit_length() - 1
    for c in byLow.get(low, []):
        _, A, B = c
        if A[0] & labA or A[1] & lenA or B[0] & labB or B[1] & lenB: continue
        rec(chosen + [c], labA | A[0], lenA | A[1], labB | B[0], lenB | B[1])
rec([], 0, 0, 0, 0)
print("families", len(found))
