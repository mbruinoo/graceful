"""Referee BV: the hand plan of band2 REPORT §3, implemented from the text (no band2 code used),
replayed insertion by insertion with literal Lemma IC checks.

Coordinates: b = label of the left receiver L; t = top index of the right receiver R
(top index i sits at label p + (#band points) + i).  Moves:
  H+ : feed R (top vertex at column t), take gap g+1  -> b+1, r same
  H- : feed R,                          take gap g    -> b-1, r+1
  V+ : feed L (bottom vertex at row b), take gap g    -> t-1, r same
  V- : feed L,                          take gap g+1  -> t+1, r+1
Walk: b goes up, t goes down from (0, p+1).  Turns alternate C (column, H run), R (row, V run),
starting with C.  Odd arm: run 1.  Even non-last turn: run 2, middle position is a straight line of
the other block, filled by an even arm (fed by excursions while the walk stands there).
Last turn: odd -> run 1; even -> run 0 (E odd) or run 2 with straight inside (E even).
Remaining leaves of each turn arm: excursions H+H- (column) / V-V+ (row) while the walk stands on it.
Rows used = #R + straight rows, cols used = #C + straight cols, p = max(rows, cols-1).
Gadget (O = 0, E = 3 mod 4): G at top index p+2, fed during an up-and-back V-,(G excursions),V+ of
row 1 (= F, the straight of the first turn); plan for the other E-1 arms as in the E even case.
"""
import random
import sys


class Fail(Exception):
    pass


# ---------------------------------------------------------------- the plan, from the text
def plan(s, beta, arrange="first", rng=None):
    """Return (turns, gadget) where turns = list of dicts {kind, arm, run, straight_arms}.
    arm = index into s.  straight_arm = arm index filling the straight (or None = centre leaf).
    arrange: how even non-last turns are placed among free C/R positions (O >= 1)."""
    k = len(s)
    odd = [i for i in range(k) if s[i] % 2]
    even = [i for i in range(k) if s[i] % 2 == 0]
    O, E = len(odd), len(even)
    gadget = None
    if O == 0 and E % 4 == 3:
        G, F = even[0], even[1]
        gadget = (G, F)
        even = even[1:]  # F stays: it will be the straight of the first turn
        E -= 1
        # F must be the straight of the first turn: put it at the end of the straight-fill list order
    if E == 0:
        turnarms = [(i, 1) for i in odd]
        straightfill = []
        lastkind = None
    else:
        if E % 2 == 1:
            x = (E + 1) // 2
            last = (None, 0)   # run 0
            nstraight = x - 1
        else:
            x = E // 2
            last = (None, 2)
            nstraight = x
        # pick which even arms are turns and which fill straights
        if gadget:
            F = gadget[1]
            rest = [i for i in even if i != F]
            turn_evens = rest[:x]
            fills = [F] + rest[x:]
        else:
            turn_evens = even[:x]
            fills = even[x:]
        assert len(fills) == nstraight, (len(fills), nstraight)
        T = O + x
        delta = T % 2
        nonlast_even = turn_evens[:-1]
        last_arm = turn_evens[-1]
        # positions 1..T-1 non-last; odd index -> C
        nC = (T - 1 + 1) // 2
        nR = (T - 1) // 2
        if O == 0:
            kinds = ["C" if j % 2 == 0 else "R" for j in range(T - 1)]
            seq = [(a, 2) for a in nonlast_even]
        else:
            # choose d' = sr' - sc' of parity x-1 per the text
            xm = x - 1
            if E % 2 == 1:
                # E odd: need d in [delta-2, delta], d = d'
                cands = [d for d in (-1, 0, 1) if (d - xm) % 2 == 0 and delta - 2 <= d <= delta]
            else:
                # E even: last straight adds +1 (delta=1, C) or -1 to d; need |1-delta+d| <= 1
                lastd = 1 if delta == 1 else -1
                cands = [d for d in (-1, 0, 1) if (d - xm) % 2 == 0 and abs(1 - delta + d + lastd) <= 1]
            if not cands:
                raise Fail("no d' in text's range")
            d = cands[0] if arrange != "rand" else rng.choice(cands)
            srp = (xm + d) // 2
            scp = xm - srp
            if srp > nC or scp > nR or srp < 0 or scp < 0:
                raise Fail("capacity: sr'=%d sc'=%d nC=%d nR=%d" % (srp, scp, nC, nR))
            Cpos = [j for j in range(T - 1) if j % 2 == 0]
            Rpos = [j for j in range(T - 1) if j % 2 == 1]
            if arrange == "first":
                ce, re_ = Cpos[:srp], Rpos[:scp]
            elif arrange == "last":
                ce, re_ = Cpos[len(Cpos) - srp:], Rpos[len(Rpos) - scp:]
            else:
                ce, re_ = rng.sample(Cpos, srp), rng.sample(Rpos, scp)
            evpos = set(ce) | set(re_)
            ev = list(nonlast_even)
            od = list(odd)
            if arrange == "rand":
                rng.shuffle(ev)
                rng.shuffle(od)
            seq = []
            for j in range(T - 1):
                seq.append((ev.pop(), 2) if j in evpos else (od.pop(), 1))
            assert not ev and not od
        turnarms = seq + [(last_arm, last[1])]
        if O == 0:
            pass
        straightfill = fills
    # build turn list; straights get fill arms in order of appearance
    turns = []
    fills = list(straightfill)
    for j, (a, run) in enumerate(turnarms):
        kind = "C" if j % 2 == 0 else "R"
        st = None
        if run == 2:
            st = fills.pop(0) if fills else None
        turns.append(dict(kind=kind, arm=a, run=run, straight=st))
    assert not fills, "unused fill arms"
    return turns, gadget


# ---------------------------------------------------------------- placement with Lemma IC checks
class Placement:
    def __init__(self, nbr_of_c):
        # vertex ids: 0 = c; labels list: label -> vertex
        self.lab = [0] + list(range(1, nbr_of_c + 1))
        self.adj = {0: list(range(1, nbr_of_c + 1))}
        for v in range(1, nbr_of_c + 1):
            self.adj[v] = [0]
        self.nv = nbr_of_c + 1
        self.parent = {v: 0 for v in range(1, nbr_of_c + 1)}

    def m(self):
        return len(self.lab) - 1

    def pos(self):
        return {v: i for i, v in enumerate(self.lab)}

    def edges_lab(self):
        p = self.pos()
        return [(min(p[u], p[v]), max(p[u], p[v])) for u in self.parent for v in [self.parent[u]]]

    def check_graceful(self):
        L = sorted(b - a for a, b in self.edges_lab())
        if L != list(range(1, self.m() + 1)):
            raise Fail("not graceful")

    def usable(self, g, E=None):
        E = E if E is not None else self.edges_lab()
        m = self.m()
        c = sorted(b - a for a, b in E if a <= g - 1 and b >= g)
        if not c:
            return m + 1
        if c != list(range(c[0], m + 1)):
            return None
        return c[0]

    def insert(self, g, recv_label):
        v = self.nv
        self.nv += 1
        u = self.lab[recv_label]
        self.lab.insert(g, v)
        self.parent[v] = u
        self.adj[v] = [u]
        self.adj[u].append(v)
        return v


def simulate(s, beta, arrange="first", rng=None, full_check=True):
    turns, gadget = plan(s, beta, arrange, rng)
    # walk positions; rows/cols used
    b, t = 0, None  # t relative; set after p known: use column offsets from p+1
    # compute geometry with t measured as offset u = (p+1) - t  (u = 0 at start)
    rowsof, colsof = {}, {}  # line -> arm (or None = centre leaf)
    u = 0
    for j, tr in enumerate(turns):
        if tr["kind"] == "C":
            colsof[u] = tr["arm"]
            if tr["run"] == 2:
                rowsof[b + 1] = tr["straight"]
            tr["at"] = (b, u)
            b += tr["run"]
        else:
            rowsof[b] = tr["arm"]
            if tr["run"] == 2:
                colsof[u + 1] = tr["straight"]
            tr["at"] = (b, u)
            u += tr["run"]
    rows_used = len(rowsof)
    cols_used = len(colsof)
    assert set(rowsof) == set(range(1, rows_used + 1)), rowsof
    assert set(colsof) == set(range(cols_used)), colsof
    p = max(rows_used, cols_used - 1)
    q = p + 1 + (1 if gadget else 0)
    bottom = [rowsof.get(i) for i in range(1, p + 1)]           # label i -> arm
    top = [colsof.get(p + 1 - ti) for ti in range(1, p + 2)]    # top index ti -> arm
    if gadget:
        top.append(gadget[0])
    cost = bottom.count(None) + top.count(None)
    textcost = sum(1 for tr in turns if tr["run"] == 2 and tr["straight"] is None) + abs(rows_used + 1 - cols_used)
    assert cost == textcost, (cost, textcost)
    if cost > beta:
        raise Fail("cost %d > beta %d" % (cost, beta))
    extra = beta - cost
    q += extra
    top += [None] * extra
    nb = p + q
    P = Placement(nb)
    # vertex ids: bottom label i -> vertex i, top index ti -> vertex p+ti
    armvertex = {}
    for i, a in enumerate(bottom, start=1):
        if a is not None:
            armvertex[a] = i
    for ti, a in enumerate(top, start=1):
        if a is not None:
            armvertex[a] = p + ti
    assert len(armvertex) == len(s)
    state = dict(g=p + 1, b=0, t=p + 1, nband=0)
    fed = {a: 0 for a in range(len(s))}
    vert2arm = {v: a for a, v in armvertex.items()}

    def step(kind, sign):
        g = state["g"]
        E = P.edges_lab() if full_check else None
        r = P.usable(g, E)
        if r is None:
            raise Fail("gap %d not usable" % g)
        if full_check:
            # literal Lemma IC receivers vs the (b,t) bookkeeping
            if g - r != state["b"]:
                raise Fail("left receiver label %d != b %d" % (g - r, state["b"]))
            if g + r - 1 != p + state["nband"] + state["t"]:
                raise Fail("right receiver mismatch")
        if kind == "H":
            recv = g + r - 1
            ti = state["t"]
            if not (1 <= ti <= q):
                raise Fail("H feed with t=%d outside top block" % ti)
            if recv > P.m():
                raise Fail("right receiver missing")
            v = P.lab[recv]
            if v != p + ti or v not in vert2arm:
                raise Fail("H feed target %d is not an arm (t=%d)" % (v, ti))
            P.insert(g, recv)
            state["nband"] += 1
            if sign > 0:
                state["g"] = g + 1
                state["b"] += 1
            else:
                state["g"] = g
                state["b"] -= 1
        else:
            recv = g - r
            bi = state["b"]
            if not (1 <= bi <= p):
                raise Fail("V feed with b=%d outside bottom block" % bi)
            v = P.lab[recv]
            if v != bi or v not in vert2arm:
                raise Fail("V feed target not an arm")
            P.insert(g, recv)
            state["nband"] += 1
            if sign > 0:
                state["g"] = g
                state["t"] -= 1
            else:
                state["g"] = g + 1
                state["t"] += 1
        fed[vert2arm[v]] += 1
        if full_check:
            P.check_graceful()

    def excursions_col(a, n):
        for _ in range(n):
            step("H", +1)
            step("H", -1)

    def excursions_row(a, n):
        for _ in range(n):
            step("V", -1)
            step("V", +1)

    first = True
    for j, tr in enumerate(turns):
        a = tr["arm"]
        run = tr["run"]
        if (s[a] - run) % 2 or s[a] < run:
            raise Fail("arm parity/run mismatch")
        if tr["kind"] == "C":
            excursions_col(a, (s[a] - run) // 2)
            for st in range(run):
                step("H", +1)
                if st == 0 and run == 2:
                    fa = tr["straight"]
                    if first and gadget:
                        G, F = gadget
                        assert fa == F
                        step("V", -1)                     # up to t = p+2
                        assert state["t"] == p + 2
                        excursions_col(G, s[G] // 2)
                        step("V", +1)                     # back
                        excursions_row(F, (s[F] - 2) // 2)
                    elif fa is not None:
                        excursions_row(fa, s[fa] // 2)
        else:
            excursions_row(a, (s[a] - run) // 2)
            for st in range(run):
                step("V", +1)
                if st == 0 and run == 2:
                    fa = tr["straight"]
                    if fa is not None:
                        excursions_col(fa, s[fa] // 2)
        first = False
    P.check_graceful()
    # tree check: c = vertex 0 at label 0, neighbours = block vertices; arms have exactly s_i leaves
    if P.lab[0] != 0:
        raise Fail("c not at 0")
    for a in range(len(s)):
        if fed[a] != s[a]:
            raise Fail("arm %d fed %d of %d" % (a, fed[a], s[a]))
    deg = {v: len(P.adj[v]) for v in P.adj}
    cn = P.adj[0]
    leaves_c = sum(1 for v in cn if deg[v] == 1)
    armsizes = sorted(deg[v] - 1 for v in cn if deg[v] > 1)
    for v in cn:
        for w in P.adj[v]:
            if w != 0 and deg[w] != 1:
                raise Fail("depth > 2")
    if leaves_c != beta or armsizes != sorted(s):
        raise Fail("wrong tree: beta %d arms %s" % (leaves_c, armsizes))
    return p, q, len(P.lab)


def multisets(k, smax, lo=1):
    if k == 0:
        yield ()
        return
    for x in range(lo, smax + 1):
        for rest in multisets(k - 1, smax, x):
            yield (x,) + rest


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "small"
    if mode == "small":
        KMAX, SMAX = 7, 5
        for beta in (1, 2):
            for arr in ("first", "last"):
                n = bad = 0
                for k in range(0, KMAX + 1):
                    for ms in multisets(k, SMAX):
                        n += 1
                        try:
                            simulate(list(ms), beta, arr)
                        except Fail as e:
                            bad += 1
                            if bad <= 5:
                                print("FAIL", beta, arr, ms, e)
                print("small beta=%d arrange=%s: %d multisets, %d fail" % (beta, arr, n, bad))
            rng = random.Random(7 + beta)
            n = bad = 0
            for k in range(0, KMAX + 1):
                for ms in multisets(k, SMAX):
                    for rep in range(3):
                        l = list(ms)
                        rng.shuffle(l)
                        n += 1
                        try:
                            simulate(l, beta, "rand", rng)
                        except Fail as e:
                            bad += 1
                            if bad <= 5:
                                print("FAIL", beta, "rand", l, e)
            print("small beta=%d arrange=rand (3 shuffles each): %d runs, %d fail" % (beta, n, bad))
    else:
        seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
        rng = random.Random(seed)
        n = bad = 0
        for k, smax, beta, full, reps in [(10, 6, 1, True, 30), (30, 6, 2, True, 20), (30, 30, 1, True, 10),
                                         (60, 30, 1, False, 10), (100, 6, 1, False, 10), (100, 30, 2, False, 10),
                                         (100, 30, 1, True, 2)]:
            for rep in range(reps):
                # bias some vectors to all-even / all-odd / few odd to hit every (O,E) class
                mode2 = rep % 4
                if mode2 == 0:
                    s = [rng.randint(1, smax) for _ in range(k)]
                elif mode2 == 1:
                    s = [2 * rng.randint(1, max(1, smax // 2)) for _ in range(k)]
                elif mode2 == 2:
                    s = [2 * rng.randint(0, (smax - 1) // 2) + 1 for _ in range(k)]
                else:
                    s = [2 * rng.randint(1, max(1, smax // 2)) for _ in range(k)]
                    s[0] = 2 * rng.randint(0, (smax - 1) // 2) + 1
                kk = k - rng.randint(0, 3)  # vary k mod 4
                s = s[:kk]
                for arr in ("first", "last", "rand"):
                    n += 1
                    try:
                        simulate(s, beta, arr, rng, full_check=True)
                    except Fail as e:
                        bad += 1
                        print("FAIL", k, beta, arr, s, e)
        print("random: %d runs, %d fail" % (n, bad))
