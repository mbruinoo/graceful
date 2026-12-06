"""Small checks on debts over all growth placements (labels 0..m).
  (a) per placement: max debt >= (max number of runs) - 1 ?
  (b) smallest placement whose debt time-intervals cross (an earlier debt closes while a later one is open,
      and the later one outlives it), and smallest whose missed sets are not laminar
  (c) debt at birth vs README Lemma 12 offset for across moves: debt = offset - holes passed over
Usage: python3 -B checks.py 11
"""
import sys
from twod import placements

def runs(S, m):
    r = 0
    for x in range(1, m):
        if x in S and (x - 1) not in S:
            r += 1
    return r

def analyse(n, report):
    m = n - 1
    bad_a = 0; tot = 0; first_cross = None; first_nonlam = None; offs = [0, 0]
    for P in placements(n):
        tot += 1
        S = set(range(1, m)); hist = [set(S)]
        for e in P[1:]:
            S = S - {e[2]}; hist.append(set(S))
        maxruns = max(runs(S_, m) for S_ in hist)
        def debt(e, S_):
            return sum(1 for s in S_ if s < e[0] or s > e[1])
        births = [debt(P[i], hist[i]) for i in range(m)]
        if max(births) < maxruns - 1:
            bad_a += 1
        close = []
        for i in range(m):
            c = i
            for t in range(i, m):
                if debt(P[i], hist[t]) > 0: c = t + 1
            close.append(c)
        ind = [i for i in range(m) if births[i] > 0]
        for i in ind:
            for j in ind:
                if i < j < close[i] < close[j] and first_cross is None:
                    first_cross = (P, i, j, close[i], close[j])
        if first_nonlam is None:
            for t in range(m):
                Ms = [frozenset(s for s in hist[t] if s < P[e][0] or s > P[e][1]) for e in range(t + 1)]
                Ms = [x for x in Ms if x]
                for A in Ms:
                    for B in Ms:
                        if A & B and not (A <= B or B <= A):
                            first_nonlam = (P, t, sorted(A), sorted(B))
        # (c) Lemma 12 offset check for across moves: before step i, main gap = longest run (leftmost on ties)
        for i in range(1, m):
            Sb = hist[i - 1]; x = P[i][2]; a, b = P[i][0], P[i][1]; y = a if b == x else b
            rr = []
            for z in range(1, m):
                if z in Sb and (z - 1) not in Sb:
                    w = z
                    while w in Sb: w += 1
                    rr.append((z, w - 1))
            g = max(rr, key=lambda r: (r[1] - r[0], -r[0]))
            if not (g[0] <= x <= g[1]): continue
            if not ((y > g[1] and x >= g[0]) or (y < g[0])): continue
            across = (y > g[1]) or (y < g[0])
            if not across: continue
            holes_passed = sum(1 for s in hist[i] if min(x, y) < s < max(x, y) and not (g[0] <= s <= g[1]))
            if y > g[1]:
                offset = y - (g[1] + 1)
            else:
                offset = (g[0] - 1) - y
            offs[0] += 1
            offs[1] += (births[i] == offset - holes_passed)
    report(f"n={n}: placements={tot}; max debt < max runs - 1 in {bad_a}")
    report(f"  across moves checked: {offs[0]}; debt at birth == (Lemma 12 offset) - (holes passed over) in {offs[1]}")
    if first_cross: report(f"  crossing debt intervals: build {[(a, b) for a, b, _ in first_cross[0]]}, brackets #{first_cross[1]},#{first_cross[2]} close at {first_cross[3]},{first_cross[4]}")
    if first_nonlam: report(f"  non-laminar missed sets: build {[(a, b) for a, b, _ in first_nonlam[0]]} at time {first_nonlam[1]}: {first_nonlam[2]} vs {first_nonlam[3]}")

if __name__ == "__main__":
    for a in sys.argv[1:]:
        analyse(int(a), print)
