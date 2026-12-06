# g3.py: "gap-3 riffle" skeleton for Family 3 (J = 2k+1, k odd).  Bottom pairs (b, b+3), b odd.
#   A_j : cells 4j+1, 4j+4, shift k - 2j          (odd shifts, images k+1+2j, k+4+2j)
#   B_j : cells 4j+3, 4j+6, shift -2j             (lower, j small;  images 3+2j, 6+2j)
#         cells 4j+3, 4j+6, shift 2k - 2j         (upper, j large; images 2k+3+2j, 2k+6+2j)
# Fibres are pinned for j away from the windows; widths a0,a1 (A), l0,l1 (lower B), u0,u1 (upper B).
import sys, itertools
from riffle2 import balance


def pins(J, a0, a1, l0, l1, u0, u1, da=0, dl=0, du=0):
    k = (J - 1) // 2; P = {}
    def put(cells, t):
        for c in cells: P[c] = t
    for j in range(a0, k - a1 + 1):
        t = k - 2 * j + da
        if t in (0, 1): continue
        put((4 * j + 1, 4 * j + 4), t)
    for j in range(l0, (k - 1) // 2 - l1 + 1):
        t = -2 * j + dl
        if t in (0, 1): continue
        put((4 * j + 3, 4 * j + 6), t)
    for j in range((k + 1) // 2 + u0, k - 1 - u1 + 1):
        put((4 * j + 3, 4 * j + 6), 2 * k - 2 * j + du)
    return P


if __name__ == "__main__":
    J = int(sys.argv[1]); R = range(int(sys.argv[2]), int(sys.argv[3]) + 1)
    n = 0
    for w in itertools.product(R, repeat=6):
        for d in itertools.product((-2, 0, 2), repeat=3):
            P = pins(J, *w, *d)
            if balance(J, P): n += 1; print(*w, *d)
    print("balanced:", n, file=sys.stderr)
