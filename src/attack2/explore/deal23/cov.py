# Coverage table: deal reach from the §20 bases vs Theorem 21.5, all size multisets in [1,H].
import sys
from collections import Counter
from lib23 import base, m1_base, seams
from reach import reach, multisets

def thm215(J, sizes):
    C = Counter(sizes); vs = sorted(C, reverse=True); n = [C[v] for v in vs]
    odd = sum(x % 2 for x in n)
    if J % 2 == 1:
        if odd != 1: return False
        if J % 4 == 3 and J >= 7 and min(sizes) < 2: return False
        # odd one must come first in nesting: no even N_j after odd N_j
        N = 0; seen_odd = False
        for x in n:
            N += x
            if N % 2: seen_odd = True
            elif seen_odd: return False
        return True
    if J % 4 == 0 or J == 6: return odd == 0
    return False

def bases_for(J):
    st, M0, p, tau = base(J); c = p - tau
    out = [("rows", [s[1]-c for s in st], M0)]
    if J % 4 == 3 and J >= 7:
        st = m1_base(J); p, tau, el = seams(st)[0]; c = p - tau
        out.append(("m1", [s[1]-c for s in st], 1))
    return out

if __name__ == "__main__":
    J = int(sys.argv[1]); H = int(sys.argv[2])
    B = bases_for(J)
    tot = t21 = dl = 0; miss = []
    for sz in multisets(J, 1, H):
        tot += 1
        a = thm215(J, sz); t21 += a
        r = any(reach(S, b0, sz) for _, S, b0 in B)
        dl += r
        if a and not r: print("BUG: 21.5 but not reach", sz)
        if not r: miss.append(sz)
    print(f"J={J} sizes 1..{H}: vectors {tot}, Thm21.5 {t21}, deal reach {dl}")
    print("not reached (first 40):", miss[:40])
