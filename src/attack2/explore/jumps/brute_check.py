# Cross-check jm (scan DP) against brute force over all permutations, D <= 7:
# every zero-sum multiset with values in [-(D-1), D-1] of size D.
import itertools, subprocess, sys
from collections import Counter
Dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
tot = bad = 0
for D in range(1, Dmax + 1):
    jm = set()
    for p in itertools.permutations(range(1, D + 1)):
        jm.add(tuple(sorted(p[i] - (i + 1) for i in range(D))))
    cands = [c for c in itertools.combinations_with_replacement(range(-(D-1), D), D) if sum(c) == 0]
    inp = "".join(f"{D} " + " ".join(map(str, c)) + "\n" for c in cands)
    out = subprocess.run(["./jm"], input=inp, capture_output=True, text=True).stdout.split("\n")
    for c, o in zip(cands, out):
        tot += 1
        if (o.startswith("YES")) != (c in jm) or o.startswith("BUG"):
            bad += 1; print("MISMATCH", c, o)
    print(D, len(cands), "candidates,", len(jm), "jump multisets")
print("total", tot, "mismatches", bad)
