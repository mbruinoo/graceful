# quart.py: "reflected quarters" with dominoes: in quarter q (cells [s_q, e_q]) the domino
# (b, b+1), b odd, gets shift t = s_q + e_q + d_q - 2b, i.e. its minimum is reflected about the
# quarter's centre (images stay in the quarter).  Shifts in quarter q are = s_q+e_q+d_q+2 (mod 4).
# Dominoes within distance rad of a quarter boundary are left free.
import sys, itertools
from win import solve_win


def qb(J):
    N = 2 * J
    return [(q * N // 4 + 1, (q + 1) * N // 4) for q in range(4)]


def pins(J, ds, rad, g=1):
    k = (J - 1) // 2; P = {}; ts = {}
    for (s, e), d in zip(qb(J), ds):
        for b in range(s + rad + (s + rad + 1) % 2, e - rad - g + 1, 2):
            if b % 2 == 0: continue
            t = s + e + d - 2 * b
            if t in (0, 1) or abs(t) > k: continue
            if t in ts: return None
            ts[t] = b; P[b] = P[b + g] = t
    if len(set(x + t for x, t in P.items())) != len(P): return None
    if any(not (0 <= x + t <= 2 * J) or x + t == 1 for x, t in P.items()): return None
    return P


if __name__ == "__main__":
    J = int(sys.argv[1]); rad = int(sys.argv[2]); secs = float(sys.argv[3]); g = int(sys.argv[4]); noII = len(sys.argv) > 5
    for ds in itertools.product(range(-2, 3), repeat=4):
        res = [(sum(qb(J)[q]) + ds[q] + 2) % 4 for q in range(4)]
        if len(set(res)) != 4: continue
        P = pins(J, ds, rad, g)
        if P is None: continue
        r, dt = solve_win(J, P, secs, noII=noII)
        print(ds, len(P), r if isinstance(r, str) else "SAT", round(dt, 1), flush=True)
