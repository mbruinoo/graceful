from itertools import combinations
from dm import is_dm
import sys
# --- Prop U.4a: 22.8 core, shifts 2h, h in [-k,k]
tot = 0
for J in range(3, 16, 2):
    k = (J - 1) // 2; hs = list(range(-k, k + 1))
    good = []
    n = 0
    for mask in range(1, 1 << J):
        U = [hs[i] for i in range(J) if mask >> i & 1]
        n += 1
        if sum(U) != 0: continue
        N = len(U)
        if max(U) * 2 > N - 1 or -min(U) * 2 > N - 1: continue
        if is_dm([2 * h for h in U]): good.append(tuple(U))
    expect = [tuple(range(-a, a + 1)) for a in range(0, k + 1)]
    print("J", J, "subsets", n, "DM subsets:", len(good), "equal to windows W_0..W_k:", sorted(good) == sorted(expect))
    tot += n
print("U.4a total subsets", tot)
