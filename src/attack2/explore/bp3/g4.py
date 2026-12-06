# g4.py: gap-3 skeleton with the domain split at 2k into two halves; in each half the odd-shift
# class (images to the middle) and the even-shift class (images outward) may sit on residue 1 or 3,
# with small additive constants.  Pairs are (b, b+3), b odd.
#   half 1 (j < (k+1)/2):  odd class: cells 4j+r1, 4j+r1+3, shift k - 2j + e1      (images ~ k + 2j)
#                          even class: cells 4j+r1', .., shift -2j + f1              (images ~ 2j)
#   half 2 (j >= (k+1)/2): odd class: cells 4j+r2, .., shift k - 2j + e2
#                          even class: shift 2k - 2j + f2                            (images ~ 2k + 2j)
import sys, itertools
from flow import flow


def pins(J, r1, r2, e1, f1, e2, f2, w):
    k = (J - 1) // 2; P = {}; h = (k + 1) // 2
    used = {}
    def put(b, t):
        if t in (0, 1) or not (1 <= b and b + 3 <= 2 * J): return
        if b in P or b + 3 in P: return
        P[b] = P[b + 3] = t
    for j in range(w, h - w):
        put(4 * j + r1, k - 2 * j + e1)
        put(4 * j + (4 - r1), -2 * j + f1)
    for j in range(h + w, k + 1 - w):
        put(4 * j + r2, k - 2 * j + e2)
        put(4 * j + (4 - r2), 2 * k - 2 * j + f2)
    from collections import Counter
    c = Counter(P.values())
    if any(v != 2 for v in c.values()): return None
    if len(set(x + t for x, t in P.items())) != len(P): return None
    return P


if __name__ == "__main__":
    J = int(sys.argv[1]); w = int(sys.argv[2])
    for r1, r2 in itertools.product((1, 3), repeat=2):
        for e1, f1, e2, f2 in itertools.product(range(-6, 7, 2), repeat=4):
            P = pins(J, r1, r2, e1, f1, e2, f2, w)
            if P is None: continue
            F = flow(J, P)
            if F["d2err"] == 0 and tuple(F["have"][a] for a in (-1, 0, 1)) == F["need"]:
                print(r1, r2, e1, f1, e2, f2, F["have"])
