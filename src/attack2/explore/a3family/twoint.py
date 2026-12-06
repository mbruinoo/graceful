# twoint.py -- problem Q with P = [0, a-1] u [b, b+J-a-1]: list (a,b) satisfying the sum, test feasibility.
import sys
from fixP import run


def cands(J):
    out = []
    for a in range(1, J):
        for b in range(a + 1, 2 * J):
            if 2 * (a * (a - 1) + (J - a) * (2 * b + J - a - 1)) == 3 * J * (J - 1) and b + J - a - 1 <= 2 * J - 2:
                out.append((a, b))
    return out


if __name__ == "__main__":
    t = float(sys.argv[1])
    for J in map(int, sys.argv[2:]):
        for a, b in cands(J):
            P = set(range(a)) | set(range(b, b + J - a))
            st, sol = run(J, P, t)
            print(J, a, b, st, flush=True)
