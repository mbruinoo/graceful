"""Referee Q: own checker for README 22 core data and the quantities of
anyA/REPORT.md sections 1-2.  core = list of (path[c1..cA], leaves[(same,coord)], delta)."""
import json
from fractions import Fraction as F

def hub_top(A):           # w_A on top iff A odd
    return A % 2 == 1

def check(J, A, q, core):
    """Return None if hypotheses T,B,S,K,P,O hold, else a string."""
    assert len(core) == J
    top, bot, same_len, co, dlt, hubside = [], [], [], [], [], []
    s = sum(1 for p, L, d in core for (sm, x) in L if sm)
    for p, L, d in core:
        if len(p) != A or len(L) != q: return "shape"
        c = [0] + list(p)
        for k in range(1, A + 1):
            (top if k % 2 else bot).append(c[k])
            co.append(c[k - 1] + c[k])
        h = c[A]
        for sm, x in L:
            ontop = hub_top(A) if sm else not hub_top(A)
            (top if ontop else bot).append(x)
            if sm: same_len.append(abs(h - x))
            else: co.append(h + x)
            if not sm and not x > c[A - 1]: return "O-leaf"
        for k in range(3, A + 1):
            if not c[k] > c[k - 2]: return "O-path"
        dlt.append(d); hubside.append(h + d)
    T = len(top); B = J * (A + q) - T; K = J * (A + q) - s
    if sorted(top) != list(range(T)): return "T"
    if sorted(bot) != list(range(1, B + 1)): return "B"
    if sorted(same_len) != list(range(1, s + 1)): return "S"
    if sorted(co) != list(range(K)): return "K"
    if sorted(dlt) != list(range(s + 1, s + J + 1)): return "P-delta"
    nxt = list(range(T, T + J)) if hub_top(A) else list(range(B + 1, B + J + 1))
    if sorted(hubside) != nxt: return "P-next"
    return None

def quantities(J, A, q, core):
    s = sum(1 for p, L, d in core for (sm, x) in L if sm)
    n = J * q - s
    Dn = sum(p[-1] - x for p, L, d in core for sm, x in L if sm and x < p[-1])
    X = sum(x for p, L, d in core for sm, x in L if not sm)
    H = sum(p[-1] for p, L, d in core for sm, x in L if not sm)
    return dict(s=s, n=n, Dn=Dn, X=X, H=H)

def report_formula_4Dn(J, A, n, X, H):
    if A % 2 == 0:
        return F(A * J * (J - 1), 2) + A * J * n - F(n * (n - 1), 2) + X - 3 * H
    return F(A * J * (J - 1), 2) + n * ((A + 2) * J - 4) - F(n * (n - 1), 2) + X - 3 * H

def S(x, y):  # sum of integers in [x, y]
    return 0 if y < x else (x + y) * (y - x + 1) // 2

def derived_4Dn(J, A, q, n, X, H):
    """4Dn from the four sums, written out in the referee report (no simplification)."""
    a = A // 2; s = q * J - n
    if A % 2 == 0:
        T = a * J + n; B = a * J + s; K = A * J + n; Sh = a * J * J
    else:
        T = (a + 1) * J + s; B = a * J + n; K = A * J + n; Sh = J * ((a + 1) * J - 1)
    if A % 2 == 0:
        return s * (s + 1) - B * (B + 1) + F(K * (K - 1), 2) - T * (T - 1) + (2 * q + 1) * Sh + X - 3 * H
    return s * (s + 1) - T * (T - 1) + F(K * (K - 1), 2) - B * (B + 1) + (2 * q + 1) * Sh + X - 3 * H

def load(paths):
    out = []
    for pth in paths:
        for line in open(pth):
            d = json.loads(line)
            core = [(tuple(p), [(bool(sm), x) for sm, x in L], dl) for p, L, dl in d["core"]]
            out.append((pth.split('/')[-1], d["J"], d["A"], d["q"], core))
    return out

STORED = ["../explore/stems3/certs_A3.jsonl", "../explore/stems3/certs_A3q1.jsonl",
          "../explore/stems3/certs_A4.jsonl", "../referee_stems_M/certs_A3q1_mixed.jsonl"]
