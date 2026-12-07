"""Solve a translation template symbolically: piece lengths as functions of n, Q (e fixed)."""
import sympy as sp, sys
def solve_tpl(tpl, e):
    k, img, oL, oE, oH = tpl
    n, Q = sp.symbols('n Q')
    l = sp.symbols('l0:%d' % k)
    lo = 2*Q + 1 + 2*e
    B = {'L': (lo, Q), 'E': (2*Q + 2, n - 2*Q), 'H': (2*n + 2 - (lo + 2*Q - 2), Q)}
    D = [1 + sum(l[:t]) for t in range(k)]
    I = [None]*k
    for pos, t in enumerate(img): I[t] = 1 + sum(l[u] for u in img[:pos])
    eqs = [sp.Eq(sum(l), n)]
    for nm, od in (('L', oL), ('E', oE), ('H', oH)):
        st, ln = B[nm]; cur = st
        for t in od:
            eqs.append(sp.Eq(D[t] + I[t], cur)); cur = cur + 2*l[t]
        eqs.append(sp.Eq(cur, st + 2*ln))
    sol = sp.solve(eqs, l, dict=True)
    return sol, D, I, l
if __name__ == "__main__":
    tpl = eval(sys.argv[1])
    for e in (0, 1):
        sol, D, I, l = solve_tpl(tpl, e)
        print("e =", e, sol)
        for s in sol:
            for t in range(tpl[0]):
                print(f"  piece {t}: start {sp.simplify(sp.sympify(D[t]).subs(s))}, len {sp.simplify(l[t].subs(s)) if l[t] in s else l[t]}, shift {sp.simplify(sp.sympify(I[t]-D[t]).subs(s))}")
