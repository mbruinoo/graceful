"""lob.py -- leafy lobsters, nested seeds, and the outward two-pointer walk (replayed literally).

A leafy lobster is given as hubs h_1..h_L (a path), hub j with beta_j >= 1 own leaves and a list
arms_j of arm sizes (each arm = a vertex with s >= 1 leaves, pendant at h_j).

Seed (REPORT §1): the caterpillar K + (z_j seed leaves of h_j), placed nested:
    labels:  [h1, B2, h3, B4, ...] followed by reverse([B1, h2, B3, h4, ...])
where B_j = block of h_j's seed neighbours other than spine neighbours (arms + z_j seed leaves) in a
chosen order.  The critical gap sits between the two sequences (r = 1).

Rows   (left of the gap, from the gap outward) = reverse of the left sequence.
Columns (right of the gap, outward)            = the right sequence read from the gap outward.

Walk letters (outward staircase): 'v' = feed the current column, the row pointer moves out one line;
'h' = feed the current row, the column pointer moves out one line.  Excursions 'xr' / 'xc' feed the
current row / column twice and return.

replay() performs every insertion on an explicit placement, checking Lemma IC from scratch
(conv.insert), and finally checks the tree.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'walk'))
from conv import insert, Illegal  # noqa: E402


class Lobster:
    def __init__(self, betas, arms):
        assert len(betas) == len(arms) >= 1
        self.betas = list(betas)
        self.arms = [list(a) for a in arms]
        self.L = len(betas)

    def n(self):
        return sum(1 + b + sum(1 + s for s in a) for b, a in zip(self.betas, self.arms))

    def edges(self):
        """canonical vertex names: ('h',j), ('a',j,i), ('l',j,t) hub leaf, ('al',j,i,t) arm leaf."""
        E = []
        for j in range(self.L):
            if j: E.append((('h', j - 1), ('h', j)))
            for t in range(self.betas[j]): E.append((('h', j), ('l', j, t)))
            for i, s in enumerate(self.arms[j]):
                E.append((('h', j), ('a', j, i)))
                for t in range(s): E.append((('a', j, i), ('al', j, i, t)))
        return E

    def __repr__(self):
        return 'L%d ' % self.L + ' | '.join('b%d:%s' % (b, ','.join(map(str, a))) for b, a in zip(self.betas, self.arms))


def seed_sequences(L):
    """left and right sequences as lists of ('H', j) / ('B', j) items (0-based hubs)."""
    left, right = [], []
    for j in range(L):
        if j % 2 == 0:
            left.append(('H', j)); right.append(('B', j))
        else:
            right.append(('H', j)); left.append(('B', j))
    return left, right


def build_seed(lob, blocks):
    """blocks[j] = ordered list of vertex names for B_j (outer-to-inner along its sequence as listed in
    the sequence, i.e. in increasing label order for left blocks and decreasing label order for right).
    Returns placement P (edges as label pairs), lab (label -> vertex), gap g (critical)."""
    left, right = seed_sequences(lob.L)
    def expand(seq):
        out = []
        for kind, j in seq:
            out += [('h', j)] if kind == 'H' else list(blocks[j])
        return out
    lseq, rseq = expand(left), expand(right)
    lab = lseq + rseq[::-1]
    pos = {v: i for i, v in enumerate(lab)}
    # seed edges: spine + each hub to its block
    E = []
    for j in range(lob.L):
        if j: E.append((('h', j - 1), ('h', j)))
        for v in blocks[j]: E.append((('h', j), v))
    P = [tuple(sorted((pos[a], pos[b]))) for a, b in E]
    m = len(P)
    if sorted(b - a for a, b in P) != list(range(1, m + 1)):
        raise Illegal('seed not graceful')
    # nested check: brackets sorted by length are nested
    Ps = sorted(P, key=lambda e: e[1] - e[0])
    for (a1, b1), (a2, b2) in zip(Ps, Ps[1:]):
        if not (a2 <= a1 and b1 <= b2): raise Illegal('seed not nested')
    return P, lab, len(lseq)


def replay(lob, blocks, moves, gap=None):
    """moves: list of 'H-','H+','V-','V+' in the convention of band2/PROOF §3.4 (H feeds the right
    receiver, V the left one; '-' is the outward move here: H- keeps the gap, r+1; V- gap+1, r+1;
    H+ gap+1, r same; V+ gap stays, r same).  New points get names ('al',...) / ('l',...) by the
    receiver: arm -> next arm leaf, hub -> next hub leaf.  Returns final (P, lab)."""
    P, lab, g = build_seed(lob, blocks)
    if gap is not None: g = gap
    cnt = {}
    for mv in moves:
        m = len(P)
        cross = sorted(b - a for a, b in P if a < g <= b)
        r = m + 1 - len(cross)
        if cross != list(range(r, m + 1)): raise Illegal('gap %d not usable' % g)
        t = g + r - 1 if mv[0] == 'H' else g - r
        if not (0 <= t <= m): raise Illegal('receiver missing for %s' % mv)
        v = lab[t]
        if v[0] == 'a': k = ('al', v[1], v[2])
        elif v[0] == 'h': k = ('l', v[1])
        else: raise Illegal('fed a non-receiver %r' % (v,))
        c = cnt.get(k, 0); cnt[k] = c + 1
        w = k + (('f', c),)
        P, lab, _ = insert(P, lab, g, t, w)
        # next gap: just left of the new point (g) or just right (g+1)
        right = {'H-': False, 'H+': True, 'V-': True, 'V+': False}[mv]
        if right: g += 1
    return P, lab, cnt


def check_final(lob, P, lab, cnt, blocks):
    """the final labelled tree is the lobster: compare degree data up to naming."""
    m = len(P)
    if sorted(b - a for a, b in P) != list(range(1, m + 1)): return 'not graceful'
    if m + 1 != lob.n(): return 'wrong size %d vs %d' % (m + 1, lob.n())
    # rebuild adjacency in canonical structure
    seedleaves = {j: sum(1 for v in blocks[j] if v[0] == 'l') for j in range(lob.L)}
    for j in range(lob.L):
        got = seedleaves[j] + cnt.get(('l', j), 0)
        if got != lob.betas[j]: return 'hub %d has %d leaves, want %d' % (j, got, lob.betas[j])
        for i, s in enumerate(lob.arms[j]):
            if cnt.get(('al', j, i), 0) != s: return 'arm %d.%d got %d want %d' % (j, i, cnt.get(('al', j, i), 0), s)
    # structural: every new point is a leaf (degree 1) and the edge set is a tree
    deg = [0] * (m + 1)
    for a, b in P: deg[a] += 1; deg[b] += 1
    for x, v in enumerate(lab):
        if isinstance(v[-1], tuple) and v[-1][0] == 'f' and deg[x] != 1: return 'fed point not a leaf'
    return 'ok'
