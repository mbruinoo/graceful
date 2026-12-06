# Claim 3: a3two/REPORT.md item 1: an A = 3 core (q = 2) with s same-side (top) leaves needs s >= (J-1)/2.
# Own generic CP-SAT model; decide feasibility per s near the bound, verify every core found.
import sys
import sat, core as C
out = lambda *a: print(*a, flush=True)
TL = float(sys.argv[1]) if len(sys.argv) > 1 else 60
cases = [(J, 2, s) for J in range(3, 10) for s in range(0, (J - 1) // 2 + 3)]
if len(sys.argv) > 2:
    cases = [tuple(map(int, c.split(","))) for c in sys.argv[2:]]
for J, q, s in cases:
    m, st, d, info = sat.build(J, 3, q, s)
    name, core = sat.solve(m, st, d, tl=TL)
    msg = ""
    if core:
        h = C.hyp(J, 3, q, core)
        ok = all(h[k] for k in "TBSKOP") and all(C.tree_ok(J, 3, q, core, M) for M in (q, q + 1, q + 3))
        u1 = sorted(p[0] for p, _, _ in core)
        msg = f"core ok={ok} s={h['s']} sum(u1)={sum(u1)}"
    out(f"J={J} q={q} s={s} bound (J-1)/2={(J-1)/2} allowed={2*s >= J-1}: {name} {msg}")
