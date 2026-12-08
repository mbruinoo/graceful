#!/usr/bin/env python3
"""Referee BX: implementation of band2/PROOF.txt from the text alone.

Builds the plan (§5-§7), the band star (§3.1), the word (§5.1, §7), and replays
every insertion with a literal Lemma IC check (crossing set of the gap computed
from the edge list must be r..m; the fed vertex must be the IC receiver on the
side the move names). Then checks gracefulness and that the tree is D(beta; s)
with c at 0.

Expected before running: 0 failures (my hand reading of §2-§8 found no gap).
"""
import random, sys, itertools
from collections import Counter

# ---------------------------------------------------------------- plan (§5-§7)

def make_plan(s, rng, gadget_ok=True):
    """Return dict: turns = list of (kind, arm, rho, straight_arm or None),
    gadget = (G, F) or None."""
    k = len(s)
    odd = [i for i in range(k) if s[i] % 2 == 1]
    even = [i for i in range(k) if s[i] % 2 == 0]
    rng.shuffle(odd); rng.shuffle(even)
    O, E = len(odd), len(even)
    gadget = None
    if O == 0 and E % 4 == 3 and gadget_ok:
        G, F = even[0], even[1]
        rest = even[1:]          # E-1 arms, F among them
        plan = typeB(odd=[], even=rest, rng=rng, forceF=F)
        plan['gadget'] = (G, F)
        return plan
    if E == 0:
        T = O
        turns = [('C' if j % 2 == 1 else 'R', odd[j - 1], 1, None) for j in range(1, T + 1)]
        return {'turns': turns, 'gadget': None}
    if E % 2 == 1:
        return typeA(odd, even, rng)
    return typeB(odd, even, rng)


def place_positions(O, x, rng):
    """Positions 1..T-1 (T = O + x) for the x-1 non-last even turns."""
    T = O + x
    Cpos = [j for j in range(1, T) if j % 2 == 1]
    Rpos = [j for j in range(1, T) if j % 2 == 0]
    if O == 0:
        return T, set(range(1, T))
    a = (x - 1) // 2
    c2 = (x - 1 + 1) // 2  # ceil((x-1)/2)
    assert len(Cpos) >= a and len(Rpos) >= c2, ('capacity', O, x)
    return T, set(rng.sample(Cpos, a)) | set(rng.sample(Rpos, c2))


def kind(j):
    return 'C' if j % 2 == 1 else 'R'


def typeA(odd, even, rng):
    O, E = len(odd), len(even)
    x = (E + 1) // 2
    turn_arms = even[:x]; straight_arms = even[x:]
    assert len(straight_arms) == x - 1
    T, evpos = place_positions(O, x, rng)
    last = turn_arms[-1]; nonlast = turn_arms[:-1]
    turns = []
    oi = iter(odd); ni = iter(nonlast); si = iter(straight_arms)
    for j in range(1, T):
        if j in evpos:
            turns.append((kind(j), next(ni), 2, next(si)))
        else:
            turns.append((kind(j), next(oi), 1, None))
    turns.append((kind(T), last, 0, None))
    return {'turns': turns, 'gadget': None}


def typeB(odd, even, rng, forceF=None):
    O, E = len(odd), len(even)
    x = E // 2
    if forceF is not None:
        others = [a for a in even if a != forceF]
        turn_arms = others[:x]; straight_arms = [forceF] + others[x:]
    else:
        turn_arms = even[:x]; straight_arms = even[x:]
    assert len(straight_arms) == x
    T, evpos = place_positions(O, x, rng)
    last = turn_arms[-1]; nonlast = turn_arms[:-1]
    turns = []
    oi = iter(odd); ni = iter(nonlast); si = iter(straight_arms)
    for j in range(1, T):
        if j in evpos:
            turns.append((kind(j), next(ni), 2, next(si)))
        else:
            turns.append((kind(j), next(oi), 1, None))
    turns.append((kind(T), last, 2, next(si)))
    if forceF is not None:
        assert turns[0][0] == 'C' and turns[0][2] == 2 and turns[0][3] == forceF
    return {'turns': turns, 'gadget': None}

# ------------------------------------------------------------ lines (§4), blocks (§5.2)

def lines(turns):
    B, U = 0, 0
    rows, cols = {}, {}
    for j, (kd, A, rho, S) in enumerate(turns, 1):
        if kd == 'C':
            assert U not in cols; cols[U] = A
            if rho == 2:
                assert B + 1 not in rows; rows[B + 1] = S   # S may be None
            B += rho
        else:
            assert B not in rows and B >= 1; rows[B] = A
            if rho == 2:
                assert U + 1 not in cols; cols[U + 1] = S
            U += rho
    nrows, ncols = len(rows), len(cols)
    assert sorted(rows) == list(range(1, nrows + 1)), rows   # Lemma 4.1
    assert sorted(cols) == list(range(0, ncols)), cols
    return rows, cols


def kappa_formula(turns):
    T = len(turns); delta = T % 2
    sr = sum(1 for (kd, A, rho, S) in turns if kd == 'C' and rho == 2)
    sc = sum(1 for (kd, A, rho, S) in turns if kd == 'R' and rho == 2)
    unf = sum(1 for (kd, A, rho, S) in turns if rho == 2 and S is None)
    return unf + abs(1 - delta + sr - sc)

# ------------------------------------------------------------ words (§5.1, §7)

def XH(order):
    return ['H+', 'H-'] if order == 0 else ['H-', 'H+']

def XV(order):
    return ['V-', 'V+'] if order == 0 else ['V+', 'V-']

def word(turns, s, gadget, ordH, ordV):
    w = []
    for j, (kd, A, rho, S) in enumerate(turns, 1):
        sS = s[S] if S is not None else 0
        if kd == 'C':
            if gadget is not None and j == 1:
                G, F = gadget
                assert rho == 2 and S == F
                w += XH(ordH) * ((s[A] - 2) // 2) + ['H+', 'V-'] + XH(ordH) * (s[G] // 2) \
                     + ['V+'] + XV(ordV) * ((s[F] - 2) // 2) + ['H+']
                continue
            if rho == 0:
                w += XH(ordH) * (s[A] // 2)
            elif rho == 1:
                w += XH(ordH) * ((s[A] - 1) // 2) + ['H+']
            else:
                w += XH(ordH) * ((s[A] - 2) // 2) + ['H+'] + XV(ordV) * (sS // 2) + ['H+']
        else:
            if rho == 0:
                w += XV(ordV) * (s[A] // 2)
            elif rho == 1:
                w += XV(ordV) * ((s[A] - 1) // 2) + ['V+']
            else:
                w += XV(ordV) * ((s[A] - 2) // 2) + ['V+'] + XH(ordH) * (sS // 2) + ['V+']
    return w

# ------------------------------------------------------------ literal placement

class Placement:
    def __init__(self):
        self.lab = []      # lab[l] = vertex id
        self.edges = []    # (u, v) vertex ids
        self.nv = 0

    def newv(self):
        self.nv += 1; return self.nv - 1

    def pos(self):
        return {v: l for l, v in enumerate(self.lab)}

    def crossing(self, h):
        P = self.pos(); out = []
        for u, v in self.edges:
            a, e = sorted((P[u], P[v]))
            if a < h <= e:
                out.append(e - a)
        return sorted(out)

    def ic(self, h):
        """Lemma IC literally: return r or None."""
        m = len(self.edges)
        C = self.crossing(h)
        if not C:
            return m + 1
        r = C[0]
        return r if C == list(range(r, m + 1)) else None

    def insert(self, h, side):
        m = len(self.edges)
        r = self.ic(h)
        assert r is not None, 'gap not usable'
        rl = h - r if side == 'L' else h + r - 1
        assert 0 <= rl <= m, 'receiver missing'
        recv = self.lab[rl]
        w = self.newv()
        self.lab.insert(h, w)
        self.edges.append((recv, w))
        return recv, r

    def graceful(self):
        P = self.pos()
        L = sorted(abs(P[u] - P[v]) for u, v in self.edges)
        return L == list(range(1, len(self.edges) + 1))

# ------------------------------------------------------------ the build

def build(beta, s, rng, ordH=0, ordV=0):
    k = len(s)
    plan = make_plan(s, rng)
    turns, gadget = plan['turns'], plan['gadget']
    # every arm used exactly once
    used = [A for (_, A, _, _) in turns] + [S for (_, _, _, S) in turns if S is not None]
    if gadget: used.append(gadget[0])
    assert sorted(used) == list(range(k)), (used, k)
    # parity (Lemma 4.2 / §5)
    for (kd, A, rho, S) in turns:
        assert s[A] % 2 == rho % 2 and s[A] >= rho
        assert S is None or s[S] % 2 == 0
    rows, cols = lines(turns)
    nrows, ncols = len(rows), len(cols)
    p = max(nrows, ncols - 1)
    kap = kappa_formula(turns)
    direct = (p - nrows) + (p + 1 - ncols) + sum(1 for v in list(rows.values()) + list(cols.values()) if v is None)
    assert kap == direct
    gamma = 1 if gadget else 0
    assert kap <= 1, ('kappa', kap, s)
    assert kap <= beta
    q = p + 1 + gamma + (beta - kap)
    # block contents: bottom[i] for i=1..p, top[i] for i=1..q ; value = arm index or 'leaf'
    bottom = {i: rows.get(i) if rows.get(i) is not None else 'leaf' for i in range(1, p + 1)}
    top = {i: 'leaf' for i in range(1, q + 1)}
    for u, A in cols.items():
        top[p + 1 - u] = A if A is not None else 'leaf'
    if gadget:
        top[p + 2] = gadget[0]
    # build star S(p,q) by top insertions
    P = Placement()
    c = P.newv(); P.lab.append(c)
    first = P.newv(); P.lab.append(first); P.edges.append((c, first))
    while len(P.edges) < p + q:
        recv, r = P.insert(len(P.edges) + 1, 'L')
        assert recv == c
    assert P.graceful()
    # vertex identities of blocks
    bvert = {i: P.lab[i] for i in range(1, p + 1)}
    tvert = {i: P.lab[p + i] for i in range(1, q + 1)}
    role = {c: 'c'}
    for i, v in bvert.items(): role[v] = bottom[i]
    for i, v in tvert.items(): role[v] = top[i]
    w = word(turns, s, gadget, ordH, ordV)
    g = p + 1; x = y = 0; b, t = 0, p + 1
    fed = Counter()
    for mv in w:
        n = x + y; m = len(P.edges)
        r = P.ic(g)
        assert r is not None, ('IC fails', mv)
        assert r >= p + 1
        assert g == p + 1 + y
        assert b == g - r and t == (g + r - 1) - p - n, 'state formula (S)'
        # (I1)
        assert P.lab[0] == c
        assert all(P.lab[i] == bvert[i] for i in bvert)
        assert all(P.lab[p + n + i] == tvert[i] for i in tvert)
        side = 'R' if mv[0] == 'H' else 'L'
        if side == 'R':
            assert 1 <= t <= q and top[t] not in ('leaf',), ('Rule F H', mv, b, t, s)
            target = tvert[t]
        else:
            assert 1 <= b <= p and bottom[b] not in ('leaf',), ('Rule F V', mv, b, t, s)
            target = bvert[b]
        recv, r2 = P.insert(g, side)
        assert recv == target, 'receiver is not the intended block vertex'
        assert P.graceful()
        fed[role[recv]] += 1
        if mv == 'H+': y += 1; b += 1
        elif mv == 'H-': x += 1; b -= 1
        elif mv == 'V+': x += 1; t -= 1
        else: y += 1; t += 1
        g = p + 1 + y
    # final tree checks
    assert P.graceful() and P.lab[0] == c
    for i in range(k):
        assert fed[i] == s[i], ('count', i, fed[i], s[i])
    adj = {v: set() for v in range(P.nv)}
    for u, v in P.edges:
        adj[u].add(v); adj[v].add(u)
    nb = adj[c]
    assert len(nb) == k + beta
    leaves = [v for v in nb if len(adj[v]) == 1]
    armsz = []
    for v in nb:
        if len(adj[v]) > 1:
            ch = adj[v] - {c}
            assert all(len(adj[z]) == 1 for z in ch)
            armsz.append(len(ch))
    assert len(leaves) == beta and sorted(armsz) == sorted(s)
    assert P.nv == 1 + beta + k + sum(s)
    return w, P, dict(p=p, q=q, kappa=kap, T=len(turns), gadget=gadget)


def edges_str(P):
    pos = P.pos()
    return ' '.join('%d-%d' % tuple(sorted((pos[u], pos[v]))) for u, v in sorted(P.edges, key=lambda e: sorted((pos[e[0]], pos[e[1]]))))


if __name__ == '__main__':
    rng = random.Random(12345)
    fails = 0; runs = 0
    # arithmetic of §6-§7
    for O in range(0, 201):
        for E in range(0, 201):
            if O + E == 0: continue
            s = [1] * O + [2] * E
            plan = make_plan(s, random.Random(O * 1000 + E))
            kap = kappa_formula(plan['turns'])
            if plan['gadget'] and kap != 1: fails += 1; print('gadget kappa', O, E, kap)
            if kap > 1: fails += 1; print('kappa>1', O, E, kap)
    print('arithmetic O,E<=200 done, fails', fails)
    for beta in (1, 2):
        cnt = 0
        for k in range(1, 7):
            for ms in itertools.combinations_with_replacement(range(1, 6), k):
                cnt += 1
                for trial in range(4):
                    s = list(ms); rng.shuffle(s)
                    try:
                        build(beta, s, rng, ordH=trial & 1, ordV=(trial >> 1) & 1)
                    except AssertionError as ex:
                        fails += 1; print('FAIL', beta, s, trial, ex)
                    runs += 1
        print('beta', beta, 'multisets', cnt, 'runs so far', runs, 'fails', fails)
    sys.stdout.flush()
