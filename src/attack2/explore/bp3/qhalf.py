# qhalf.py: "half -> quarter" halving skeletons for B = B0.
# Bottom pattern with period 4 and two classes X_j = (4j + beta_X, 4j + beta_X + g_X).
# Domain half h (0: cells <= 2k, 1: cells > 2k); each (class, half) is a sheet sent by halving
# (t = c - 2j) onto an image quarter q (images ~ [qk, (q+1)k]); a layout is an assignment of the
# four sheets to the four quarters with half 0 -> quarters {0,1}, half 1 -> quarters {2,3}.
# Filters: image parity imbalance must be an allowed exception pattern; anchor-flow parity.
import sys, itertools
from flow2 import feasible, imbalance
from winB import solve_winB

PAT = {"C": {"A": (1, 3), "B": (3, 3)}, "DC": {"D": (3, 1), "L": (1, 5)}}


def pins(J, pat, layout, offs, rad):
    """layout: dict (cls, half) -> quarter; offs: dict (cls, half) -> small offset."""
    k = (J - 1) // 2; P = {}; ts = set(); anchors = (0, 1, 2, 3, 4)
    for (cls, hf), q in layout.items():
        beta, g = PAT[pat][cls]
        js = [j for j in range(0, k + 2) if (4 * j + beta <= 2 * k) == (hf == 0)]
        j0 = min(js)
        c = q * k - 2 * j0 - beta + offs[cls, hf]
        for j in js:
            cells = (4 * j + beta, 4 * j + beta + g); t = c - 2 * j
            if min(cells) < 7 or max(cells) > 2 * J - 2: continue
            if any(min(abs(x - a * k) for a in anchors) <= rad for x in cells): continue
            if t in (0, 1) or abs(t) > k: continue
            if t in ts: return None
            ts.add(t)
            for x in cells: P[x] = t
    ims = [x + t for x, t in P.items()]
    if len(set(ims)) != len(ims) or any(y < 0 or y > 2 * J or y == 1 for y in ims): return None
    return P


ALLOWED = set()
for qa in range(5):
    for sa in (0, 1):
        v = [0] * 5; v[0] -= 1; v[qa] += 1; v[sa] += 2; ALLOWED.add((tuple(v), qa))


if __name__ == "__main__":
    J = int(sys.argv[1]); pat = sys.argv[2]; rad = int(sys.argv[3]); secs = float(sys.argv[4])
    cls = sorted(PAT[pat]); n = 0
    for perm0 in itertools.permutations((0, 1)):
        for perm1 in itertools.permutations((2, 3)):
            layout = {(cls[0], 0): perm0[0], (cls[1], 0): perm0[1], (cls[0], 1): perm1[0], (cls[1], 1): perm1[1]}
            for o in itertools.product(range(-3, 4), repeat=4):
                offs = dict(zip(sorted(layout), o))
                P = pins(J, pat, layout, offs, rad)
                if P is None: continue
                dm, im = imbalance(J, P)
                iv = tuple(im[a] for a in range(5))
                qas = [qa for (v, qa) in ALLOWED if v == iv]
                if not qas: continue
                qas = [qa for qa in qas if feasible(J, P, qa)[0]]
                if not qas: continue
                n += 1
                r, dt = solve_winB(J, P, secs)
                print(layout, o, iv, qas, len(P), r if isinstance(r, str) else "SAT", round(dt, 1), flush=True)
    print("passed filters", n)
