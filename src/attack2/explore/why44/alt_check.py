"""Read the output of `alldeals L0 L1 2 1` (every valid deal of (L,2,1), one per line)
and report, per L: number of deals, number whose long leg does not alternate
(up, down, up, ... from 0), the window width D = d_k at the first turn, and the L
with no deal; compare the latter with the Theorem W formula.

Usage: ./alldeals 3 600 2 1 | python3 -B alt_check.py
"""
import sys


def predicted_fail(L):
    return (L % 45 in (5, 14, 35, 44) and L % 7 != 1 and L % 11 not in (3, 5, 8)
            and L % 13 not in (4, 9))


deals, nonalt, maxD, Ls = {}, {}, {}, []
for line in sys.stdin:
    if line.startswith("#"):
        _, L, m, cnt, nodes = line.split()
        L = int(L)
        Ls.append(L)
        assert deals.get(L, 0) == int(cnt), (L, cnt)
        continue
    parts = line.split("|")
    L = int(parts[0].split()[0])
    leg = [0] + [int(x) for x in parts[1].split()]
    assert len(leg) == L + 1
    deals[L] = deals.get(L, 0) + 1
    for k in range(1, L):
        s1, s2 = leg[k] - leg[k - 1], leg[k + 1] - leg[k]
        if (s1 > 0) == (s2 > 0):
            nonalt[L] = nonalt.get(L, 0) + 1
            maxD[L] = max(maxD.get(L, 0), abs(s1))
            break
    else:
        assert leg[1] > 0
L0, L1 = min(Ls), max(Ls)
assert Ls == list(range(L0, L1 + 1)), "range not contiguous"
fails = [L for L in Ls if deals.get(L, 0) == 0]
mism = [L for L in Ls if (deals.get(L, 0) == 0) != predicted_fail(L)]
print("L range %d..%d (contiguous), total deals %d" % (L0, L1, sum(deals.values())))
print("non-alternating deals: %d, at L = %s" % (sum(nonalt.values()), sorted(nonalt)))
print("largest L with a non-alternating deal:", max(nonalt) if nonalt else None,
      "; largest window width D at a first turn:", max(maxD.values()) if maxD else None)
print("L with no deal (%d): %s" % (len(fails), fails))
print("mismatches with the Theorem W formula:", mism)
