"""Explicit spiral deals for S(L,2,1) and S(L,2,2), checked against the definition.
Each family gives the labels of the short legs; the long leg is the zigzag of the remaining labels
(0, largest, smallest, next largest, ...).  Proof: Spiral Lemma (see report).
Usage: python3 families.py LMAX"""
import sys
from pump import deal_from_T, is_valid_deal

def fam21(L):
    """S(L,2,1): returns [2-leg labels, leaf label] or None (L = 5, 14 mod 15 not covered)."""
    m = L + 3
    if L % 3 == 1 and L >= 4:                      # A: m = 3q+1
        q = (m - 1) // 3; return [[m, 2 * q], [m - 1]]
    if L % 3 == 0 and L >= 3:                      # B: m = 3q
        q = m // 3; return [[m - 1, 2 * q - 1], [m]]
    if L % 5 == 1 and L >= 6:                      # C: m = 5p+4
        p = (m - 4) // 5; return [[m, 2 * p + 2], [p + 1]]
    if L % 5 == 3 and L >= 3:                      # D: m = 5p+6
        p = (m - 6) // 5; return [[m, 4 * p + 4], [3 * p + 3]]
    if L % 5 == 2 and L >= 7:                      # E: m = 5p+5
        p = (m - 5) // 5; return [[3 * p + 2, 4 * p + 3], [m]]
    return None

def fam22(L):
    """S(L,2,2): F (L = 2 mod 3, L >= 5, m = 3q), G1 (L = 2 mod 5, L >= 7, m = 5p+1), G2 (L = 3 mod 5, L >= 8, m = 5p+2)."""
    m = L + 4
    if L % 3 == 2 and L >= 5:
        q = m // 3; return [[m, 2 * q - 2], [m - 1, 2 * q]]
    if L % 5 == 2 and L >= 7:
        p = (m - 1) // 5; return [[m, 4 * p], [m - 1, 2 * p - 1]]
    if L % 5 == 3 and L >= 8:
        p = (m - 2) // 5; return [[m, 2 * p + 2], [p + 1, 2 * p + 1]]
    return None

def check(Tl, m):
    sp, X = deal_from_T(Tl, m)
    return is_valid_deal([sp] + Tl, m) and abs(sp[-1] - sp[-2]) == 1

if __name__ == "__main__":
    LMAX = int(sys.argv[1]); bad = []; unc = []; unc22 = []
    for L in range(3, LMAX + 1):
        Tl = fam21(L)
        if Tl is None: unc.append(L)
        elif not check(Tl, L + 3): bad.append(('21', L))
        Tl = fam22(L)
        if Tl is None: unc22.append(L)
        elif not check(Tl, L + 4): bad.append(('22', L))
    print("S(L,2,1): uncovered L <= %d:" % LMAX, [x for x in unc if x <= 100], "... all uncovered are 5,14 mod 15:", all(x % 15 in (5, 14) for x in unc))
    print("S(L,2,2): uncovered classes: all uncovered L are 0,1 mod 3 and 0,1,4 mod 5:", all(x % 3 in (0, 1) and x % 5 in (0, 1, 4) for x in unc22), "first:", unc22[:12])
    print("failures of the formulas:", bad)
