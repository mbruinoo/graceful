# qpat.py: reflected quarters with a periodic bottom pattern.
# pattern "DC": D = (4j+3, 4j+4), L = (4j+1, 4j+6); in quarter q with cells [s, e] both classes get
# shift t = s + e + d_q - 2b (b = the minimum).  Residues: L = c-2, D = c+2 (mod 8), c = s+e+d_q.
import sys, itertools
from win import solve_win

PATS = {"DC": [(1, 5), (3, 1)], "C": [(1, 3)], "D": [(1, 1)]}


def qb(J):
    N = 2 * J
    return [(q * N // 4 + 1, (q + 1) * N // 4) for q in range(4)]


def pins(J, pat, ds, rad):
    k = (J - 1) // 2; P = {}; ts = set()
    per = 2 * len(PATS[pat])
    for (s, e), d in zip(qb(J), ds):
        for beta, g in PATS[pat]:
            for b in range(1, 2 * J + 1):
                if b % per != beta % per or b < s + rad or b + g > e - rad: continue
                t = s + e + d - 2 * b
                if t in (0, 1) or abs(t) > k: continue
                if t in ts: return None
                ts.add(t); P[b] = P[b + g] = t
    if len(set(x + t for x, t in P.items())) != len(P): return None
    if any(not (0 <= x + t <= 2 * J) or x + t == 1 for x, t in P.items()): return None
    return P


if __name__ == "__main__":
    J = int(sys.argv[1]); pat = sys.argv[2]; rad = int(sys.argv[3]); secs = float(sys.argv[4]); noII = len(sys.argv) > 5
    seen = 0
    for ds in itertools.product(range(-3, 4), repeat=4):
        P = pins(J, pat, ds, rad)
        if P is None: continue
        r, dt = solve_win(J, P, secs, noII=noII)
        if r != "INF": print(ds, len(P), r if isinstance(r, str) else "SAT", round(dt, 1), flush=True)
        seen += 1
    print("tried", seen)
