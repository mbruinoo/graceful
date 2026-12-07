"""Independent brute force for trade.py: does a top block of a leaves and b two-edge legs exist at offset m?
Choose the set S of second labels; each value d in S must be the difference |f - s| of one leg (f, s), s in S,
f outside S, d < f.  Prints the table of existence and compares with the rule 2a + b >= 2m+1 (+1 if b is even)."""
import sys, itertools
def exists(m, a, b):
    lo, hi = m+1, m+a+2*b
    for S in itertools.combinations(range(lo, hi+1), b):
        Sset = set(S)
        def rec(i, usedS, usedF):
            if i == b: return True
            d = S[i]
            for s in S:
                if s in usedS: continue
                for f in (s+d, s-d):
                    if lo <= f <= hi and f not in Sset and f not in usedF and d < f:
                        if rec(i+1, usedS | {s}, usedF | {f}): return True
            return False
        if rec(0, frozenset(), frozenset()): return True
    return False
bad = 0
for m in range(1, int(sys.argv[1])+1):
    for b in range(1, 2*m+4):
        row = ""
        for a in range(0, m+3):
            e = exists(m, a, b); rule = 2*a + b >= 2*m + 1 + (b % 2 == 0)
            row += "Y" if e else "."
            if e != rule: bad += 1; row += "!"
        print(f"m={m} b={b}: a=0.. {row}", flush=True)
print("disagreements with the rule:", bad)
