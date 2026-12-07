"""Observation run: the unified frame (topblock3) gives a top block for every 1 <= t <= 2m+1
(k = 2m+1+t) for m in a range, with the three small subproblems G1, G2, G3 solved by CP-SAT.
P = comb(t) for t <= m+1, P = P_up(m, t-m-1) for t > m+1.  Each block re-checked from the definition."""
import sys, time
sys.path.insert(0, "../topblock2")
from check import check
from gframe import g1, g2, g3, legs
from upper import P_up
def comb(m, t): return set(range(m+2-t, m+1+t, 2))
def P_of(m, t): return comb(m, t) if t <= m+1 else set(P_up(m, t-m-1))
if __name__ == "__main__":
    m0, m1 = int(sys.argv[1]), int(sys.argv[2])
    for m in range(m0, m1+1):
        t0 = time.time(); fails = []
        for t in range(1, 2*m+2):
            P = P_of(m, t)
            r1 = g1(m, t, P); r2 = g2(m, t, P); r3 = g3(m, t, P)
            if any(r in (None, "?") for r in (r1, r2, r3)): fails.append((t, [r in (None, "?") for r in (r1, r2, r3)])); continue
            assert check(m, 2*m+1+t, legs(m, t, P, r1, r2, r3)) is True
        print(f"m={m} k=2m+2..4m+2 frame blocks: {'all found' if not fails else 'FAILS ' + str(fails)}  ({time.time()-t0:.0f}s)", flush=True)
