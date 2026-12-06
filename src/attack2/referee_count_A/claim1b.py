# Claim 1 (d), (e), (f): A = 4, q = 1, M = 1 (no (P)).
import sys
from m1model import solve, check_tree, updown
R = range
out = lambda *a: print(*a, flush=True)
TL = float(sys.argv[1]) if len(sys.argv) > 1 else 30
part = sys.argv[2] if len(sys.argv) > 2 else "def"

if "d" in part:
    out("== (d) n top leaves at [2J, 2J+n-1], co-lengths [4J, 4J+n-1], layers 0,1 exact")
    for J in R(3, 10):
        for n in R(0, 4):
            for O in (True, False):
                T = list(R(0, 2 * J + n)); Bs = list(R(1, 3 * J - n + 1))
                name, st = solve(J, T, Bs, n=n, layers=(0, 1), O=O, oppcells=list(R(2 * J, 2 * J + n)),
                                 oppco=list(R(4 * J, 4 * J + n)), tl=TL)
                if st:
                    U, Dn = updown(J, st, n); N = J - n
                    hubs = [x[3] for x in st[J - n:]]
                    out(J, n, "O" if O else "noO", name, "tree" if check_tree(J, st, n) else "-", "U", U,
                        "pred", N * (N + 1) // 2 - J * (J - 1) // 2, "Dn", Dn, "pred", J * (J - 1) // 2, "opp hubs", hubs)
                else: out(J, n, "O" if O else "noO", name)

if "e" in part:
    out("== (e) hook: top set [0,2J-2] + {2J-1+s}, layers 0,1 exact; report U vs J+3s/2 and J+5s/2")
    for J in R(3, 10):
        for s in R(1, 5):
            for O in (True, False):
                T = list(R(0, 2 * J - 1)) + [2 * J - 1 + s]
                Bs = [b for b in R(1, 3 * J + 2) if b != 3 * J + 1 - s]
                name, st = solve(J, T, Bs, layers=(0, 1), O=O, tl=TL)
                if st:
                    U, Dn = updown(J, st, 0)
                    out(J, s, "O" if O else "noO", name, "tree" if check_tree(J, st, 0) else "-", "U", U,
                        "J+3s/2", J + 1.5 * s, "J+5s/2", J + 2.5 * s)
                else: out(J, s, "O" if O else "noO", name)
    out("== (e') same, all four layers exact")
    for J in R(3, 10):
        for s in (2, 4):
            T = list(R(0, 2 * J - 1)) + [2 * J - 1 + s]
            Bs = [b for b in R(1, 3 * J + 2) if b != 3 * J + 1 - s]
            name, st = solve(J, T, Bs, layers=(0, 1, 2, 3), O=False, tl=TL)
            if st:
                U, Dn = updown(J, st, 0); out(J, s, name, "U", U, "J+5s/2", J + 2.5 * s)
            else: out(J, s, name)

if "f" in part:
    out("== (f) b2 = all odd numbers below 2J (one-sided, (O), no (P))")
    def odd(m, V):
        for x in V["b2"]: m.AddModuloEquality(1, x, 2); m.Add(x <= 2 * len(V["b2"]) - 1)
    for J in R(3, 13):
        T = list(R(0, 2 * J)); Bs = list(R(1, 3 * J + 1))
        name, st = solve(J, T, Bs, extra=odd, tl=TL)
        out(J, name, st if st else "")
    out("== (f) same without (O)")
    for J in R(3, 13):
        T = list(R(0, 2 * J)); Bs = list(R(1, 3 * J + 1))
        name, st = solve(J, T, Bs, extra=odd, O=False, tl=TL)
        out(J, name, st if st else "")
