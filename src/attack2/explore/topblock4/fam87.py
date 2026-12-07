import sys, json, itertools
from famsearch import solve_ends, to_family, valid
c, s, N = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
YS = [int(x) for x in sys.argv[5].split(",")] if len(sys.argv) > 5 else [-1, 0, 1]
gs = [int(x) for x in sys.argv[4].split(',')]
for J0, J1 in sorted(itertools.product(range(0, 7), repeat=2), key=lambda p: (sum(p), p)):
    for g in gs:
        for beta in range(-3, 4):
            for y0 in YS:
                r = solve_ends(c, s, beta, g, J0, J1, N, time=15, y0=y0)
                if r is None: continue
                if r == 'unknown': print('unknown', J0, J1, g, beta, y0, flush=True); continue
                legs, bb = r
                F = to_family(legs, bb, N, c, s, beta, g, J0, J1, y0)
                good = [n for n in range(1, 100) if valid(F, n)]
                n0 = min([x for x in good if all(y in good for y in range(x, 100))], default=None)
                print(f"J0={J0} J1={J1} g={g} beta={beta} y0={y0}: valid n>={n0}", flush=True)
                if n0 is not None and n0 < N:
                    print("FAMILY", json.dumps(F), flush=True); sys.exit()
