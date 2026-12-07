"""Family ACB (k = 3c, c odd): sources [1,k] = A|B|C with sizes a=4c-2m-1, b=2(m-c)+1, c, each rotated
(doubling) onto F = [R+1,R+k] in the order A, C, B.  The two gaps J1 (bottom) and J2 (between C and A) are
served by T3 = [k+1, k+|J1|] and [k+|J1|+1, R] with valleys shift + compact sum sets."""
import sys
sys.dont_write_bytecode = True
from family import dbl, sumperm, check
def block(m, E, O):
    k = E + O; R = E + 2 * O
    if k % 3: return None
    c = k // 3
    if c % 2 == 0: return None
    b = 2 * (m - c) + 1; a = 4 * c - 2 * m - 1
    if a < 1 or b < 1: return None
    first = {}
    pos = R
    for (s0, sz) in ((0, a), (a + b, c), (a, b)):   # F order A, C, B
        for x in range(1, sz + 1):
            first[s0 + x] = pos + dbl(x, sz)
        pos += sz
    D = sorted(first[x] - x for x in first)
    gaps = []; lo = m + 1
    for d in D:
        if d < lo: return None
        if d > lo: gaps.append((lo, d - 1))
        lo = d + 1
    if lo <= m + R: gaps.append((lo, m + R))
    if lo > m + R + 1: return None
    if sum(g1 - g0 + 1 for g0, g1 in gaps) != O: return None
    legs3 = []; t = k; V = set()
    for g0, g1 in gaps:
        sz = g1 - g0 + 1; pi = sumperm(sz)
        for i in range(1, sz + 1):
            d = g0 - 1 + (sz + 1 - pi[i])      # differences g0..g1
            v = t + i - d
            if not (1 <= v <= k) or v in V: return None
            V.add(v); legs3.append((first[v] + m, v + m, t + i + m))
        t += sz
    legs = legs3 + [(first[x] + m, x + m) for x in range(1, k + 1) if x not in V]
    return legs
if __name__ == "__main__":
    from frame_scan import kopt
    M = int(sys.argv[1])
    for m in range(3, M + 1):
        k = kopt(m); ok = []
        for E in range(1, k):
            O = k - E
            L = block(m, E, O)
            if L is not None:
                assert check(m, L) is None, (m, E, O)
                ok.append((E, O))
        if ok: print(m, k, ok)
