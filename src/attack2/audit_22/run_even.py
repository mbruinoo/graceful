import sys
from even import *

KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 350


def classes(k):
    """Which theorem (as printed) claims k, and the min bound used"""
    out = []
    if k % 4 == 0 and k >= 8: out.append("22.13-I")
    if k % 12 in (2, 6) and k >= 14: out.append("22.13-II")
    if k % 16 in (1, 9) and k >= 17: out.append("22.13-III")
    if k % 4 == 3 and (k == 27 or k >= 35): out.append("22.14-A")
    if (k % 16 == 13 and k >= 29) or (k % 16 == 5 and k >= 37): out.append("22.14-B")
    if (k % 8 == 6 and k >= 38) or (k % 8 == 2 and k >= 58): out.append("22.15")
    return out


def solver(name, k):
    return {"22.13-I": family_I, "22.13-II": family_II, "22.13-III": family_III,
            "22.14-A": table_A, "22.14-B": table_B, "22.15": table_R}[name](k)


if __name__ == "__main__":
    claimed = {}
    fails = []
    for k in range(4, KMAX + 1):
        cl = classes(k)
        if cl:
            claimed[k] = cl
        for name in cl:
            try:
                r = full(k, solver(name, k))
            except Exception as e:
                r = "EXC " + repr(e)
            if r:
                fails.append((2 * k, k, name, r))
    print("claimed k count", len(claimed), "fails:", fails[:20], len(fails))
    # even J (k<=KMAX) claimed by no theorem
    unc = [2 * k for k in range(4, KMAX + 1) if k not in claimed]
    print("J even not claimed by any of 22.13/14/15 (J<=%d):" % (2 * KMAX), unc[:80], "...", len(unc))
    print("largest unclaimed J:", max(unc))
