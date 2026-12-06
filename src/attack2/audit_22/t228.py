"""Theorem 22.8 exactly as printed (odd J)."""
from common import *


def family1(s):
    """Theorem 20.8 Family 1: J=4s+1, k=2s; returns dict hub -> leaf (first leaf)."""
    k = 2 * s
    f = {}
    # A: hubs [k+1,k+s] leaves [k+1-s,k] ; hub up by one, leaf down by one
    for j in range(1, s + 1):
        f[k + j] = k + 1 - j                       # length 2j-1
    f[k + s + 1] = 4 * k + 2 - s                   # B
    for j in range(1, s + 1):                      # C hubs [k+s+2,2k+1], leaves [1,s], lengths k+2j
        f[k + s + 1 + j] = s + 1 - j
    f[2 * k + 2] = 3 * k + 2                       # D
    for j in range(1, s + 1):                      # E hubs [2k+3,2k+2+s], leaves [4k+3-s,4k+2]
        f[2 * k + 2 + j] = 4 * k + 3 - j
    for j in range(1, s):                          # F hubs [2k+s+3,3k+1], leaves [3k+3,3k+1+s]
        f[2 * k + s + 2 + j] = 3 * k + s + 2 - j
    return f


def R_pairing(k):
    """README table R for J = 2k+1, k = 2s+1.  returns dict hub -> list of leaves"""
    s = (k - 1) // 2
    R = {}
    for h in range(k + 1, k + s + 2):              # A
        R[h] = [2 * k + 1 - h]
    R[k + s + 2] = [3 * k + s + 3]                 # B (leaf column prints 4k+2-s; same number)
    for h in range(k + s + 3, 2 * k + 1):          # C
        R[h] = [2 * k + 2 - h]
    R[2 * k + 1] = [1, 3 * k + 2]                  # D
    for h in range(2 * k + 3, 2 * k + s + 3):      # E
        R[h] = [6 * k + 5 - h]
    for h in range(2 * k + s + 3, 3 * k + 2):      # G
        R[h] = [6 * k + 4 - h]
    return R


def core_odd(J):
    assert J % 2 == 1 and J >= 5
    k = (J - 1) // 2
    u1 = [J - 1 - j for j in range(J)]
    b2 = [2 * j + 1 for j in range(J)]
    u3 = [2 * J - 1 - j for j in range(J)]
    b4 = [J + 1 + 2 * j for j in range(J)]
    dl = [3 * J - j for j in range(J)]
    leaves = {b: [] for b in b4}
    # odd leaves
    t = {}
    if J % 4 == 1:
        for j in range(J):
            t[j] = [2 * j] if j <= k else [2 * j - J]
        fam = family1(k // 2)
        evens = {2 * h: [2 * fam[h]] for h in fam}
    else:
        for j in range(J):
            if j < k: t[j] = [2 * j + 1]
            elif j == k: t[j] = []
            elif j == k + 1: t[j] = [0, 2]
            else: t[j] = [2 * (j - k)]
        R = R_pairing(k)
        evens = {2 * h: [2 * x for x in R[h]] for h in R}
    for j in range(J):
        b = b4[j]
        leaves[b] = [2 * J + 1 + 2 * tt for tt in t[j]] + evens.get(b, [])
    return make_core(J, u1, b2, u3, b4, dl, leaves), leaves


if __name__ == "__main__":
    import sys
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    bad = []
    for J in range(lo, hi + 1, 2):
        try:
            core, lv = core_odd(J)
            if any(len(v) != 2 for v in lv.values()):
                bad.append((J, "leaf count"))
                continue
            r = check_core(J, core, (2, 3))
        except Exception as e:
            r = "EXC " + repr(e)
        if r:
            bad.append((J, r))
    print("odd J", lo, "..", hi, "fail:", bad)
