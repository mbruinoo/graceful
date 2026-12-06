"""Symbolic checks (i)-(iii) of the five tables, plus exact parameter ranges (iv)
where all block lengths are >= 0 / >= 1, and sign checks (no block straddles 0)."""
import sympy as sp
from families import FAMS

s, q = sp.symbols("s q", integer=True)

def eq(a, b): return sp.simplify(a - b) == 0

def chain(items, lo0, hi_end, step):
    """items = list of (lo, hi) in claimed order; check lo0, contiguity, end."""
    ok = eq(items[0][0], lo0) and eq(items[-1][1], hi_end)
    for (a, b), (c, d) in zip(items, items[1:]):
        ok &= eq(c, b + step)
    return ok

def order_at(blocks, key, pt):
    """Order the blocks by a numeric evaluation at a generic interior point."""
    return sorted(blocks, key=lambda B: sp.sympify(key(B)).subs(pt))

report = []
interior = {"A": {s: 7, q: 5}, "B": {s: 20, q: 3}, "C": {s: 40, q: 3},
            "D": {s: 31, q: 9}, "E": {s: 16, q: 13}}
for F, (fam, st, par) in FAMS.items():
    p, n, blocks = fam(s, q)
    pt = interior[F]
    msgs = []
    # (i) sources in table order partition [1,n]
    ok_src = chain([(B[2], B[3]) for B in blocks], 1, n, 1)
    # (ii) targets partition [1,n] (in the order found at an interior point), equal lengths
    tb = order_at(blocks, lambda B: B[4], pt)
    ok_tgt = chain([(B[4], B[5]) for B in tb], 1, n, 1)
    ok_len = all(eq(B[3] - B[2], B[5] - B[4]) for B in blocks)
    # (iii) values from the Block Lemma
    ok_val = True; signs = []
    for (nm, mk, sl, sh, tl, th, d, pr, vlo, vhi) in blocks:
        L = sh - sl + 1
        if mk == "D" and d == "rev":
            top, bot = (tl - sl) + (L - 1), (tl - sl) - (L - 1)
        elif mk == "A" and d == "tr":
            top, bot = 2*n + 1 - (sl + tl), 2*n + 1 - (sl + tl) - 2*(L - 1)
        else:
            raise SystemExit("unexpected block kind " + nm)
        pos = eq(bot, vlo) and eq(top, vhi)
        neg = eq(-top, vlo) and eq(-bot, vhi)
        if L == 1 or eq(L, 1):
            pos = pos or False
        ok_val &= (pos or neg)
        signs.append((nm, "+" if pos else ("-" if neg else "?"), sp.expand(bot), sp.expand(top)))
        # parity of the claimed range
        par_ok = all(((sp.sympify(vlo).subs({s: a, q: b})) % 2 == (1 if pr == "odd" else 0))
                     for a in range(0, 6) for b in range(1, 6))
        ok_val &= par_ok
    odd = [(B[8], B[9]) for B in order_at([B for B in blocks if B[7] == "odd"], lambda B: B[8], pt)]
    evn = [(B[8], B[9]) for B in order_at([B for B in blocks if B[7] == "even"], lambda B: B[8], pt)]
    ok_odd = chain(odd, 1, 2*q - 1, 2)
    ok_evn = chain(evn, 2, 2*p, 2)
    # (iv) exact parameter ranges where lengths >= 0 and >= 1 (q <= 300)
    lens = [sp.expand(B[3] - B[2] + 1) for B in blocks]
    print(f"Family {F}: p = {sp.expand(p)}, n = {sp.expand(n)}")
    print(f"  (i) sources partition [1,n]: {ok_src}")
    print(f"  (ii) targets partition [1,n]: {ok_tgt}, equal lengths: {ok_len}  target order: {[B[0] for B in tb]}")
    print(f"  (iii) Block-Lemma values match table (abs, with sign) and parity: {ok_val}")
    for nm, sg, bot, top in signs:
        print(f"      {nm}: signed values from {bot} to {top}; table range is {'the values' if sg=='+' else 'minus the values'}")
    print(f"  (iii) odds tile [1,2q-1]: {ok_odd}; evens tile [2,2p]: {ok_evn}")
    print(f"  block lengths: {lens}")
    mism0 = []; mism1 = []
    fl = sp.lambdify((s, q), lens)
    for qq in range(1, 301):
        for ss in range(0, 8*qq + 40):
            L = fl(ss, qq)
            ge0 = min(L) >= 0
            ge1 = min(L) >= 1
            stv = st(ss, qq)
            if ge0 != stv: mism0.append((ss, qq, ge0, stv))
            if ge1 != stv: mism1.append((ss, qq, ge1, stv))
    print(f"  stated range == (all lengths >= 0) for q<=300?  mismatches: {len(mism0)}; first: {mism0[:6]}")
    print(f"  stated range == (all lengths >= 1) for q<=300?  mismatches: {len(mism1)}; first: {mism1[:6]}")
