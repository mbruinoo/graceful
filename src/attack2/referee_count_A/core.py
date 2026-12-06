# Referee count_A: own checker for core data (README Lemma 22.1), written from the README text.
# Core format (same as stored certificates): list of stems [path c_1..c_A, leaves [[same_side, coord], ...], delta].
# delta may be None (M = q = 1 data without (P)).
import json


def sides(A):
    """side of c_k: True = top (k odd)."""
    return {k: (k % 2 == 1) for k in range(1, A + 1)}


def hyp(J, A, q, core, needP=True):
    """Return dict of hypothesis -> bool, plus derived quantities."""
    hub_top = A % 2 == 1
    tops, bots, same_len, colen = [], [], [], []
    O = True
    for path, leaves, d in core:
        c = [0] + list(path)
        for k in range(1, A + 1):
            (tops if k % 2 else bots).append(c[k])
            colen.append(c[k - 1] + c[k])
            if k >= 3 and not c[k] > c[k - 2]:
                O = False
        h = c[A]
        for same, f in leaves:
            ftop = hub_top if same else (not hub_top)
            (tops if ftop else bots).append(f)
            if same:
                same_len.append(abs(h - f))
            else:
                colen.append(h + f)
                if not f > c[A - 1]:
                    O = False
    s = len(same_len)
    T = len(tops); B = J * (A + q) - T; K = J * (A + q) - s
    r = {}
    r["T"] = sorted(tops) == list(range(T))
    r["B"] = sorted(bots) == list(range(1, B + 1))
    r["S"] = sorted(same_len) == list(range(1, s + 1))
    r["K"] = sorted(colen) == list(range(K))
    r["O"] = O
    if needP:
        ds = [d for _, _, d in core]
        nxt = [p[-1] + d for p, _, d in core]
        r["P"] = sorted(ds) == list(range(s + 1, s + J + 1)) and \
            sorted(nxt) == (list(range(T, T + J)) if hub_top else list(range(B + 1, B + J + 1)))
    r.update(s=s, nT=T, nB=B, nK=K)
    return r


def updown(core):
    """U = total length of leaves above hub, Dn = below (same-side leaves only), n = #opposite."""
    U = Dn = 0
    for path, leaves, d in core:
        h = path[-1]
        for same, f in leaves:
            if same:
                if f > h: U += f - h
                else: Dn += h - f
    return U, Dn


def tree_ok(J, A, q, core, M):
    """Build S(J,A,M) via Lemma 22.1 and test: labels 0..m once, lengths 1..m once, shape, decrease."""
    m = J * (A + M); R = M - q; hub_top = A % 2 == 1
    lab = lambda c, top: m - c if top else c
    labs = [0]; edges = []  # (parent, child)
    kids = {}
    for path, leaves, d in core:
        prev = 0
        for k, c in enumerate(path, 1):
            v = lab(c, k % 2 == 1); edges.append((prev, v)); labs.append(v); prev = v
        hub = prev
        for same, f in leaves:
            v = lab(f, hub_top if same else not hub_top); edges.append((hub, v)); labs.append(v)
        for t in range(R):
            v = lab(path[-1] + d + J * t, hub_top); edges.append((hub, v)); labs.append(v)
    if sorted(labs) != list(range(m + 1)): return False
    L = {}
    for p, ch in edges: L[ch] = abs(p - ch)
    if sorted(L.values()) != list(range(1, m + 1)): return False
    par = {ch: p for p, ch in edges}
    for ch, p in par.items():
        if p != 0 and not L[ch] < L[p]: return False
    return True


def load(path):
    out = []
    for line in open(path):
        C = json.loads(line)
        if "core" in C:
            out.append((C["J"], C["A"], C["q"], C["core"]))
        else:  # certs_m1 format: stems (u1,b2,u3,b4,f), one-sided, no delta
            core = [[[u1, b2, u3, b4], [[True, f]], None] for (u1, b2, u3, b4, f) in C["stems"]]
            out.append((C["J"], 4, 1, core))
    return out
