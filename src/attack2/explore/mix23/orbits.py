#!/usr/bin/env python3
"""Explicit blocks on the lift orbits of four small frame blocks; every block is checked from the definition
and its leg count compared with c(m) = ceil((2+sqrt2)(2m+1)/4) (exact integer test)."""
import sys
sys.dont_write_bytecode = True
from lift import lift, to_legs, in_frame, from_legs
from family import check
from emcheck import cfloor
# base blocks (labels), found by framesat.py (CP-SAT) and checked here from the definition and for the frame
BASES = {
    (0, 0, 1): [(3, 1, 2)],                                   # offset 0: one leg of length 3
    (1, 2, 1): [(6, 2), (8, 3, 5), (7, 4)],
    (2, 4, 1): [(9, 3), (12, 4), (10, 5, 8), (13, 6), (11, 7)],
    (3, 4, 2): [(12, 4, 11), (15, 5, 10), (17, 6), (16, 7), (14, 8), (13, 9)],
}
def base(m, E, O):
    return from_legs(m, BASES[(m, E, O)])
if __name__ == "__main__":
    levels = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    for b in [(0, 0, 1), (1, 2, 1), (2, 4, 1), (3, 4, 2)]:
        m = b[0]; sig, tip = base(*b)
        assert in_frame(m, sig, tip) and check(m, to_legs(m, sig, tip)) is None
        print("base", b, "legs:", to_legs(m, sig, tip))
        for _ in range(levels):
            m, sig, tip = lift(m, sig, tip)
            L = to_legs(m, sig, tip); k = len(L); O = len(tip); E = k - O
            ok = check(m, L) is None and in_frame(m, sig, tip)
            print(f"   m={m} E={E} O={O} k={k} c(m)={cfloor(m)} block {'OK' if ok else 'FAIL'}")
