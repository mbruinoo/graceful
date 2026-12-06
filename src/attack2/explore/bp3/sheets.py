# sheets.py: riffle skeletons for a periodic bottom pattern with two classes (period 4 cells):
#   class X_j = (4j + beta_X, 4j + beta_X + g_X).
# "centre" class: t = cC - 2j (all j); "outer" class: t = cL - 2j (j < h), cU - 2j (j >= h).
# Free near the anchors.  Filter by flow2, then solve the windows with B = B0.
import sys, itertools
from flow2 import feasible
from winB import solve_winB

CL = {"D": (3, 1), "L": (1, 5), "A": (1, 3), "B": (3, 3)}


def pins(J, cen, out, cC, cL, cU, rad, anchors, dh=0, swap=False):
    k = (J - 1) // 2; P = {}; ts = set(); h = (k + 1) // 2 + dh
    def okc(cells):
        return all(min(abs(c - a * k) for a in anchors) > rad for c in cells) and min(cells) >= 7 and max(cells) <= 2 * J - 2
    for j in range(0, k + 2):
        c1, c2 = (cen, out) if (not swap or j < h) else (out, cen)
        for cls, cfun in ((c1, lambda j: cC - 2 * j), (c2, lambda j: (cL if j < h else cU) - 2 * j)):
            b, g = CL[cls]; cells = (4 * j + b, 4 * j + b + g); t = cfun(j)
            if not okc(cells) or t in (0, 1) or abs(t) > k: continue
            if t in ts: return None
            ts.add(t)
            for c in cells: P[c] = t
    ims = [x + t for x, t in P.items()]
    if len(set(ims)) != len(ims) or any(y < 0 or y > 2 * J or y == 1 for y in ims): return None
    return P


if __name__ == "__main__":
    J = int(sys.argv[1]); rad = int(sys.argv[2]); secs = float(sys.argv[3])
    k = (J - 1) // 2; nf = 0
    for cen, out in (("D", "L"), ("L", "D")):
        for anchors in ((0, 2, 4), (0, 1, 2, 3, 4)):
            for dC, dL, dU in itertools.product(range(-4, 5), repeat=3):
                if (dL - dU) % 2: continue
                P = pins(J, cen, out, k + dC, dL, 2 * k + dU, rad, anchors)
                if P is None: continue
                ok, g = feasible(J, P)
                if not ok: continue
                nf += 1
                r, dt = solve_winB(J, P, secs)
                print(cen, out, anchors, dC, dL, dU, len(P), r if isinstance(r, str) else "SAT", round(dt, 1), flush=True)
    print("flow-feasible", nf)
