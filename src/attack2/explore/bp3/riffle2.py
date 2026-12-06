# riffle2.py: riffle skeleton (Family 3, J = 2k+1) with six independent window widths and the
# anchor flow balance (a necessary condition for the windows to be fillable once J is large).
#   centre : domino j (cells 4j+1, 4j+2), shift k+2-2j+dc, pinned for c0 <= j <= k-c1
#   lower  : domino j (cells 4j-1, 4j), shift 2-2j, pinned for 1+l0 <= j <= (k+1)/2 - l1
#   upper  : domino j, shift 2k+2-2j, pinned for (k+3)/2 + u0 <= j <= k - u1
import sys, itertools
from bp import shifts


def pins(J, c0, c1, l0, l1, u0, u1, dc, dl=0, du=0):
    k = (J - 1) // 2; P = {}
    for j in range(c0, k - c1 + 1):
        t = k + 2 - 2 * j + dc
        if t in (0, 1): continue
        P[4 * j + 1] = P[4 * j + 2] = t
    for j in range(1 + l0, (k + 1) // 2 - l1 + 1):
        P[4 * j - 1] = P[4 * j] = 2 - 2 * j + dl
    for j in range((k + 3) // 2 + u0, k - u1 + 1):
        P[4 * j - 1] = P[4 * j] = 2 * k + 2 - 2 * j + du
    return P


def balance(J, P):
    """anchor counts: domain {0,2,4}, image {0,1,2,3,4}, shift {-1,0,1} (multiples of k)."""
    k = (J - 1) // 2
    T, mult = shifts(J); left = dict(mult)
    M = set(range(0, 2 * J + 1)) - {1}
    for x, t in P.items():
        left[t] -= 1; M.discard(x + t)
    if any(v < 0 for v in left.values()): return None
    if any(left[t] not in (0, mult[t]) for t in T): return None
    an = lambda v, A: min(A, key=lambda a: abs(v - a * k))
    d = {a: 0 for a in (0, 2, 4)}; im = {a: 0 for a in range(5)}; sh = {a: 0 for a in (-1, 0, 1)}
    for x in range(1, 2 * J + 1):
        if x not in P: d[an(x, (0, 2, 4))] += 1
    for v in M: im[an(v, range(5))] += 1
    for t in T: sh[an(t, (-1, 0, 1))] += left[t]
    a00, a44, a22 = im[0], im[4], im[2]
    a01 = d[0] - a00; a43 = d[4] - a44; a21 = im[1] - a01; a23 = im[3] - a43
    if min(a01, a43, a21, a23) < 0 or a21 + a22 + a23 != d[2]: return False
    return (sh[-1], sh[0], sh[1]) == (a21 + a43, a00 + a22 + a44, a01 + a23)


if __name__ == "__main__":
    J = int(sys.argv[1]); R = range(int(sys.argv[2]), int(sys.argv[3]) + 1)
    n = 0
    for c0, c1, l0, l1, u0, u1 in itertools.product(R, repeat=6):
        for dc, dl, du in itertools.product((-2, 0, 2), repeat=3):
            P = pins(J, c0, c1, l0, l1, u0, u1, dc, dl, du)
            if balance(J, P): n += 1; print(c0, c1, l0, l1, u0, u1, dc, dl, du)
    print("balanced:", n, file=sys.stderr)
