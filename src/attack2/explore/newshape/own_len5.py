"""Own check of spiderEq5/rule5.deal(K): K legs of length 5, centre 0, as a graceful labelling from the definition,
plus the deal condition (edge lengths strictly decreasing outward)."""
import sys
sys.path.insert(0, "../spiderEq5")
from rule5 import deal
def ok(K):
    legs = deal(K); m = 5*K
    if len(legs) != K: return False
    verts = [0]; lens = []
    for nums, labs in legs:
        if len(labs) != 5: return False
        q = [0] + list(labs); e = [abs(a-b) for a, b in zip(q, q[1:])]
        if list(nums) != e or any(x <= y for x, y in zip(e, e[1:])): return False
        verts += list(labs); lens += e
    return sorted(verts) == list(range(m+1)) and sorted(lens) == list(range(1, m+1))
N = int(sys.argv[1]); bad = [K for K in range(1, N+1) if not ok(K)]
print(f"K legs of length 5, K = 1..{N}: failures {bad}")
