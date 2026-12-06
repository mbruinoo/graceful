# Distinct-hub rows (subsets that are jump sets) of the Family 4 shift set, J = 2k, k odd.
import itertools, sys
from jump import is_jump
for J in [10, 14, 18]:
    k = J // 2
    F = [t for t in range(-(k+1), k+1) if t not in (-k, -1)]
    by = {}
    for n in range(1, J+1):
        for U in itertools.combinations(F, n):
            if sum(U) == 0 and is_jump(U):
                by.setdefault(n, []).append(U)
    print(J, F)
    for n in sorted(by): print("  size", n, len(by[n]), by[n][:6])
