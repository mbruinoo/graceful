# kinds.py: the index problem of bp4 section 3 (kind "J3": J = 4K+3, frame of bp4 Lemma F) and of
# bp5 section 4 (kind "J2": J = 4K+2, frame E), as interval data linear in K.
# An end point is (c, a) meaning c + a*K.  U, Vo, Ve: lists of closed intervals [lo, hi].
# Do, De: a closed range [lo, hi] minus a list of single holes.
import os

KINDS = {
    "J3": dict(
        U=[((0, 0), (0, 0)), ((4, 0), (2, 1)), ((4, 1), (2, 3)), ((4, 3), (2, 4))],
        Vo=[((3, 0), (4, 0)), ((2, 1), (1, 2)), ((6, 2), (3, 3))],
        Ve=[((5, 0), (0, 1)), ((2, 2), (4, 2)), ((4, 3), (2, 4))],
        Do=(((0, -1), (1, 1)), [(1, 0), (2, -1)]),
        De=(((0, -1), (0, 1)), [(0, 0), (-3, 0), (-2, 1)])),
    "J2": dict(
        U=[((0, 0), (0, 0)), ((4, 0), (1, 1)), ((3, 1), (-2, 4)), ((0, 4), (1, 4))],
        Vo=[((3, 1), (1, 2)), ((1, 3), (-1, 4))],
        Ve=[((3, 0), (1, 1)), ((2, 2), (-1, 3)), ((0, 4), (1, 4))],
        Do=(((2, -1), (1, 1)), [(0, 0), (1, 0)]),
        De=(((-1, -1), (0, 1)), [(0, 0), (-3, 0), (-1, 1)])),
}


def kind_env():
    return os.environ.get("BP5KIND", "J3")


def ev(p, K): return p[0] + p[1] * K


def sets(K, kind=None):
    """U, Vo, Do, Ve, De as sorted lists (same order as idx.sets)."""
    S = KINDS[kind or kind_env()]
    iv = lambda L: sorted(x for lo, hi in L for x in range(ev(lo, K), ev(hi, K) + 1))
    def rng(R):
        (lo, hi), holes = R
        hs = {ev(h, K) for h in holes}
        return [d for d in range(ev(lo, K), ev(hi, K) + 1) if d not in hs]
    return iv(S["U"]), iv(S["Vo"]), rng(S["Do"]), iv(S["Ve"]), rng(S["De"])


def J_of(K, kind=None):
    return 4 * K + 3 if (kind or kind_env()) == "J3" else 4 * K + 2
