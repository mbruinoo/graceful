# Claim 1: m1a4/REPORT.md section 2, identities for A = 4, q = 1 one-sided cores.
import sys, time
from m1model import solve, check_tree, updown
import sat, core as C

R = range
out = lambda *a: print(*a, flush=True)
TL = float(sys.argv[1]) if len(sys.argv) > 1 else 30

def std(J):
    return list(R(0, 2 * J)), list(R(1, 3 * J + 1))

# Opening claim: with (P), Up = J.  Generate cores with (P) by the generic model, several seeds.
out("== opening: one-sided A=4 q=1 with (P): Up == J")
for J in R(3, 11):
    for seed in R(3):
        m, st, d, _ = sat.build(J, 4, 1, J, fixed_sides="same")
        name, core = sat.solve(m, st, d, tl=TL, seed=seed)
        if core:
            h = C.hyp(J, 4, 1, core); U, Dn = C.updown(core)
            out(J, seed, name, all(h[k] for k in "TBSKOP"), "U", U, "Dn", Dn, "U==J", U == J, "Dn==J(J-1)/2", Dn == J * (J - 1) // 2)
        else: out(J, seed, name)

# (a) without (P): 2 Sb2 + Sh = 4J^2 and 2Dn = 1.5 Sh - 2J^2 - J.
out("== (a) no (P), random cores")
for J in R(3, 12):
    for seed in R(3):
        T, Bs = std(J)
        name, st = solve(J, T, Bs, tl=TL, seed=seed)
        if st:
            Sb2 = sum(x[1] for x in st); Sh = sum(x[3] for x in st); U, Dn = updown(J, st, 0)
            out(J, seed, check_tree(J, st, 0), "2Sb2+Sh==4J^2", 2 * Sb2 + Sh == 4 * J * J,
                "4Dn==3Sh-4J^2-2J", 4 * Dn == 3 * Sh - 4 * J * J - 2 * J, "U", U, "Sh", Sh)
        else: out(J, seed, name)

# (b) layers 0 and 1 exact (enough for the identity): Sh = 2J^2, Up = J.  (O) kept.
out("== (b) first two layers exact, no (P)")
for J in R(3, 12):
    T, Bs = std(J)
    name, st = solve(J, T, Bs, layers=(0, 1), tl=TL)
    if st:
        Sb2 = sum(x[1] for x in st); Sh = sum(x[3] for x in st); U, Dn = updown(J, st, 0)
        out(J, name, check_tree(J, st, 0), "Sb2", Sb2, "J^2", J * J, "Sh", Sh, "U", U)
    else: out(J, name)

# (c) all leaves below: Sh = 2J^2 + 4J/3, needs 3 | J.
out("== (c) all leaves below their hub, no (P)")
for J in R(3, 11):
    T, Bs = std(J)
    name, st = solve(J, T, Bs, below=True, tl=TL)
    if st:
        Sh = sum(x[3] for x in st)
        out(J, name, check_tree(J, st, 0), "Sh", Sh, "2J^2+4J/3", 2 * J * J + 4 * J / 3)
    else: out(J, name)
