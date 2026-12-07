# Referee BP: name-tracked builds.  Every insertion is checked from scratch (crossing set, Lemma IC),
# and every insertion is recorded by vertex NAMES (left neighbour of the gap, right neighbour,
# receiver, new vertex), so a build can be replayed in another order or mirrored.
from bp import usable, insert, is_graceful, peel_ends

class Build:
    def __init__(self, edges, names):
        assert is_graceful(edges) and len(set(names)) == len(names) == len(edges) + 1
        self.E = list(edges); self.N = list(names); self.ops = []; self.k = 0

    def m(self): return len(self.E)

    def feed(self, g, side, r_claim, expect=None, newname=None):
        m = self.m(); r = usable(self.E, g)
        assert r is not None, ('gap not usable', g)
        assert r_claim is None or r == r_claim, ('r differs', g, r, r_claim)
        t = g - r if side == 'a' else g + r - 1
        assert 0 <= t <= m, ('receiver missing', g, r, side)
        fed = self.N[t]
        if expect is not None:
            ok = expect(fed) if callable(expect) else fed == expect
            assert ok, ('fed the wrong vertex', fed, expect)
        if newname is None:
            self.k += 1; newname = ('leaf', fed, self.k)
        left = self.N[g - 1] if g >= 1 else None
        right = self.N[g] if g <= m else None
        self.ops.append((left, right, fed, newname))
        self.E, self.N = insert(self.E, self.N, g, t, newname)
        assert is_graceful(self.E)
        return newname, (g if side == 'a' else g + 1)

    def run(self, g, r, word, expects=None):
        for idx, ch in enumerate(word):
            ex = expects[idx] if expects else None
            _, g = self.feed(g, ch, r, ex)
        return g

    def top(self, joined_to_label0_check=None):
        """end insertion at gap m+1 (joined to label 0)."""
        return self.feed(self.m() + 1, 'a', self.m() + 1)

    def bottom(self):
        """end insertion at gap 0 (joined to label m)."""
        return self.feed(0, 'b', self.m() + 1)

    def label(self, name): return self.N.index(name)

def flip(E, N):
    m = len(E)
    return [(m - b, m - a) for a, b in E], list(reversed(N))

def replay(edges, names, ops):
    """replay ops (by names) from the given placement; each checked by Lemma IC from scratch."""
    E, N = list(edges), list(names)
    for left, right, rec, new in ops:
        m = len(E)
        if left is None: g = 0
        elif right is None: g = m + 1
        else:
            g = N.index(left) + 1
            assert g <= m and N[g] == right, ('gap neighbours changed', left, right)
        r = usable(E, g); assert r is not None, ('replay: gap not usable',)
        t = N.index(rec); assert t in (g - r, g + r - 1), ('replay: not a receiver',)
        E, N = insert(E, N, g, t, new); assert is_graceful(E)
    return E, N

def mirror_ops(ops):
    return [(r, l, rec, new) for l, r, rec, new in ops]

def same(E1, N1, E2, N2):
    """same labelled placement, as named vertices."""
    if N1 != N2: return False
    return sorted(tuple(sorted(e)) for e in E1) == sorted(tuple(sorted(e)) for e in E2)

def is_end_op(op): return op[0] is None or op[1] is None
