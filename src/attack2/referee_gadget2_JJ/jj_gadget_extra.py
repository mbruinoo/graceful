# Referee JJ: category counts, the "picture" remark, and Lemma 4 (design form) exhaustively.
import itertools, sys
from collections import Counter
from jj_lib import *
from jj_gadget import F_any, thm1

# categories for a<b<=60
cat = Counter()
def kind(a, b, depth=0):
    if b == a + 1: return 'consec'
    if (a - b) % 2 == 0 and F_any(b // 2, (a + 1) // 2)[0] is not None and F_any(a // 2, (b + 1) // 2)[0] is not None:
        return 'Fsplit'
    if a % 2 == 0 and b % 2 == 0 and kind(a // 2, b // 2) is not None: return 'halving'
    return None
for a in range(1, 61):
    for b in range(a + 1, 61):
        k = kind(a, b)
        if k: cat[k] += 1
print("categories (consecutive, then F-split, then halving):", dict(cat))

# picture remark: move a row of length r from staircase delta_b to delta_a (a<b): when is the union of
# the two Ferrers jump multisets P_a u P_b with equal sizes?
def conj(l): return [sum(1 for x in l if x >= j) for j in range(1, max(l) + 1)] if l else []
def fer(l): return Counter(conj(l)) + Counter(-x for x in l)
ok = []
for b in range(2, 12):
    for a in range(1, b):
        for r in range(1, b + 1):
            big = list(range(b, 0, -1)); big.remove(r)
            small = sorted(list(range(a, 0, -1)) + [r], reverse=True)
            if fer(big) + fer(small) == Counter(P(a) + P(b)) and len(conj(big)) + len(big) == len(conj(small)) + len(small):
                ok.append((a, b, r))
print("row moves delta_b -> delta_a giving an equal split of Q(a,b), b<12:", ok[:12], "... total", len(ok))
print("  with r != 1:", [t for t in ok if t[2] != 1][:8])

# Lemma 4 exhaustive: all sigma in S_n, all S of size q, n=p+q<=7
tot_designs = 0; Fset = set()
for n in range(1, 8):
    for sigma in itertools.permutations(range(1, n + 1)):
        for q in range(0, n + 1):
            p = n - q
            for S in itertools.combinations(range(1, n + 1), q):
                Ss = set(S)
                d1 = sorted(abs(sigma[c - 1] - c) for c in range(1, n + 1) if c not in Ss)
                d2 = sorted(abs(2 * (sigma[c - 1] + c) - (2 * n + 3)) for c in Ss)
                if d1 != list(range(1, p + 1)) or d2 != list(range(1, 2 * q, 2)): continue
                rho = {}
                for c in range(1, n + 1):
                    rho[2 * c - 1] = 2 * sigma[c - 1] - 1 if c not in Ss else 2 * (n + 1 - sigma[c - 1])
                for c in range(1, n + 1):
                    x = 2 * c - 1; rho[2 * n + 1 - x] = 2 * n + 1 - rho[x]
                assert jumps(rho) == sorted(F(p, q)), (sigma, S)
                tot_designs += 1; Fset.add((p, q))
print(f"Lemma 4: {tot_designs} designs with n<=7, every one gives a permutation with jumps F(p,q); (p,q) reached: {sorted(Fset)}")
