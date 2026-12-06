# rules.py -- explicit rows (no search) for Theorems U.5-U.7, and the size-vector rules.
from collections import Counter
from lib import shifts

def hub_by_shift(C):
    t = shifts(C); assert len(set(t)) == len(t)
    return {v: i for i, v in enumerate(t)}

# ---- odd J (all shifts 2h, h in [-k, k]) ----
def W(H, a):
    """window row: reversal of [1, 2a+1]; hub of half-shift h gets sigma = a+1-h, pi = a+1+h."""
    return [(H[2 * h], a + 1 - h, a + 1 + h) for h in range(-a, a + 1)]

def P21(a):
    """Lemma 21.4 punctured interval [-a, a] minus 0 on [1, 2a]: list of (t, sigma, pi)."""
    return [(t, t, 2 * t) for t in range(1, a + 1)] + [(t, t + 2 * a + 1, 2 * t + 2 * a + 1) for t in range(-a, 0)]

def Q(H, a):
    """doubled punctured row: (P_a, P_a) interleaved on [1, 4a]; each hub 0 < |h| <= a twice."""
    out = []
    for t, s, p in P21(a):
        out.append((H[2 * t], 2 * s - 1, 2 * p - 1)); out.append((H[2 * t], 2 * s, 2 * p))
    return out

def odd_rule(sizes, q, k):
    """Theorem U.6 rule. Returns (e0, [f_1..f_k], list of (kind, a)) or None."""
    cnt = Counter(sizes)
    odd = [v for v, c in cnt.items() if c % 2]
    if len(odd) != 1 or min(sizes) < q: return None
    c = odd[0]; cnt[c] -= 1
    pairs = sorted([v for v, n in cnt.items() for _ in range(n // 2)], reverse=True)
    assert len(pairs) == k
    e0 = c - q; f = [p - q for p in pairs] + [0]
    rows = []
    for a in range(1, k + 1):
        D = f[a - 1] - f[a]
        rows += [("W", a)] * (D % 2) + [("Q", a)] * (D // 2)
    w0 = e0 - sum(1 for r in rows if r[0] == "W")
    if w0 < 0: return None
    rows += [("W", 0)] * w0
    return e0, f[:-1], rows

def odd_rows(C, rows):
    H = hub_by_shift(C)
    return [W(H, a) if kind == "W" else Q(H, a) for kind, a in rows]

def odd_window_rule(sizes):
    """Theorem U.5: sorted distinct sizes v1 > ... > vr; n1 odd and n2..nr even."""
    vs = sorted(set(sizes), reverse=True); cnt = Counter(sizes)
    return cnt[vs[0]] % 2 == 1 and all(cnt[v] % 2 == 0 for v in vs[1:])

# ---- even J skeleton (shifts: odd values in [-(J-1), J-1] with -1, 3 replaced by 0, 2) ----
def Qe(H, a):
    """modified reversal of [1, 2a], a >= 2; displacements = window of radius 2a-1 of the skeleton shifts."""
    rho = {x: 2 * a + 1 - x for x in range(1, 2 * a + 1)}
    rho[a - 1], rho[a], rho[a + 1], rho[a + 2] = a + 1, a, a + 2, a - 1
    return [(H[rho[x] - x], x, rho[x]) for x in range(1, 2 * a + 1)]

def even_window_rule(sizes):
    vs = sorted(set(sizes), reverse=True); N = 0; cnt = Counter(sizes)
    for v in vs:
        N += cnt[v]
        if not (N == 1 or (N % 2 == 0 and N >= 4)): return False
    return True

def even_rows(C, sizes, q=2):
    """Theorem U.7 rows: hubs sorted by |shift| get sizes in decreasing order; rows = nested windows."""
    H = hub_by_shift(C); J = C["J"]
    vs = sorted(set(sizes), reverse=True); cnt = Counter(sizes)
    rows = []; N = 0
    for i, v in enumerate(vs):
        N += cnt[v]; nxt = vs[i + 1] if i + 1 < len(vs) else q
        rows += [[(H[0], 1, 1)] if N == 1 else Qe(H, N // 2)] * (v - nxt)
    return rows

# ---- Theorem U.6*: half-space groups (odd J, all shifts even) ----
def Rv(n):
    """reversal of [1, n]: list of (t, sigma, pi)."""
    return [(n + 1 - 2 * x, x, n + 1 - x) for x in range(1, n + 1)]

def star_rule(sizes, q, k):
    """Returns (g1, g2): two lists of half-space pieces, or None. Pieces: ('P', a), ('R', n), ('Z',)."""
    from itertools import product
    cnt = Counter(sizes)
    odd = [v for v, c in cnt.items() if c % 2]
    if len(odd) != 1 or min(sizes) < q: return None
    c = odd[0]; cnt[c] -= 1
    f = sorted([v - q for v, n in cnt.items() for _ in range(n // 2)], reverse=True) + [0]
    e0 = c - q
    base1, base2, O = [], [], []
    for a in range(1, k + 1):
        D = f[a - 1] - f[a]
        base1 += [("P", a)] * (D // 2); base2 += [("P", a)] * (D // 2)
        if D % 2: O.append(a)
    size = lambda g: sum(2 * p[1] if p[0] == "P" else p[1] if p[0] == "R" else 1 for p in g)
    best = None
    for lab in product(range(4), repeat=len(O)):      # 0: P to g1, 1: P to g2, 2: window R_{a+1}|R_a, 3: R_a|R_{a+1}
        nw = sum(1 for x in lab if x >= 2)
        if nw > e0: continue
        g1, g2 = list(base1), list(base2)
        for a, x in zip(O, lab):
            if x == 0: g1.append(("P", a))
            elif x == 1: g2.append(("P", a))
            elif x == 2: g1.append(("R", a + 1)); g2.append(("R", a))
            else: g1.append(("R", a)); g2.append(("R", a + 1))
        spare = e0 - nw
        diff = size(g1) - size(g2)
        # put z1 zeros in g1, spare - z1 in g2 so that diff + 2 z1 - spare in {0, 1} or {0, -1}
        for z1 in range(spare + 1):
            dd = diff + z1 - (spare - z1)
            if dd in (0, 1, -1):
                g1b = g1 + [("Z",)] * z1; g2b = g2 + [("Z",)] * (spare - z1)
                return (g1b, g2b) if dd >= 0 else (g2b, g1b)
    return None

def piece_rows(p):
    if p[0] == "P": return P21(p[1])
    if p[0] == "R": return Rv(p[1])
    return [(0, 1, 1)]

def interleave(C, g1, g2):
    """half-space groups -> full-space assignment (hub, sigma, pi); g1 on odd positions, g2 on even."""
    H = hub_by_shift(C); out = []
    for g, par in ((g1, 1), (g2, 0)):
        off = 0
        for p in g:
            rr = piece_rows(p)
            for t, s, pi in rr:
                out.append((H[2 * t], 2 * (s + off) - par, 2 * (pi + off) - par))
            off += len(rr)
    return out

# ---- cores with consecutive shifts (consec_cores.jsonl): the Theorem 21.5 argument verbatim ----
def F21(r):
    """Lemma 21.4 full interval [-r, r] on [1, 2r+1]: list of (t, sigma, pi)."""
    return [(t, t + 1, 2 * t + 1) for t in range(0, r + 1)] + [(t, t + 2 * r + 2, 2 * t + 2 * r + 2) for t in range(-r, 0)]

def consec_rows(C, sizes):
    """Nested intervals as in Thm 21.5; None if the rule does not apply."""
    H = hub_by_shift(C); q = C["q"]
    if min(sizes) < q: return None
    vs = sorted(set(sizes), reverse=True); cnt = Counter(sizes)
    rows = []; N = 0; prev_odd = False
    for i, v in enumerate(vs):
        N += cnt[v]; nxt = vs[i + 1] if i + 1 < len(vs) else q
        if N % 2 == 0 and prev_odd: return None
        prev_odd = N % 2 == 1
        row = F21((N - 1) // 2) if N % 2 else P21(N // 2)
        if any(t not in H for t, s, p in row): return None
        rows += [[(H[t], s, p) for t, s, p in row]] * (v - nxt)
    return rows
