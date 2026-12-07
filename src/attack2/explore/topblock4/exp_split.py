"""Which (k, T) admit a block at offset m with split T?  Print e = top - 2T."""
import sys
from solve4 import solve
from core import check, is_split
m = int(sys.argv[1]); K = int(sys.argv[2])
for k in range(2*m+1, K+1):
    top = m + 2*k; row = []
    for T in range(m+1, top):
        r = solve(m, k, splits=[T], time=20)
        if isinstance(r, list):
            assert check(m, r) and is_split(r, T); row.append(f"{T}(e={top-2*T})")
        elif r == "unknown": row.append(f"{T}?")
    print(m, k, "top", top, ":", " ".join(row), flush=True)
