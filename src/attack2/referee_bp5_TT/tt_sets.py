# Referee TT: the index sets, typed from the referee's own derivation (J2) and bp4 section 3 (J3).
# End points are linear in K: (c, a) means c + a*K.
# Interval sets: list of closed intervals.  Displacement sets: (lo, hi, holes).
SETS = {
    # J = 4K+2, k = 2K+1, frame E (derived by the referee by hand from the cells of Lemma F2)
    "J2": dict(
        U=[((0, 0), (0, 0)), ((4, 0), (1, 1)), ((3, 1), (-2, 4)), ((0, 4), (1, 4))],
        Vo=[((3, 1), (1, 2)), ((1, 3), (-1, 4))],
        Ve=[((3, 0), (1, 1)), ((2, 2), (-1, 3)), ((0, 4), (1, 4))],
        Do=((2, -1), (1, 1), [(0, 0), (1, 0)]),
        De=((-1, -1), (0, 1), [(0, 0), (-3, 0), (-1, 1)])),
    # J = 4K+3, k = 2K+1, frame of bp4 Lemma F (bp4 section 3 table, re-derived by referee PP)
    "J3": dict(
        U=[((0, 0), (0, 0)), ((4, 0), (2, 1)), ((4, 1), (2, 3)), ((4, 3), (2, 4))],
        Vo=[((3, 0), (4, 0)), ((2, 1), (1, 2)), ((6, 2), (3, 3))],
        Ve=[((5, 0), (0, 1)), ((2, 2), (4, 2)), ((4, 3), (2, 4))],
        Do=((0, -1), (1, 1), [(1, 0), (2, -1)]),
        De=((0, -1), (0, 1), [(0, 0), (-3, 0), (-2, 1)])),
}

def ev(p, K): return p[0] + p[1] * K

def concrete(kind, K):
    S = SETS[kind]
    iv = lambda L: sorted(x for lo, hi in L for x in range(ev(lo, K), ev(hi, K) + 1))
    def dr(R):
        lo, hi, holes = R; hs = {ev(h, K) for h in holes}
        return sorted(d for d in range(ev(lo, K), ev(hi, K) + 1) if d not in hs)
    return dict(U=iv(S["U"]), Vo=iv(S["Vo"]), Ve=iv(S["Ve"]), Do=dr(S["Do"]), De=dr(S["De"]))
