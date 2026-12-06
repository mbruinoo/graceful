"""Try to break the impossibility claims with Q's own CP-SAT model."""
import sys, time; sys.path.insert(0, '.')
from qcore import *
from qsat import build, solve
which = sys.argv[1]; TL = float(sys.argv[2]) if len(sys.argv) > 2 else 60
def run(tag, J, A, q, n, **kw):
    r = build(J, A, q, n, **kw)
    if r is None: print(tag, J, A, q, n, "n/a"); return
    m, ex = r; t = time.time()
    solver, st = solve(m, TL, workers=3)
    msg = ""
    if st in ("OPTIMAL", "FEASIBLE"):
        core = ex(solver); e = check(J, A, q, core); Q = quantities(J, A, q, core)
        msg = f"check={e} Dn={Q['Dn']} core={core}"
    print(tag, f"J={J} A={A} q={q} n={n}", st, "%.1fs" % (time.time() - t), msg, flush=True)

def p228(J, A):   # Theorem 22.8 path continued: layer 1 reversed, others in order
    out = []
    for j in range(J):
        c = [J - 1 - j]
        for k in range(2, A + 1): c.append((k - 1) * J + j - c[-1])
        out.append(c)
    return out

if which == "same":       # (a),(b): all leaves on the hub's side
    for A, Js, qs in [(12, [2, 3], [1, 2]), (13, [2, 3], [1]), (11, [2, 3, 4], [1]),
                      (3, [2, 3, 4, 5, 6, 7], [1, 2]), (5, [2, 3, 4, 5], [1]), (6, [2, 3], [1, 2]), (2, [2, 3, 6, 7], [1, 2])]:
        for J in Js:
            for q in qs: run("same", J, A, q, 0)
elif which == "pat":
    for A, J, qs in [(8, 5, [2, 3]), (6, 5, [2, 3]), (12, 5, [2])]:
        for q in qs:
            for n in range(0, J * q + 1): run(f"pat22.8", J, A, q, n, paths=p228(J, A))
elif which == "patcheck":   # sanity: the 22.8 pattern at A=4 must be feasible
    run("pat22.8", 5, 4, 2, 0, paths=p228(5, 4)); run("pat22.8", 7, 4, 2, 0, paths=p228(7, 4))
elif which == "oddlayers":
    for A in (3, 5):
        for J in (2, 3, 4):
            for q in (1, 2):
                for n in range(0, J * q + 1): run("layers", J, A, q, n, layers=True)
elif which == "evenlayers":
    for J in (3, 4, 5): run("layers", J, 4, 2, 0, layers=True)
