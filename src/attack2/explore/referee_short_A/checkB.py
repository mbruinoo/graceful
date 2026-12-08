# Claim B: transfer/REPORT.md item 4. x a removable leaf on u, v = 2x - u a vertex: moving x to v
# gives a graceful placement with the same core. Every graceful tree placement, m <= M.
import sys; from common import *
M = int(sys.argv[1]) if len(sys.argv) > 1 else 8
cnt = bad = norecv = 0
for m in range(2, M + 1):
    for E in all_placements(m):
        c = None
        for x in range(m + 1):
            if not removable(m, E, x): continue
            (u,) = [a + b - x for a, b in E if x in (a, b)]
            v = 2 * x - u
            if not (0 <= v <= m): norecv += 1; continue
            E2 = [e for e in E if x not in e] + [(x, v)]
            c = c or core(m, E)
            cnt += 1
            ok = graceful(m, E2) and removable(m, E2, x) and core(m, E2) == c \
                 and sorted(map(sorted, remove(m, E, x))) == sorted(map(sorted, remove(m, E2, x)))
            if not ok:
                bad += 1; print('BAD', m, E, x, u, v)
print(f'single-leaf move: m<= {M}: {cnt} moves, {bad} bad; {norecv} removable leaves with no second receiver')
