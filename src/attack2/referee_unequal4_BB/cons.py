from mylib import *
from collections import Counter

def apply_rows(J, core, rows):
    """rows: list of lists of (stem idx, sigma, pi) local to the row; rows laid on consecutive blocks.
    Returns dealt list [(stem, coord)] with coord = 4J + offset + pi; also sanity: sigma, pi bijections of each row."""
    dealt = []; off = 0
    for row in rows:
        n = len(row)
        assert sorted(x[1] for x in row) == list(range(1, n + 1)), "sigma not bijection"
        assert sorted(x[2] for x in row) == list(range(1, n + 1)), "pi not bijection"
        for (i, sg, pi) in row:
            dealt.append((i, 4 * J + off + pi))
        off += n
    return dealt

def groups(sizes):
    c = Counter(sizes); vs = sorted(c, reverse=True)
    return vs, [c[v] for v in vs]

# ---------------- Theorem U.5 -----------------
def build_U5(J, sizes):
    """odd J>=5. sizes: multiset len J, all >=2. returns (core, dealt) or None if hypotheses fail."""
    k = (J - 1) // 2
    vs, ns = groups(sizes)
    if min(sizes) < 2: return None
    if ns[0] % 2 == 0 or any(n % 2 for n in ns[1:]): return None
    core = odd_core(J)
    rows = []; N = 0
    for j, v in enumerate(vs):
        N += ns[j]; a = (N - 1) // 2
        nxt = vs[j + 1] if j + 1 < len(vs) else 2
        hs = list(range(-a, a + 1))
        for _ in range(v - nxt):
            rows.append([(h + k, a + 1 - h, a + 1 + h) for h in hs])
    return core, apply_rows(J, core, rows)

# ---------------- Theorem U.6 -----------------
def piece_P(a):
    out = []
    for t in range(1, a + 1): out.append((t, t, 2 * t))
    for t in range(-a, 0): out.append((t, t + 2 * a + 1, 2 * t + 2 * a + 1))
    return out
def piece_R(n):  # reversal of [1,n]; values n+1-2i
    return [(n + 1 - 2 * i, i, n + 1 - i) for i in range(1, n + 1)]
def piece_Z(): return [(0, 1, 1)]

def u6_data(J, sizes):
    k = (J - 1) // 2
    vs, ns = groups(sizes)
    odd = [v for v, n in zip(vs, ns) if n % 2]
    if len(odd) != 1 or min(sizes) < 2: return None
    c = odd[0]
    rest = list(sizes); rest.remove(c)
    rest.sort(reverse=True)
    p = [rest[2 * i] for i in range(k)]
    assert all(rest[2 * i] == rest[2 * i + 1] for i in range(k))
    return k, c, p

def find_split(p, c):
    """search splits of O into (Ow,O1,O2) per hypothesis of U.6; returns (Ow,O1,O2) or None"""
    k = len(p)
    pp = p + [2]
    O = [a for a in range(1, k + 1) if (pp[a - 1] - pp[a]) % 2 == 1]
    import itertools
    if len(O) <= 11:
        for assign in itertools.product((0, 1, 2), repeat=len(O)):
            Ow = [a for a, t in zip(O, assign) if t == 0]
            O1 = [a for a, t in zip(O, assign) if t == 1]
            O2 = [a for a, t in zip(O, assign) if t == 2]
            if len(Ow) <= c - 2 and 2 * abs(sum(O1) - sum(O2)) <= c - 1:
                return Ow, O1, O2
        return None
    # large: greedy; Ow = up to c-2 largest-first fill then balance rest by number partition greedy
    Ow = O[:] if len(O) <= c - 2 else None
    if Ow is not None: return Ow, [], []
    rest = sorted(O, reverse=True)
    Ow = rest[:c - 2]; rem = rest[c - 2:]
    O1, O2 = [], []
    for a in rem:
        (O1 if sum(O1) <= sum(O2) else O2).append(a)
    if 2 * abs(sum(O1) - sum(O2)) <= c - 1: return Ow, O1, O2
    return None

def build_U6(J, sizes, split=None):
    d = u6_data(J, sizes)
    if d is None: return None
    k, c, p = d
    pp = p + [2]
    Delta = {a: pp[a - 1] - pp[a] for a in range(1, k + 1)}
    if split is None: split = find_split(p, c)
    if split is None: return None
    Ow, O1, O2 = split
    e0 = c - 2
    assert len(Ow) <= e0
    Y = [[], []]  # lists of pieces (each piece list of (h,sigma,pi))
    sizeY = [0, 0]
    def put(i, piece): Y[i].append(piece); sizeY[i] += len(piece)
    for a in range(1, k + 1):
        for _ in range(Delta[a] // 2):
            put(0, piece_P(a)); put(1, piece_P(a))
    for a in O1: put(0, piece_P(a))
    for a in O2: put(1, piece_P(a))
    # windows and spare Z: each contributes +-1 at our choice
    diff = sizeY[0] - sizeY[1]
    items = [("w", a) for a in Ow] + [("z", None)] * (e0 - len(Ow))
    # choose signs: need diff + sum(s) in {-1,0,1}, s_i = +-1
    n = len(items)
    # number of +1's: x, s = 2x - n; want |diff + 2x - n| <= 1
    xs = [x for x in range(n + 1) if abs(diff + 2 * x - n) <= 1]
    if not xs: return "BALANCE_FAIL"
    x = xs[0]
    for idx, (kind, a) in enumerate(items):
        plus = idx < x
        if kind == "w":
            big, small = piece_R(a + 1), piece_R(a)
            if plus: put(0, big); put(1, small)
            else: put(0, small); put(1, big)
        else:
            if plus: put(0, piece_Z())
            else: put(1, piece_Z())
    s0, s1 = sum(len(q) for q in Y[0]), sum(len(q) for q in Y[1])
    assert abs(s0 - s1) <= 1, (s0, s1)
    # larger on odd positions
    big, small = (0, 1) if s0 >= s1 else (1, 0)
    row = []
    def lay(pieces, odd):
        off = 0
        for piece in pieces:
            for (h, sg, pi) in piece:
                S_ = 2 * (off + sg) - (1 if odd else 0)
                P_ = 2 * (off + pi) - (1 if odd else 0)
                row.append((h + k, S_, P_))
            off += len(piece)
    lay(Y[big], True); lay(Y[small], False)
    # sanity: displacement = 2h
    for (j, S_, P_) in row: assert P_ - S_ == 2 * (j - k)
    core = odd_core(J)
    dealt = apply_rows(J, core, [row])
    # hub sizes: assign. verify sizes multiset
    cnt = Counter(i for i, _ in dealt)
    got = sorted(2 + cnt.get(j, 0) for j in range(J))
    assert got == sorted(sizes), (got, sorted(sizes))
    return core, dealt

# ---------------- Theorem U.7 -----------------
def skeleton_shift_set(J):
    S = set(range(-(J - 1), J, 2)); S -= {-1, 3}; S |= {0, 2}
    return S

def Q_perm(a):
    """modified reversal of [1,2a]: returns list rho[1..2a]"""
    rho = {x: 2 * a + 1 - x for x in range(1, 2 * a + 1)}
    rho[a - 1] = a + 1; rho[a] = a; rho[a + 1] = a + 2; rho[a + 2] = a - 1
    return rho

def build_U7(J, sizes, core):
    vs, ns = groups(sizes)
    if min(sizes) < 2: return "NEED_V2"
    N = 0; rows = []
    byshift = {c[3] - 2 * J: i for i, c in enumerate(core)}
    S = skeleton_shift_set(J)
    chain = []
    for j, v in enumerate(vs):
        N += ns[j]
        if N == 1: U = [0]; rowspec = ("one",)
        elif N % 2 == 0 and N >= 4: rowspec = ("Q", N // 2)
        else: return None
        nxt = vs[j + 1] if j + 1 < len(vs) else 2
        for _ in range(v - nxt):
            if rowspec[0] == "one": rows.append([(byshift[0], 1, 1)])
            else:
                a = rowspec[1]; rho = Q_perm(a)
                row = []
                for x in range(1, 2 * a + 1):
                    t = rho[x] - x
                    assert t in byshift, ("shift missing", t)
                    row.append((byshift[t], x, rho[x]))
                rows.append(row)
    return core, apply_rows(J, core, rows)

def sizes_of(core, dealt, q=2):
    cnt = Counter(i for i, _ in dealt)
    return [len(core[i][4]) + cnt.get(i, 0) for i in range(len(core))]

def full_check(J, sizes_expected, core, dealt):
    edges, m = build_edges(J, core, dealt)
    err = check_placement(J, sizes_expected, edges, m)
    return err
