"""Try backbones (beta, g) and end windows (J0, J1) for a family (c, s); print the first families found."""
import sys, json, itertools
from famsearch import solve_ends, to_family, valid
from core import check, is_split
c, s = int(sys.argv[1]), int(sys.argv[2]); N = int(sys.argv[3]) if len(sys.argv) > 3 else 30
want = int(sys.argv[4]) if len(sys.argv) > 4 else 1
found = 0
TL = float(sys.argv[5]) if len(sys.argv) > 5 else 20
for tot in range(0, 13):
    for J0 in range(0, tot+1):
        J1 = tot - J0
        for g in (1, 3, 5, 7, 9):
            for beta, y0 in itertools.product(range(-4, 5), range(-3, 4)):
                r = solve_ends(c, s, beta, g, J0, J1, N, time=TL, y0=y0)
                if r is None: continue
                if r == 'unknown': print('unknown', beta, g, J0, J1, flush=True); continue
                legs, bb = r
                F = to_family(legs, bb, N, c, s, beta, g, J0, J1, y0)
                good = [n for n in range(1, 120) if valid(F, n)]
                n0 = min([x for x in good if all(y in good for y in range(x, 120))], default=None)
                print(f"c={c} s={s} y0={y0} beta={beta} g={g} J0={J0} J1={J1}: table {len(F['table'])}, valid n>={n0}", flush=True)
                if n0 is not None and n0 <= N:
                    print("FAMILY", json.dumps(F), flush=True); found += 1
                    if found >= want: sys.exit()
