"""Independent referee code for topblock3/REPORT.md (written from the report text only).

  python3 -B ref.py fam 300     explicit CP families: CP check + both frames checked from the definition
  python3 -B ref.py solve 25    own CP-SAT solver for CP(m,s), every s, both frames, m <= N
  python3 -B ref.py lines 300   which explicit k-lines hold for which m
  python3 -B ref.py splits 6    split bound T >= m + k/2 on all blocks (small m,k) found by CP-SAT enumeration
"""
import sys


# ---------- the definition ----------
def valid_block(m, legs):
    k = len(legs)
    labels = [u for u, v in legs] + [v for u, v in legs]
    if sorted(labels) != list(range(m + 1, m + 2 * k + 1)):
        return False
    ds = sorted(abs(v - u) for u, v in legs)
    if ds != sorted(v for u, v in legs):
        return False
    return all(abs(v - u) < u for u, v in legs)


# ---------- CP ----------
def cp_target(h, s):
    n = 2 * h + 1 - s
    c = n + 1
    excl = set(range(c - s + 1, c + s, 2))
    return n, set(range(c - h, c + h + 1)) - excl


def is_cp(h, s, sig):  # sig: dict or list indexed 1..n (list with dummy 0)
    n, T = cp_target(h, s)
    vals = [sig[i] for i in range(1, n + 1)]
    if sorted(vals) != list(range(1, n + 1)):
        return False
    sums = [i + sig[i] for i in range(1, n + 1)]
    return len(set(sums)) == n and set(sums) == T


# ---------- frame (legs B, W, C) ----------
def frame(m, t, P, f, g, sig):
    w0 = 3 * m + 1 + t
    legs = []
    for i in range(1, t + 1):
        legs.append((w0 + m + i + f[i], m + i))
    for e in P:
        legs.append((2 * m + 1 + t + e - g[e], w0 + e))
    for i in range(1, 2 * m + 2 - t):
        legs.append((2 * m + 2 * t + i + sig[i], m + t + i))
    return legs


def lower(m, s, sig):
    t = s
    P = list(range(m + 2 - t, m + t + 1, 2))
    f = {i: m + t + 2 - 2 * i for i in range(1, t + 1)}
    g = {m - t + 2 * j: j for j in range(1, t + 1)}
    return frame(m, t, P, f, g, sig)


def upper(m, s, sig):
    a = m - s
    t = m + 1 + a
    P = list(range(1, a + 1)) + list(range(a + 1, 2 * m + 2 - a, 2)) + list(range(2 * m + 2 - a, 2 * m + 2))
    assert len(P) == t == len(set(P))
    g = {j + sig[j] - a - 1: j for j in range(1, t + 1)}
    f = {i: sig[t + 1 - i] - i + m + 1 for i in range(1, t + 1)}
    core = {i: i for i in range(1, s + 1)}
    return frame(m, t, P, f, g, core)


# ---------- explicit CP families ----------
def rot(h):  # s = 0
    n = 2 * h + 1
    return {i: (i + h + 1 if i <= h else i - h) for i in range(1, n + 1)}


def ident(n):
    return {i: i for i in range(1, n + 1)}


def zigzag(xs, sig):  # Lemma B on progression xs (len >= 3)
    L = len(xs)
    ev = list(range(0, L, 2))
    od = list(range(1, L, 2))
    cyc = ev + od[::-1]  # x0 -> x2 -> ... -> top even -> top odd -> ... -> x1 -> x0
    for a, b in zip(cyc, cyc[1:] + cyc[:1]):
        sig[xs[a]] = xs[b]


def boust(h):  # s = h-1, n = h+2
    n = h + 2
    sig = {}
    zigzag(list(range(1, n + 1)), sig)
    return sig


def bq(h, s):
    q = h + 1 - s
    n = h + q
    Q = q // 2
    r = q if q % 2 else q - 1
    if Q == 0:
        return ident(n)
    if (n - Q) % r or n - Q < 2 * r:
        return None
    sig = ident(n)
    for a in range(1, Q + 1):
        zigzag(list(range(a, n - Q + a + 1, r)), sig)
    return sig


def pieces(tab):
    sig = {}
    for lo, hi, fn in tab:
        for i in range(lo, hi + 1):
            sig[i] = fn(i)
    return sig


def s1(h):
    if h % 2 == 0:
        p = h // 2
        return pieces([(1, p, lambda i: i + 2 * p), (p + 1, p + 1, lambda i: p),
                       (p + 2, 2 * p + 1, lambda i: i + 2 * p - 1),
                       (2 * p + 2, 3 * p, lambda i: i - 2 * p - 1), (3 * p + 1, 4 * p, lambda i: i - 2 * p)])
    p = (h - 1) // 2
    return pieces([(1, p, lambda i: i + 2 * p + 1), (p + 1, p + 1, lambda i: p + 1),
                   (p + 2, 2 * p + 2, lambda i: i + 2 * p),
                   (2 * p + 3, 3 * p + 2, lambda i: i - 2 * p - 2), (3 * p + 3, 4 * p + 2, lambda i: i - 2 * p - 1)])


def s2(h):
    if h % 2 == 0:
        p = h // 2
        return pieces([(1, p - 2, lambda i: i + 2 * p + 1), (p - 1, p - 1, lambda i: p + 2),
                       (p, p + 1, lambda i: i), (p + 2, 2 * p + 1, lambda i: i + 2 * p - 2),
                       (2 * p + 2, 2 * p + 2, lambda i: 2 * p + 1),
                       (2 * p + 3, 3 * p + 1, lambda i: i - 2 * p - 2),
                       (3 * p + 2, 4 * p - 1, lambda i: i - 2 * p + 1)])
    p = (h - 1) // 2
    return pieces([(1, p, lambda i: i + 2 * p + 4), (p + 1, p + 3, lambda i: i - 1),
                   (p + 4, p + 5, lambda i: i - 6), (p + 6, 2 * p + 2, lambda i: i + 2 * p - 1),
                   (2 * p + 3, 2 * p + 5, lambda i: i - 1), (2 * p + 6, 3 * p + 2, lambda i: i - 2 * p - 5),
                   (3 * p + 3, 4 * p + 1, lambda i: i - 2 * p)])


def safe_cp(h, s, sig):
    try:
        return sig is not None and is_cp(h, s, sig)
    except (KeyError, IndexError):
        return False


def check_both(m, s, sig, bad, tag):
    ks = set()
    if s >= 1:
        L = lower(m, s, sig)
        if len(L) != 2 * m + 1 + s or not valid_block(m, L):
            bad.append((tag, m, s, "lower"))
        else:
            ks.add(len(L))
    if s <= m:
        U = upper(m, s, sig)
        if len(U) != 4 * m + 2 - s or not valid_block(m, U):
            bad.append((tag, m, s, "upper"))
        else:
            ks.add(len(U))
    return ks


def fam(N):
    bad, s2fail, cpbad = [], [], []
    full = []
    lines = {}
    for m in range(1, N + 1):
        ks = set()
        cands = [("rot", 0, rot(m)), ("ident_h", m, ident(m + 1)), ("ident_h1", m + 1, ident(m)),
                 ("s1", 1, s1(m))]
        if m >= 1:
            cands.append(("boust", m - 1, boust(m)))
        sig2 = None
        try:
            sig2 = s2(m)
        except Exception:
            pass
        if safe_cp(m, 2, sig2) and m + 1 >= 2:
            cands.append(("s2", 2, sig2))
        else:
            s2fail.append(m)
        for s in range(0, m + 2):
            b = bq(m, s)
            if b is not None:
                cands.append(("bq", s, b))
        for tag, s, sig in cands:
            if not safe_cp(m, s, sig):
                cpbad.append((tag, m, s))
                continue
            got = check_both(m, s, sig, bad, tag)
            ks |= got
            if tag != "bq":
                lines.setdefault(tag, set()).add(m)
        if ks >= set(range(2 * m + 2, 4 * m + 3)):
            full.append(m)
        if any(k < 2 * m + 2 or k > 4 * m + 2 for k in ks):
            bad.append(("range", m))
    print("frame/definition failures:", bad[:10], len(bad))
    print("CP failures (excluding s2 handled separately):", cpbad[:10], len(cpbad))
    print("s2 table fails for h in", s2fail)
    print("explicit (incl. BQ) fills band for m in", full)
    print("bq s-values for m=40:", sorted(s for s in range(42) if bq(40, s) is not None))


# ---------- own CP-SAT solver ----------
def cp_solve(h, s):
    from ortools.sat.python import cp_model
    n, T = cp_target(h, s)
    M = cp_model.CpModel()
    x = {i: M.NewIntVar(1, n, f"x{i}") for i in range(1, n + 1)}
    dom = cp_model.Domain.FromValues(sorted(T))
    y = {}
    for i in range(1, n + 1):
        y[i] = M.NewIntVarFromDomain(dom, f"y{i}")
        M.Add(y[i] == x[i] + i)
    M.AddAllDifferent(list(x.values()))
    M.AddAllDifferent(list(y.values()))
    S = cp_model.CpSolver()
    S.parameters.num_workers = 2
    S.parameters.max_time_in_seconds = 120
    st = S.Solve(M)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None
    return {i: S.Value(x[i]) for i in range(1, n + 1)}


def solve(N):
    bad, none = [], []
    for m in range(1, N + 1):
        ks = set()
        for s in range(0, m + 2):
            sig = cp_solve(m, s)
            if sig is None or not is_cp(m, s, sig):
                none.append((m, s))
                continue
            ks |= check_both(m, s, sig, bad, "solver")
        ok = ks == set(range(2 * m + 2, 4 * m + 3))
        print(m, "band filled" if ok else "BAND NOT FILLED", flush=True)
    print("unsolved CP:", none, "frame failures:", bad)


# ---------- split bound (dead end 7) ----------
def is_split(m, legs, T):
    for u, v in legs:
        x = abs(v - u)
        a, b, c = (v, x, u) if u == v + x else (u, x, v)
        if (a > T) + (b > T) != (c > T):
            return False
    return True


def all_blocks(m, k, limit=200000):
    from ortools.sat.python import cp_model
    lab = range(m + 1, m + 2 * k + 1)
    M = cp_model.CpModel()
    # leg l: outer label v_l, inner u_l; d_l = |u-v|; {d} = {v}
    # encode: outer indicator o[z], partner p[z] for outer z, and "d of z" via matching
    o = {z: M.NewBoolVar("") for z in lab}
    M.Add(sum(o.values()) == k)
    e = {}  # e[z,w]: outer z has inner w
    for z in lab:
        for w in lab:
            if w != z and abs(w - z) < w and (w - z) != 0:
                e[z, w] = M.NewBoolVar("")
    for z in lab:
        M.Add(sum(e[z, w] for w in lab if (z, w) in e) == o[z])
        M.Add(sum(e[w, z] for w in lab if (w, z) in e) == 1 - o[z])
        # z is a difference iff outer: number of legs with |u-v| == z equals o[z]
        M.Add(sum(var for (a, b), var in e.items() if abs(a - b) == z) == o[z])
    S = cp_model.CpSolver()
    S.parameters.enumerate_all_solutions = True
    S.parameters.num_workers = 1
    out = []

    class CB(cp_model.CpSolverSolutionCallback):
        def on_solution_callback(self):
            out.append([(w, z) for (z, w), var in e.items() if self.Value(var)])
            if len(out) >= limit:
                self.StopSearch()
    S.Solve(M, CB())
    return out


def splits(Mmax):
    viol = 0
    for m in range(1, Mmax + 1):
        for k in range(2 * m + 1, 2 * m + 5):
            if m >= 3 and k > 2 * m + 3:
                continue
            Bs = all_blocks(m, k)
            nb = 0
            for L in Bs:
                assert valid_block(m, L)
                for T in range(m, m + 2 * k + 1):
                    if is_split(m, L, T):
                        nb += 1
                        if 2 * (T - m) < k:
                            viol += 1
                            print("VIOLATION", m, k, T, L)
            print(f"m={m} k={k}: {len(Bs)} blocks, {nb} (block,split) pairs", flush=True)
    # frame blocks from explicit families, m<=40: list nontrivial splits
    for m in range(1, 41):
        for s, sig in [(0, rot(m)), (1, s1(m)), (m, ident(m + 1)), (m + 1, ident(m))]:
            for L in ([lower(m, s, sig)] if s >= 1 else []) + ([upper(m, s, sig)] if s <= m else []):
                k = len(L)
                Ts = [T for T in range(m + 1, m + 2 * k) if is_split(m, L, T)]
                if any(2 * (T - m) < k for T in Ts):
                    viol += 1
                if Ts and m <= 6:
                    print(f"  frame m={m} s={s} k={k} splits {Ts}")
    print("split-bound violations:", viol)




def lines(N):
    """Which k-lines does the explicit (non-BQ) set give, for every m <= N?"""
    miss = {}
    for m in range(1, N + 1):
        ks = set()
        c = [(0, rot(m)), (1, s1(m)), (m, ident(m + 1)), (m + 1, ident(m)), (m - 1, boust(m))]
        if m not in (1, 2, 3, 5):
            c.append((2, s2(m)))
        for s, sig in c:
            assert is_cp(m, s, sig)
            ks |= check_both(m, s, sig, [], "")
        for name, k, need in [("2m+2", 2*m+2, True), ("2m+3", 2*m+3, m != 5), ("3m", 3*m, m >= 2),
                              ("3m+1", 3*m+1, True), ("3m+2", 3*m+2, True), ("3m+3", 3*m+3, True),
                              ("4m", 4*m, m >= 2 and m != 5), ("4m+1", 4*m+1, True), ("4m+2", 4*m+2, True)]:
            if (k in ks) != need:
                miss.setdefault(name, []).append((m, k in ks))
    print("deviations from predicted line domains:", miss or "none")


if __name__ == "__main__":
    cmd, N = sys.argv[1], int(sys.argv[2])
    {"fam": fam, "solve": solve, "splits": splits, "lines": lines}[cmd](N)
