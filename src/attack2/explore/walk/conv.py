# Conveyor machinery shared by the walk builders.
#
# Placement: list of edges (lo, hi) on labels 0..m, plus lab[x] = tree vertex at label x.
# insert(P, lab, g, t, w): new point at gap g (slot before old label g), joined to old label t, carrying
#   tree vertex w.  Legal iff Lemma IC holds; we check it from scratch (crossing set = r..m, and t is
#   g-r or g+r-1) AND by the direct test that all lengths 1..m+1 occur once.
import random, sys

class Illegal(Exception): pass

def ic_check(P, m, g, t):
    """Lemma IC from scratch: brackets crossing gap g must be exactly lengths r..m; t must be g-r or g+r-1."""
    cross = sorted(b - a for a, b in P if a < g <= b)
    r = m + 1 - len(cross)
    if cross != list(range(r, m + 1)): raise Illegal(f'gap {g}: crossing set {cross[:6]}.. not an upper interval')
    if t not in (g - r, g + r - 1): raise Illegal(f'gap {g}: receiver label {t} is not g-r={g-r} or g+r-1={g+r-1}')
    return r

def insert(P, lab, g, t, w):
    m = len(P)
    r = ic_check(P, m, g, t)
    sh = lambda x: x + 1 if x >= g else x
    Q = [(sh(a), sh(b)) for a, b in P] + [tuple(sorted((g, sh(t))))]
    if sorted(b - a for a, b in Q) != list(range(1, m + 2)): raise Illegal('not graceful (IC said yes?)')
    lab2 = lab[:g] + [w] + lab[g:]
    return Q, lab2, r

def star_seed(centre, leaves):
    """centre at 0, leaves at 1..len(leaves) (nested: built by top insertions)."""
    P = [(0, i) for i in range(1, len(leaves) + 1)]
    return P, [centre] + list(leaves)

def check_tree(P, lab, edges):
    got = set(frozenset((lab[a], lab[b])) for a, b in P)
    want = set(frozenset(e) for e in edges)
    return got == want and sorted(b - a for a, b in P) == list(range(1, len(P) + 1))

def replay_run(P, lab, g, r, moves):
    """moves: list of (side, newvertex) with side 'a' (left receiver g-r) or 'b' (right receiver g+r-1).
    Every insertion is checked by Lemma IC from scratch.  Returns final placement."""
    for side, w in moves:
        t = g - r if side == 'a' else g + r - 1
        P, lab, r2 = insert(P, lab, g, t, w)
        if r2 != r: raise Illegal(f'r changed {r}->{r2}')
        if side == 'b': g += 1
    return P, lab, g
