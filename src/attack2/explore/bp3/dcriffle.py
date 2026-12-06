# dcriffle.py: B = B0, pairs in the DC pattern  D_j = (4j+3, 4j+4),  L_j = (4j+1, 4j+6);
# riffle skeleton: D-sheet halving into the centre (t = cD - 2j), L-sheet halving outward
# (t = cL - 2j for j < h, t = cU - 2j for j >= h, h ~ k/2).  Pairs near the anchors are free.
import sys, itertools
from winB import solve_winB


def pins(J, cD, cL, cU, rad, anchors=(0, 2, 4), dh=0):
    k = (J - 1) // 2; P = {}; ts = set(); h = (k + 1) // 2 + dh
    def ok(cells):
        return all(min(abs(c - a * k) for a in anchors) > rad for c in cells) and min(cells) >= 7 and max(cells) <= 2 * J
    def put(cells, t):
        if t in (0, 1) or abs(t) > k or t in ts: return False
        ts.add(t)
        for c in cells: P[c] = t
        return True
    for j in range(0, k + 2):
        c = (4 * j + 3, 4 * j + 4)
        if ok(c) and not put(c, cD - 2 * j) and (cD - 2 * j) in ts and cD - 2 * j not in (0, 1) and abs(cD - 2 * j) <= k: return None
        c = (4 * j + 1, 4 * j + 6)
        t = cL - 2 * j if j < h else cU - 2 * j
        if ok(c) and not put(c, t) and t in ts and t not in (0, 1) and abs(t) <= k: return None
    ims = [x + t for x, t in P.items()]
    if len(set(ims)) != len(ims) or any(y < 0 or y > 2 * J or y == 1 for y in ims): return None
    return P


if __name__ == "__main__":
    J = int(sys.argv[1]); rad = int(sys.argv[2]); secs = float(sys.argv[3])
    anchors = tuple(float(a) for a in sys.argv[4].split(",")) if len(sys.argv) > 4 else (0, 2, 4)
    k = (J - 1) // 2; n = 0
    for dD, dL, dU, dh in itertools.product(range(-3, 4), range(-3, 4), range(-3, 4), (0,)):
        P = pins(J, k + dD, dL, 2 * k + dU, rad, anchors, dh)
        if P is None: continue
        n += 1
        r, dt = solve_winB(J, P, secs)
        if r not in ("INF", "PARTIAL", "BADPIN"): print(dD, dL, dU, dh, len(P), r if isinstance(r, str) else "SAT", round(dt, 1), flush=True)
    print("tried", n)
