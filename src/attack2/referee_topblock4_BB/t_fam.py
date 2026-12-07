import sys
from tb import valid, is_split
import fam
N = int(sys.argv[1])
for c in (2, 5, 8):
    bad = []
    for T in range(1, N + 1):
        L = fam.H(c, T)
        ok = L is not None and len(L) == 2*T + c and valid(T, L) and is_split(L, 2*T + c - 1)
        if not ok: bad.append(T)
    print(f"H_{c}: T=1..{N}: fails at", bad if len(bad) < 40 else (bad[:40], len(bad)))
