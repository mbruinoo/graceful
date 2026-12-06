# combo.py -- version A Skolem completion with alpha = (14k-2-i, 14k-1+i) [odd 1..4k-3] and one P3 block fixed.
import sys
from sk_struct import solve
from blockscan import fixblock
def fx(k, which):
    F = fixblock(14 * k - 2, 14 * k - 1, 2 * k - 1)
    n = k // 2 + 4
    if which == 1: F.update(fixblock(8 * k - 2, 10 * k, n))
    if which == 2: F.update(fixblock(8 * k - 2, 9 * k - 2, n))
    return F
if __name__ == "__main__":
    t = float(sys.argv[1])
    for w in (0, 1, 2):
        for k in map(int, sys.argv[2:]):
            st, sol = solve(k, t, fix=fx(k, w), obj=False)
            print("which", w, "k", k, st, flush=True)
