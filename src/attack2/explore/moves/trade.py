"""Leaves as filler.  Top block at offset m made of a leaves and b two-edge legs, all hung at label 0:
labels and lengths both exactly m+1..m+a+2b.  A leaf at label x has length x, so leaves only fill cells; the legs
(f, s) need the differences |f - s| to be exactly the set of second labels s (and |f-s| < f).
Prints, for each m and b, the least number of leaves a for which a block exists.  usage: trade.py mmax"""
import sys
sys.setrecursionlimit(10000)
def exists(m, a, b):
    N = a + 2*b; lo, hi = m+1, m+N
    # choose b pairs (f, s) of distinct labels in [lo,hi] with d=|f-s|<f, such that {d} == {s}
    # search over seconds in increasing order of the difference value they must supply
    def rec(pairs_left, used, need, have):   # need: differences still required (set of s chosen not yet produced); have: differences produced not yet chosen as s
        if pairs_left == 0: return not need and not have
        if len(need) > pairs_left or len(have) > pairs_left: return False
        # pick the smallest pending obligation
        if have:
            s = min(have)                     # s must be a second label
            if s in used: return False
            cand_s = [s]
        else:
            cand_s = [x for x in range(lo, hi+1) if x not in used]
            if need: pass
        for s in cand_s:
            for f in range(lo, hi+1):
                if f == s or f in used: continue
                d = abs(f - s)
                if d < lo or d > hi or d >= f: continue
                u2 = used | {f, s}
                n2 = set(need); h2 = set(have)
                h2.discard(s) if s in h2 else n2.add(s)
                if d in n2: n2.discard(d)
                else:
                    if d in u2 and d != s: continue      # d must be some second label; already used as f or matched s -> dead
                    h2.add(d)
                if d == s: 
                    n2.discard(s); h2.discard(s)
                if rec(pairs_left-1, u2, frozenset(n2), frozenset(h2)): return True
            if not have: used = used  # try next s
        return False
    return rec(b, frozenset(), frozenset(), frozenset())
M = int(sys.argv[1])
for m in range(1, M+1):
    row = []
    for b in range(1, 2*m+2):
        a = 0
        while a <= 3*m+3 and not exists(m, a, b): a += 1
        row.append(f"b={b}:a={a if a <= 3*m+3 else '>'}")
    print(f"m={m}: " + "  ".join(row), flush=True)
