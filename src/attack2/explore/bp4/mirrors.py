# mirrors.py: the four mirror blocks (one per residue class of the shift mod 4), J = 2k+1, k odd.
#   even self-mirror  [a, a+L-1]: slot p: (a+2p, a+2p+1) -> shift L-2-4p        (target = source interval)
#   odd mirror, +1    [a, a+L-1]: slot p: shift L-1-4p   (target interval [a+1, a+L])
#   odd mirror, -1    [a, a+L-1]: slot p: shift L-3-4p   (target interval [a-1, a+L-2])
# Blocks:  EB: even, L = k+1 (shifts +-(k-1), +-(k-5), ...)   ES: even, L = k-1
#          OP: odd +1, L = k+1 (k .. -(k-2))                   OM: odd -1, L = k+1 (k-2 .. -k)
# The four together use every shift in [-k, k] exactly once: 0 sits in the middle of whichever even
# block has L = 2 mod 4, and 1 in whichever odd block contains it.
import itertools


def block(kind, a, k):
    if kind == "EB": L, c = k + 1, 2
    elif kind == "ES": L, c = k - 1, 2
    elif kind == "OP": L, c = k + 1, 1
    elif kind == "OM": L, c = k + 1, 3
    return [(a + 2 * p, a + 2 * p + 1, L - c - 4 * p) for p in range(L // 2)]


def length(kind, k):
    return k - 1 if kind == "ES" else k + 1


if __name__ == "__main__":
    for k in (13, 15, 17, 19):
        allt = sorted(t for kd in ("EB", "ES", "OP", "OM") for _, _, t in block(kd, 1, k))
        print(k, allt == list(range(-k, k + 1)))
