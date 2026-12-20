"""Test: (A) every line has a leaf with e<=0 and one with e>=0.
(B) for each double peel (x1,x2): excesses, crossing indicator, monotone or not."""
import sys
from collections import Counter
from lines import *
from excess import leafinfo
for m in range(3, int(sys.argv[1])+1):
    failA = 0; dp = Counter(); nonmono = 0; stuck_nodp_pat = Counter()
    for br in lines(m):
        info = leafinfo(br, m); es = [i[3] for i in info]
        if not (min(es) <= 0 <= max(es)): failA += 1
        sp = single_peels(br, m)
        if sp: continue
        E = {i[0]: i for i in info}
        dps = double_peels(br, m)
        for (x, y) in dps:
            (_, d1, _, e1), (_, d2, _, e2) = E[x], E[y]
            dp[tuple(sorted((e1, e2)))] += 1
        if not dps: stuck_nodp_pat[tuple(sorted(es))] += 1
    print(m, "lines failing A:", failA, " stuck-line double peels by (e1,e2):", sorted(dp.items()))
    print("    stuck lines with no double peel, excess patterns:", stuck_nodp_pat.most_common(6))
