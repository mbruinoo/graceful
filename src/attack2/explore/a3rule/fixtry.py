# fixtry.py -- fix hand-chosen reflection blocks of the Skolem completion for P(k) (version A) and let CP-SAT
# (with the run objective) fill the rest; print the free part as runs.
import sys
from sk_struct import solve, blocks


def fixA(k, variant):
    F = {}
    for j in range(2 * k - 1):            # alpha: (14k-2-j, 14k-1+j), odd 1..4k-3
        F[2 * j + 1] = 14 * k - 2 - j
    for j in range(2 * k - 1):            # beta: (4k-1-j, 4k+1+j), even 2..4k-2
        F[2 * j + 2] = 4 * k - 1 - j
    if variant >= 1:
        F[6 * k] = 10 * k - 1             # c -> 16k-1
        F[7 * k + 1] = 9 * k - 3          # b -> 16k-2
    return F


if __name__ == "__main__":
    t = float(sys.argv[1]); var = int(sys.argv[2])
    for k in map(int, sys.argv[3:]):
        F = fixA(k, var)
        st, sol = solve(k, t, fix=F)
        print("k", k, st, flush=True)
        if sol:
            free = {d: x for d, x in sol.items() if d not in F}
            for b in sorted(blocks(free), key=lambda b: b[0][1]):
                print("   L %d..%d R %d..%d d %d..%d n %d" % (b[0][0], b[-1][0], b[0][0] + b[0][1], b[-1][0] + b[-1][1], b[0][1], b[-1][1], len(b)), flush=True)
