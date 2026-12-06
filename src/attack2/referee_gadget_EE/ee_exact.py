# ee_exact.py -- referee EE: exact decision, over ALL arrangements of the sizes on the hubs of the
# Theorem 22.8 core, of whether Lemma 22.17 (with this core) gives the vector; compare with
# "not (alpha) and not (beta)".  JM decision by own exhaustive DFS (memoised).
import sys
from collections import Counter
from functools import lru_cache
from itertools import permutations, combinations_with_replacement
sys.path.insert(0, __file__.rsplit('/', 1)[0])

def is_JM(mult):
    """mult: Counter jump -> count.  Exact: is there a permutation of [1,D] with these jumps?"""
    D = sum(mult.values())
    if D == 0: return True
    if sum(j * n for j, n in mult.items()) != 0: return False
    vals = sorted(mult)
    if vals[-1] > D - 1 or vals[0] < -(D - 1): return False
    full = (1 << D) - 1

    @lru_cache(maxsize=None)
    def go(x, used, cnt):
        if x > D: return True
        # smallest free target must still be reachable by a position >= x
        free = ~used & full
        ymin = (free & -free).bit_length()
        minj = min(v for v, n in zip(vals, cnt) if n)
        if ymin < x + minj: return False
        for i, (v, n) in enumerate(zip(vals, cnt)):
            if not n: continue
            y = x + v
            if 1 <= y <= D and not (used >> (y - 1)) & 1:
                c2 = cnt[:i] + (n - 1,) + cnt[i + 1:]
                if go(x + 1, used | (1 << (y - 1)), c2): return True
        return False
    return go(1, 0, tuple(mult[v] for v in vals))

def reached(J, sizes):
    """Exists an arrangement (hub with half-shift h gets size M_h) such that {2h, M_h-2 times} is a JM."""
    k = (J - 1) // 2
    seen = set()
    for arr in set(permutations(sizes)):
        e = {h: arr[h + k] - 2 for h in range(-k, k + 1)}
        if sum(h * n for h, n in e.items()): continue
        key = tuple(arr)
        if tuple(reversed(arr)) in seen: continue      # negation symmetry: rho^-1 has jumps -X
        seen.add(key)
        if is_JM(Counter({2 * h: n for h, n in e.items() if n})): return arr
    return None

def excluded(J, sizes):
    c = Counter(sizes)
    if set(c) <= {2, 3} and c[3] > 0 and c[3] % 2 == 0: return True                     # (alpha)
    big = [v for v in c if v != 2]
    if len(big) == 1 and c[big[0]] == 2 and big[0] % 2 == 1 and big[0] >= 3: return True   # (beta)
    return False

if __name__ == '__main__':
    import time
    for J, H in [(5, 8), (7, 5), (9, 4), (11, 3)] + ([(5, 10), (7, 6), (9, 5)] if len(sys.argv) > 1 else []):
        t0 = time.time(); n = nr = nx = 0; disagree = []
        for v in combinations_with_replacement(range(2, H + 1), J):
            if sum(1 for m in Counter(v).values() if m % 2) != 1: continue
            n += 1
            r = reached(J, v) is not None; x = excluded(J, v)
            nr += r; nx += (not r)
            if r == x: disagree.append(v)
        print("J=%d sizes<=%d: vectors %d, reached %d, not reached %d, disagreements with (alpha)/(beta): %s  [%.0fs]"
              % (J, H, n, nr, nx, disagree, time.time() - t0)); sys.stdout.flush()
