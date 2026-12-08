"""proofcheck.py -- replay of band2/PROOF.txt exactly as written there.

The plan (PROOF.txt §5-§7) is built from the text: classes (O, E), the choice of x, the positions
of the even turns (a = floor((x-1)/2) on C positions, c' = ceil((x-1)/2) on R positions, any of
them), the words W_j of §5, the gadget of §7.  Then every move is performed on an explicit
placement and checked literally:
  * the crossing set of the current gap is exactly {r..m} for some r (Lemma IC), computed from
    the edge list;
  * the receiver label (g-r for V, g+r-1 for H) carries the intended arm vertex;
  * the label coordinates (b, t) predicted by the move table of §3 equal g-r and
    (g+r-1) - p - n_band, and b = p+1+y-r, t = r-x;
  * c is at label 0, the bottom block sits at 1..p, the top block is contiguous after the band;
  * the placement is graceful (lengths exactly 1..m) after every insertion;
and at the end: the tree is exactly D(beta; s) and each arm received s_i leaves.

Expected before running (written first): 0 failures everywhere, for every arrangement of the free
choices and for both excursion orders; the arithmetic of §6 gives kappa <= 1 for every (O, E) and
kappa = 0/1 exactly as the table in §6 says; mutating one move is caught unless the mutated build
gives the same labelled tree.

Usage: python3 proofcheck.py            (everything; about 2-4 minutes)
"""
import random
import sys


class Fail(Exception):
    pass


# --------------------------------------------------------------------------- §6 arithmetic
def classes(O, E):
    """Return dict describing the plan class for (O, E) per PROOF.txt §6/§7, or raise."""
    gad = (O == 0 and E % 4 == 3)
    Ep = E - 1 if gad else E
    if Ep == 0:
        x, lastrun = 0, None
    elif Ep % 2 == 1:
        x, lastrun = (Ep + 1) // 2, 0
    else:
        x, lastrun = Ep // 2, 2
    T = O + x
    delta = T % 2
    if Ep == 0:
        a = cp = 0
    elif O == 0:
        a, cp = (T - 1 + 1) // 2, (T - 1) // 2          # forced: every non-last position
    else:
        a, cp = (x - 1) // 2, x // 2                    # floor((x-1)/2), ceil((x-1)/2)
    nCp, nRp = (T - 1 + 1) // 2 if T else 0, (T - 1) // 2 if T else 0
    if a > nCp or cp > nRp:
        raise Fail("capacity (O=%d,E=%d): a=%d>%d or c'=%d>%d" % (O, E, a, nCp, cp, nRp))
    sr, sc = a, cp
    if lastrun == 2:
        if delta == 1:
            sr += 1
        else:
            sc += 1
    kappa = abs(1 - delta + sr - sc)
    return dict(gad=gad, Ep=Ep, x=x, lastrun=lastrun, T=T, delta=delta, a=a, cp=cp, sr=sr, sc=sc,
                kappa=kappa)


def predicted_kappa(O, E):
    """The table of PROOF.txt §6 (closed forms), to compare with the bookkeeping above."""
    if E == 0:
        return 1 - (O % 2)
    if O >= 1:
        T = O + ((E + 1) // 2 if E % 2 else E // 2)
        x = (E + 1) // 2 if E % 2 else E // 2
        dp = 0 if (x - 1) % 2 == 0 else -1              # d' = 0 if x-1 even, else -1
        delta = T % 2
        return (abs(1 - delta + dp) if E % 2 else abs(delta + dp))
    # O = 0
    if E % 4 == 1:
        return 0
    return 1     # E even, or E = 3 mod 4 with the gadget (plan for E-1, kappa 1)


# --------------------------------------------------------------------------- the plan, §5-§7
def plan(s, rng=None):
    """Turns for arm vector s.  rng=None: first free choice; else random free choices."""
    k = len(s)
    odd = [i for i in range(k) if s[i] % 2 == 1]
    even = [i for i in range(k) if s[i] % 2 == 0]
    if rng:
        rng.shuffle(odd)
        rng.shuffle(even)
    O, E = len(odd), len(even)
    cl = classes(O, E)
    G = F = None
    if cl["gad"]:
        G, F = even[0], even[1]
        even = even[1:]                      # F is among the E-1 even arms of the plan
    x, T = cl["x"], cl["T"]
    if cl["Ep"] == 0:
        kinds_run = [(i, 1) for i in odd]
        fills = []
    else:
        turn_ev = [i for i in even if i != F][:x]
        fills = [i for i in even if i not in turn_ev]
        if F is not None:
            fills.remove(F)
            fills = [F] + fills               # F is the straight of turn 1
        elif rng:
            rng.shuffle(fills)
        assert len(fills) == (x - 1 if cl["lastrun"] == 0 else x)
        nonlast_ev, last_ev = turn_ev[:-1], turn_ev[-1]
        if O == 0:
            evpos = set(range(T - 1))
        else:
            Cpos = [j for j in range(T - 1) if j % 2 == 0]     # position j+1 odd -> C
            Rpos = [j for j in range(T - 1) if j % 2 == 1]
            if rng:
                evpos = set(rng.sample(Cpos, cl["a"])) | set(rng.sample(Rpos, cl["cp"]))
            else:
                evpos = set(Cpos[:cl["a"]]) | set(Rpos[:cl["cp"]])
        ev, od = list(nonlast_ev), list(odd)
        kinds_run = []
        for j in range(T - 1):
            kinds_run.append((ev.pop(0), 2) if j in evpos else (od.pop(0), 1))
        assert not ev and not od
        kinds_run.append((last_ev, cl["lastrun"]))
    turns = []
    fl = list(fills)
    for j, (arm, run) in enumerate(kinds_run):
        st = fl.pop(0) if run == 2 else None
        turns.append(dict(kind="C" if j % 2 == 0 else "R", arm=arm, run=run, straight=st))
    assert not fl
    if G is not None:
        assert turns[0]["kind"] == "C" and turns[0]["run"] == 2 and turns[0]["straight"] == F
    return turns, G, F, cl


def geometry(s, beta, turns, G, cl):
    """Rows/columns (§5), p, kappa, q, block contents."""
    B = U = 0
    rows, cols = {}, {}
    for tr in turns:
        tr["B"], tr["U"] = B, U
        if tr["kind"] == "C":
            cols[U] = tr["arm"]
            if tr["run"] == 2:
                rows[B + 1] = tr["straight"]
            B += tr["run"]
        else:
            rows[B] = tr["arm"]
            if tr["run"] == 2:
                cols[U + 1] = tr["straight"]
            U += tr["run"]
    nrows, ncols = len(rows), len(cols)
    if set(rows) != set(range(1, nrows + 1)) or set(cols) != set(range(ncols)):
        raise Fail("lines not consecutive")
    p = max(nrows, ncols - 1)
    unfilled = sum(1 for tr in turns if tr["run"] == 2 and tr["straight"] is None)
    kappa = unfilled + abs(nrows + 1 - ncols)
    if kappa != cl["kappa"]:
        raise Fail("kappa %d != class %d" % (kappa, cl["kappa"]))
    if kappa > beta:
        raise Fail("kappa %d > beta %d" % (kappa, beta))
    gad = 1 if G is not None else 0
    q = p + 1 + gad + (beta - kappa)
    bottom = {i: rows.get(i) for i in range(1, p + 1)}             # label -> arm or None
    top = {p + 1 - u: cols.get(u) for u in range(0, p + 1)}        # top index -> arm or None
    if gad:
        top[p + 2] = G
    for ti in range(p + 2 + gad, q + 1):
        top[ti] = None
    centre = sum(1 for v in bottom.values() if v is None) + sum(1 for v in top.values() if v is None)
    if centre != beta:
        raise Fail("centre leaves %d != beta %d" % (centre, beta))
    return p, q, bottom, top


def words(s, turns, G, F, exc_order="std"):
    """The move word of §5 (and §7 for turn 1 with the gadget).  exc_order 'rev' uses H-H+ / V+V-."""
    HX = ["H+", "H-"] if exc_order == "std" else ["H-", "H+"]
    VX = ["V-", "V+"] if exc_order == "std" else ["V+", "V-"]
    w = []
    for j, tr in enumerate(turns):
        A, rho, St = tr["arm"], tr["run"], tr["straight"]
        if tr["kind"] == "C":
            w += HX * ((s[A] - rho) // 2)
            if rho >= 1:
                w.append("H+")
            if rho == 2:
                if j == 0 and G is not None:
                    w += ["V-"] + HX * (s[G] // 2) + ["V+"] + VX * ((s[F] - 2) // 2)
                elif St is not None:
                    w += VX * (s[St] // 2)
                w.append("H+")
        else:
            w += VX * ((s[A] - rho) // 2)
            if rho >= 1:
                w.append("V+")
            if rho == 2:
                if St is not None:
                    w += HX * (s[St] // 2)
                w.append("V+")
    return w


# --------------------------------------------------------------------------- literal replay
def replay(s, beta, rng=None, exc_order="std", mutate=None, return_edges=False):
    turns, G, F, cl = plan(s, rng)
    p, q, bottom, top = geometry(s, beta, turns, G, cl)
    w = words(s, turns, G, F, exc_order)
    if mutate is not None:
        i = mutate % len(w)
        w[i] = w[i][0] + ("-" if w[i][1] == "+" else "+")
    # vertices: 0 = c, bottom label i -> vertex i, top index ti -> vertex p+ti
    N = p + q
    lab = list(range(N + 1))
    par = {v: 0 for v in range(1, N + 1)}
    armv = {}
    for i, a in bottom.items():
        if a is not None:
            armv[a] = i
    for ti, a in top.items():
        if a is not None:
            armv[a] = p + ti
    if len(armv) != len(s):
        raise Fail("arms not all placed")
    v2arm = {v: a for a, v in armv.items()}
    fed = [0] * len(s)
    g, b, t, x, y = p + 1, 0, p + 1, 0, 0
    nxt = N + 1

    def crossing_r(g):
        pos = {v: i for i, v in enumerate(lab)}
        m = len(lab) - 1
        C = sorted(abs(pos[u] - pos[par[u]]) for u in par
                   if min(pos[u], pos[par[u]]) < g <= max(pos[u], pos[par[u]]))
        if not C:
            return m + 1, pos
        if C != list(range(C[0], m + 1)):
            raise Fail("gap %d not usable: crossing %s" % (g, C[:6]))
        return C[0], pos

    for mv in w:
        r, pos = crossing_r(g)
        m = len(lab) - 1
        n = x + y
        # state invariants of §3
        if g != p + 1 + y or b != g - r or t != (g + r - 1) - p - n or b != p + 1 + y - r or t != r - x:
            raise Fail("state invariant broken")
        if lab[0] != 0 or lab[1:p + 1] != list(range(1, p + 1)) or lab[p + 1 + n:] != list(range(p + 1, N + 1)):
            raise Fail("blocks moved")
        if mv[0] == "H":
            if not (1 <= t <= q):
                raise Fail("H feed with t=%d outside the top block" % t)
            recv = g + r - 1
            if recv > m or lab[recv] != p + t or lab[recv] not in v2arm:
                raise Fail("H receiver is not the arm at top index t")
        else:
            if not (1 <= b <= p):
                raise Fail("V feed with b=%d outside the bottom block" % b)
            recv = g - r
            if recv < 0 or lab[recv] != b or lab[recv] not in v2arm:
                raise Fail("V receiver is not the arm at bottom label b")
        u = lab[recv]
        lab.insert(g, nxt)
        par[nxt] = u
        nxt += 1
        fed[v2arm[u]] += 1
        # move table of §3:  H+ b+1 | H- b-1 | V+ t-1 | V- t+1 ; gap g+1 for H+ and V-
        if mv == "H+":
            g, b, y = g + 1, b + 1, y + 1
        elif mv == "H-":
            b, x = b - 1, x + 1
        elif mv == "V+":
            t, x = t - 1, x + 1
        else:
            g, t, y = g + 1, t + 1, y + 1
        pos = {vv: i for i, vv in enumerate(lab)}
        L = sorted(abs(pos[vv] - pos[par[vv]]) for vv in par)
        if L != list(range(1, len(lab))):
            raise Fail("not graceful")
    # final tree = D(beta; s)
    if lab[0] != 0:
        raise Fail("c not at 0")
    if fed != list(s):
        raise Fail("feeds %s != %s" % (fed, s))
    children = {}
    for vv, uu in par.items():
        children.setdefault(uu, []).append(vv)
    cn = children[0]
    if any(children.get(w2) for v in cn for w2 in children.get(v, [])):
        raise Fail("depth > 2")
    nleaf = sum(1 for v in cn if v not in children)
    sizes = sorted(len(children[v]) for v in cn if v in children)
    if nleaf != beta or sizes != sorted(s):
        raise Fail("wrong tree")
    if return_edges:
        pos = {vv: i for i, vv in enumerate(lab)}
        E = sorted((min(pos[vv], pos[par[vv]]), max(pos[vv], pos[par[vv]])) for vv in par)
        return w, p, q, bottom, top, E
    return len(lab) - 1


def multisets(k, smax, lo=1):
    if k == 0:
        yield ()
        return
    for a in range(lo, smax + 1):
        for rest in multisets(k - 1, smax, a):
            yield (a,) + rest


if __name__ == "__main__":
    # 1. arithmetic of §6/§7
    bad = 0
    for O in range(0, 201):
        for E in range(0, 201):
            if O == E == 0:
                continue
            try:
                cl = classes(O, E)
                if cl["kappa"] > 1 or cl["kappa"] != predicted_kappa(O, E):
                    bad += 1
            except Fail:
                bad += 1
    print("arithmetic (O, E <= 200, capacity + kappa table): %d failures" % bad)

    # 2. every multiset k <= 7, sizes <= 5, beta = 1, 2
    rng = random.Random(2026)
    for beta in (1, 2):
        n = bad = runs = 0
        for k in range(1, 8):
            for ms in multisets(k, 5):
                n += 1
                for mode in range(4):   # first choices / std, reversed excursions, 2 random
                    runs += 1
                    try:
                        if mode == 0:
                            replay(list(ms), beta)
                        elif mode == 1:
                            replay(list(ms), beta, exc_order="rev")
                        else:
                            replay(list(ms), beta, rng=rng, exc_order=rng.choice(["std", "rev"]))
                    except Fail as e:
                        bad += 1
                        if bad <= 5:
                            print("FAIL", beta, ms, mode, e)
        print("all multisets k <= 7, sizes <= 5, beta = %d: %d multisets, %d replays, %d failures"
              % (beta, n, runs, bad))

    # 3. random large cases (all (O, E) classes mod 4)
    rng = random.Random(11)
    n = bad = 0
    biggest = 0
    for k, smax, beta, reps in [(10, 6, 1, 24), (30, 10, 2, 16), (50, 30, 1, 8), (100, 6, 1, 8),
                                (100, 30, 3, 8), (150, 20, 2, 8)]:
        for rep in range(reps):
            kind = rep % 4
            kk = k - rng.randint(0, 3)
            if kind == 0:
                s = [rng.randint(1, smax) for _ in range(kk)]
            elif kind == 1:
                s = [2 * rng.randint(1, smax // 2) for _ in range(kk)]          # O = 0
            elif kind == 2:
                s = [2 * rng.randint(0, (smax - 1) // 2) + 1 for _ in range(kk)]  # E = 0
            else:
                s = [2 * rng.randint(1, smax // 2) for _ in range(kk)]
                s[0] = 2 * rng.randint(0, (smax - 1) // 2) + 1                 # O = 1
            n += 1
            try:
                m = replay(s, beta, rng=rng, exc_order=rng.choice(["std", "rev"]))
                biggest = max(biggest, m)
            except Fail as e:
                bad += 1
                print("FAIL", k, beta, s, e)
    print("random: %d vectors (k up to 150, sizes up to 30, beta 1-3, largest m = %d): %d failures"
          % (n, biggest, bad))

    # 4. every (O, E) with O, E <= 24 at beta = 1, sizes 1 / 2 / 4 mixed
    n = bad = 0
    for O in range(0, 25):
        for E in range(0, 25):
            if O + E == 0:
                continue
            s = [1 + 2 * (i % 2) for i in range(O)] + [2 + 2 * (i % 2) for i in range(E)]
            n += 1
            try:
                replay(s, 1)
            except Fail as e:
                bad += 1
                print("FAIL grid", O, E, e)
    print("grid O, E <= 24 (beta = 1): %d vectors, %d failures" % (n, bad))

    # 5. mutation control: flip the sign of one move; the checker must object unless the
    #    final labelled tree is unchanged
    rng = random.Random(5)
    caught = same = missed = 0
    for _ in range(300):
        k = rng.randint(1, 6)
        s = [rng.randint(1, 5) for _ in range(k)]
        base = replay(s, 1, return_edges=True)[5]
        i = rng.randrange(10 ** 6)
        try:
            e2 = replay(s, 1, mutate=i, return_edges=True)[5]
            if e2 == base:
                same += 1
            else:
                missed += 1
        except Fail:
            caught += 1
    print("mutation control (300 single sign flips): caught %d, same final placement %d, passed with a different placement %d"
          % (caught, same, missed))

    # 6. worked examples of PROOF.txt §9
    for s, beta in [((1, 3, 2), 1), ((2, 2, 2), 1), ((3, 3, 3, 3), 1), ((1, 2, 2, 4, 3), 1), ((5,), 2), ((2, 2), 1)]:
        turns, G, F, cl = plan(list(s))
        w, p, q, bottom, top, E = replay(list(s), beta, return_edges=True)
        print("example s=%s beta=%d: (O,E)=(%d,%d) T=%d kappa=%d p=%d q=%d" %
              (s, beta, sum(a % 2 for a in s), sum(1 - a % 2 for a in s), cl["T"], cl["kappa"], p, q))
        print("  turns:", " ".join("%s(s=%d,rho=%d%s)" % (tr["kind"], s[tr["arm"]], tr["run"],
              "" if tr["straight"] is None else ",straight s=%d" % s[tr["straight"]]) for tr in turns),
              "" if G is None else "gadget G s=%d F s=%d" % (s[G], s[F]))
        print("  bottom labels:", {i: (None if a is None else "arm s=%d" % s[a]) for i, a in bottom.items()})
        print("  top indices:  ", {i: (None if a is None else "arm s=%d" % s[a]) for i, a in sorted(top.items())})
        print("  word:", " ".join(w))
        print("  edges:", " ".join("%d-%d" % e for e in E))
