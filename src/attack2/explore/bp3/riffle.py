# riffle.py: Family 3 (J = 2k+1, k odd).  Pin a "riffle" skeleton on the bulk of the cells and let
# CP-SAT fill boundary windows of width w.
#   centre : domino j (cells 4j+1, 4j+2) -> shift k + 2 - 2j + dc     (odd shifts, image k+3+2j+dc)
#   lower  : domino j (cells 4j-1, 4j), j = 1..(k+1)/2 -> shift 2 - 2j (even, image [3, k+3])
#   upper  : domino j, j = (k+3)/2..k -> shift 2k + 2 - 2j            (even, image [3k+4, 4k+2])
import sys
from m1 import solve, show


def pins(J, w, dc):
    k = (J - 1) // 2; P = {}
    for j in range(w, k - w + 1):
        if k + 2 - 2 * j + dc in (0, 1): continue
        P[4 * j + 1] = P[4 * j + 2] = k + 2 - 2 * j + dc
    for j in range(1 + w, (k + 1) // 2 - w + 1):
        P[4 * j - 1] = P[4 * j] = 2 - 2 * j
    for j in range((k + 3) // 2 + w, k - w + 1):
        P[4 * j - 1] = P[4 * j] = 2 * k + 2 - 2 * j
    return P


def extra_from(P):
    def f(md, z, mn, J, T):
        for x, t in P.items():
            if (x, t) in z: md.Add(z[x, t] == 1)
            else: md.AddBoolOr([])
    return f


if __name__ == "__main__":
    w = int(sys.argv[2]); dc = int(sys.argv[3]); secs = float(sys.argv[4])
    for J in [int(x) for x in sys.argv[1].split(",")]:
        P = pins(J, w, dc)
        r, dt = solve(J, secs, extra=extra_from(P), noII=len(sys.argv) > 5)
        print(J, w, dc, len(P), round(dt, 1), r if isinstance(r, str) else show(J, r[0]), flush=True)


def extra_wpin(P):
    """riffle pins, plus w = (b-1)/2 on pinned dominoes whose odd cell and partner are both pinned."""
    def f(md, z, mn, J, T):
        extra_from(P)(md, z, mn, J, T)
        y = mn.get("y", {})
        for x, t in P.items():
            if x % 2 == 1 and P.get(x + 1) == t and (x, (x - 1) // 2) in y:
                md.Add(y[x, (x - 1) // 2] == 1)
    return f
