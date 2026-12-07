"""For offset T and j = 2T+c legs: which splits S = 2T+s exist?  (g = T+2j-S must be = 0 mod 3.)"""
import sys
from solve4 import solve
from core import check, is_split
T0, T1, C = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
for T in range(T0, T1+1):
    for c in range(1, C+1):
        j = 2*T + c; res = []
        for S in range(T+1, T+2*j):
            if (T + 2*j - S) % 3: continue
            r = solve(T, j, splits=[S], time=30)
            if isinstance(r, list):
                assert check(T, r) and is_split(r, S); res.append(str(S - 2*T))
            elif r == "unknown": res.append(f"{S-2*T}?")
        print(f"T={T} c={c} s:", " ".join(res), flush=True)
