"""Check the twelve existence rows of PROOF.md section 4, hole by hole.

For every row and every p from its first value to PMAX, compute from the README
definition (Spiral Lemma, section 13) the side (L low / H high / C core), the
facing label and the shadow of each hole, and compare with the closed forms in
the PROOF.md table; then check the whole deal from the definition (labels 0..m
once, lengths 1..m once, lengths decreasing outward on every leg).

Usage: python3 -B rows_check.py [PMAX]
"""
import sys

# row: name, m(p), pmin, side-exception p-values (sides not checked there), and for each
# hole (role, label(p), side, facing(p), shadow(p), which length the shadow is)
ROWS = [
    ("A L=1(3)", lambda q: 3*q+1, 2, [
        ("a", lambda q: 3*q,   "H", lambda q: 0,   lambda q: 3*q,   "a"),
        ("b", lambda q: 3*q+1, "H", lambda q: 0,   lambda q: 3*q+1, "b"),
        ("c", lambda q: 2*q,   "H", lambda q: q-1, lambda q: q+1,   "e")]),
    ("B L=0(3)", lambda q: 3*q, 2, [
        ("a", lambda q: 3*q,   "H", lambda q: 0,   lambda q: 3*q,   "a"),
        ("b", lambda q: 3*q-1, "H", lambda q: 0,   lambda q: 3*q-1, "b"),
        ("c", lambda q: 2*q-1, "H", lambda q: q-1, lambda q: q,     "e")]),
    ("C L=1(5)", lambda p: 5*p+4, 1, [
        ("a", lambda p: p+1,   "L", lambda p: 4*p+3, lambda p: 3*p+2, "e"),
        ("b", lambda p: 5*p+4, "H", lambda p: 0,     lambda p: 5*p+4, "b"),
        ("c", lambda p: 2*p+2, "L", lambda p: 3*p+3, lambda p: p+1,   "a")]),
    ("D L=3(5)", lambda p: 5*p+6, 0, [
        ("a", lambda p: 3*p+3, "H", lambda p: 2*p+1, lambda p: p+2,   "e"),
        ("b", lambda p: 5*p+6, "H", lambda p: 0,     lambda p: 5*p+6, "b"),
        ("c", lambda p: 4*p+4, "H", lambda p: p+1,   lambda p: 3*p+3, "a")]),
    ("E L=2(5)", lambda p: 5*p+5, 1, [
        ("a", lambda p: 5*p+5, "H", lambda p: 0,     lambda p: 5*p+5, "a"),
        ("b", lambda p: 3*p+2, "H", lambda p: 2*p+1, lambda p: p+1,   "e"),
        ("c", lambda p: 4*p+3, "H", lambda p: p+1,   lambda p: 3*p+2, "b")]),
    ("F L=1(7)", lambda p: 7*p+4, 1, [
        ("a", lambda p: 7*p+4, "H", lambda p: 0,     lambda p: 7*p+4, "a"),
        ("b", lambda p: 3*p+2, "L", lambda p: 4*p+3, lambda p: p+1,   "e"),
        ("c", lambda p: 2*p+1, "L", lambda p: 5*p+3, lambda p: 3*p+2, "b")]),
    ("G L=2(9)", lambda p: 9*p+5, 1, [
        ("a", lambda p: 5*p+2, "H", lambda p: 4*p+1, lambda p: p+1,   "e"),
        ("b", lambda p: 7*p+3, "H", lambda p: 2*p+1, lambda p: 5*p+2, "a"),
        ("c", lambda p: 8*p+4, "H", lambda p: p+1,   lambda p: 7*p+3, "b")]),
    ("H L=3(11)", lambda p: 11*p+6, 0, [
        ("a", lambda p: 9*p+4,  "H", lambda p: 2*p+1, lambda p: 7*p+3, "b"),
        ("b", lambda p: 7*p+3,  "H", lambda p: 4*p+1, lambda p: 3*p+2, "e"),
        ("c", lambda p: 10*p+5, "H", lambda p: p+1,   lambda p: 9*p+4, "a")]),
    ("I L=5(11)", lambda p: 11*p+8, 1, [
        ("a", lambda p: 3*p+2, "L", lambda p: 8*p+7, lambda p: 5*p+5, "b"),
        ("b", lambda p: 5*p+5, "L", lambda p: 6*p+6, lambda p: p+1,   "e"),
        ("c", lambda p: 4*p+4, "L", lambda p: 7*p+6, lambda p: 3*p+2, "a")]),
    ("J L=8(11)", lambda p: 11*p, 1, [
        ("a", lambda p: 5*p+1, "L", lambda p: 6*p+2, lambda p: p+1,   "e"),
        ("b", lambda p: 3*p,   "L", lambda p: 8*p+1, lambda p: 5*p+1, "a"),
        ("c", lambda p: 4*p+1, "L", lambda p: 7*p+1, lambda p: 3*p,   "b")]),
    ("K L=4(13)", lambda p: 13*p+7, 1, [
        ("a", lambda p: 3*p+2, "L", lambda p: 10*p+6, lambda p: 7*p+4, "b"),
        ("b", lambda p: 7*p+4, "H", lambda p: 6*p+3,  lambda p: p+1,   "e"),
        ("c", lambda p: 8*p+5, "H", lambda p: 5*p+3,  lambda p: 3*p+2, "a")]),
    ("M L=9(13)", lambda p: 13*p+12, 0, [
        ("a", lambda p: 9*p+9, "H", lambda p: 4*p+4,   lambda p: 5*p+5, "b"),
        ("b", lambda p: 5*p+5, "L", lambda p: 8*p+8,   lambda p: 3*p+3, "e"),
        ("c", lambda p: 2*p+2, "L", lambda p: 11*p+11, lambda p: 9*p+9, "a")]),
]
# rows also valid at a smaller p, where some holes are core holes (checked as deals only)
EXTRA = {"I L=5(11)": [0], "K L=4(13)": [0]}


def facing(m, holes):
    X = [x for x in range(m + 1) if x not in holes]
    nlo = (len(X) + 1) // 2
    Lo, Hi = X[:nlo], X[nlo:]
    out = {}
    for h in holes:
        if h < Lo[-1]:
            j = sum(1 for x in Lo if x < h)
            out[h] = ("L", Hi[-j])
        elif h > Hi[0]:
            j = sum(1 for x in Hi if x > h)
            out[h] = ("H", X[j])
        else:
            out[h] = ("C", Lo[-1])
    return out


def deal_ok(m, a, b, c):
    X = [x for x in range(m + 1) if x not in (a, b, c)]
    leg, i, j = [0], 1, len(X) - 1
    while i <= j:
        if len(leg) % 2:
            leg.append(X[j]); j -= 1
        else:
            leg.append(X[i]); i += 1
    legs = [leg, [0, a], [0, b, c]]
    labels = sorted(x for lg in legs for x in lg[1:]) + [0]
    if sorted(labels) != list(range(m + 1)):
        return False
    lens = []
    for lg in legs:
        ls = [abs(lg[t + 1] - lg[t]) for t in range(len(lg) - 1)]
        if any(ls[t + 1] >= ls[t] for t in range(len(ls) - 1)):
            return False
        lens += ls
    return sorted(lens) == list(range(1, m + 1))


PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 300
allok = True
for name, mf, pmin, holes in ROWS:
    bad = []
    for p in range(pmin, PMAX + 1):
        m = mf(p)
        H = {role: f(p) for role, f, *_ in holes}
        a, b, c = H["a"], H["b"], H["c"]
        e = abs(c - b)
        lens = {"a": a, "b": b, "e": e}
        F = facing(m, (a, b, c))
        for role, f, side, fac, shd, which in holes:
            h = f(p)
            if F[h] != (side, fac(p)) or abs(h - fac(p)) != shd(p) or shd(p) != lens[which]:
                bad.append((p, role))
        if not deal_ok(m, a, b, c):
            bad.append((p, "deal"))
    for p in EXTRA.get(name, []):
        m = mf(p)
        H = {role: f(p) for role, f, *_ in holes}
        if not deal_ok(m, H["a"], H["b"], H["c"]):
            bad.append((p, "deal"))
    print("%-10s p = %d..%d (L = %d..): problems %s" % (name, min([pmin] + EXTRA.get(name, [])), PMAX,
                                                         mf(min([pmin] + EXTRA.get(name, []))) - 3, bad[:5]))
    allok &= not bad
print("ALL OK" if allok else "PROBLEM")
