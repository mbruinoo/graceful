# dcc.py: the DCC (offset 2) bottom pairing and its classes.
#   (1,2) domino, P = {3,4,5}, (6,8), then for m >= 1:
#   D_m = (6m+3, 6m+4),  L_m = (6m+1, 6m+6),  S_m = (6m+5, 6m+8),  up to the end; Q = 2J-1.
import sys
from chain2 import mkpairs
from chain import solve
pairs = mkpairs("DCC", 2)
def classify(b, l):
    if (b, l) in ((1, 2), (6, 8)): return ("X", b)
    if l - b == 1 and b % 6 == 3: return ("D", (b - 3) // 6)
    if l - b == 5 and b % 6 == 1: return ("L", (b - 1) // 6)
    if l - b == 3 and b % 6 == 5: return ("S", (b - 5) // 6)
    return ("?", (b, l))
if __name__ == "__main__":
    for J in [int(x) for x in sys.argv[1].split(",")]:
        print(J, [p for p in pairs(J) if classify(*p)[0] in "X?"])
        r, dt = solve(J, float(sys.argv[2]), pairs_fn=pairs)
        if isinstance(r, str): print(J, r); continue
        rows = {}
        for t, p in r.items():
            if len(p) != 2: continue
            c, m = classify(*p); rows.setdefault(c, []).append((m, t))
        for c in "DLS":
            print("  ", c, " ".join(f"{t}" for m, t in sorted(rows.get(c, []))))
