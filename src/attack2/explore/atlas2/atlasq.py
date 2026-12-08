"""atlasq.py : query the LD atlas written by atlas.cpp.

    import sys; sys.path.insert(0, 'src/attack2/explore/atlas2'); import atlasq
    A = atlasq.Atlas('src/attack2/explore/atlas2/data')        # or data_all (every graceful placement, ALL=1 run)
    for T in A.trees(9):                                       # unlabelled trees with m = 9 edges
        for P in A.placements(9, tree=T.id, cls='LD'):        # cls: 'LD' (all buildable), 'L', 'D', 'mixed', 'G' (all records)
            P.edges        # [(a, b)] on labels 0..m, a < b
            P.cedges       # same edges on canonical vertices (T.edges)
            P.vert(z)      # canonical vertex at label z;  P.label(v): label of canonical vertex v
            P.gaps         # [(g, r)] usable gaps of Lemma IC (r = length of the new bracket)
            P.Lmoves       # [(g, r, receiver_label)]
            P.Dmoves       # [(g1, g2, u_label, v_label)]: u receives X = g1, v receives Y = g2 + 1 (computed in Python)
            P.receivers    # labels receiving a leaf by a legal L move (stored mask)
            P.Dreceivers   # labels in some D pair (stored mask)
            P.removable    # leaf labels whose removal leaves a graceful placement
            P.removableB   # ... leaves an LD-buildable placement
            P.removable_pairs()  # leaf pairs (labels) whose joint removal is graceful; ( , buildable=True) for LD-buildable
            P.tag          # 'L+D', 'L', 'D' or 'mixed' (which single-move closures reach it); P.buildable
    Tree fields: id, n, code (AHU), edges (canonical vertices 0..n-1), vorb (orbit id per vertex), counts dict,
    T.sets[cls][name] with cls in 'LD','L','D','G' and name in zero, Lrecv, Drecv, rem, remB (sets of canonical
    vertices, closed under automorphisms) and Dpair, remPair, remPairB (sets of (u, v), u <= v, closed under
    automorphisms; u == v allowed for Dpair = both leaves on one vertex).
    T.counts_by[cls] (when the run wrote them): vr[v] / vl[v] / vz[v] = number of placements of the class in which some
    vertex of v's orbit is an L-or-D receiver / an L receiver / at label 0; pc[(u,v)] = number in which some pair of the
    orbit of {u,v} is a D pair; allRecv / allLrecv / allRem / allRemB = number of placements in which EVERY vertex is an
    L-or-D receiver / L receiver, every leaf removable / removable to an LD-buildable placement.

Command line:  python3 atlasq.py DATA m [tree_id]   prints a summary of each tree, or the placements of one tree.
"""
import os, sys
import numpy as np

REC = np.dtype([('key', '<u8'), ('perm', '<u8'), ('tree', '<u4'), ('flags', 'u1'), ('pad0', 'u1'), ('zt', 'u1'),
                ('pad1', 'u1'), ('Lr', '<u2'), ('Dr', '<u2'), ('rem', '<u2'), ('remB', '<u2'), ('nD', '<u2'),
                ('nRP', '<u2'), ('nRPB', '<u2'), ('pad2', '<u2')])
CLS = ['LD', 'L', 'D', 'G']


def _bits(x):
    return [i for i in range(32) if x >> i & 1]


def lo_of(key, m):
    return [None] + [(key >> (4 * (d - 1))) & 15 for d in range(1, m + 1)]


def usable_gaps(lo, m):
    out = []
    for g in range(m + 2):
        C = [d for d in range(1, m + 1) if lo[d] < g <= lo[d] + d]
        r = m + 1 - len(C)
        if C == list(range(r, m + 1)):
            out.append((g, r))
    return out


def d_moves(lo, m):
    out = []
    for g1 in range(m + 2):
        for g2 in range(g1, m + 2):
            nl = []
            for d in range(1, m + 1):
                nl.append(d + (lo[d] < g1 <= lo[d] + d) + (lo[d] < g2 <= lo[d] + d))
            if len(set(nl)) < m:
                continue
            e = sorted(set(range(1, m + 3)) - set(nl))
            X, Y = g1, g2 + 1
            old = lambda p: p - (p > X) - (p > Y)
            for lx, ly in ((e[0], e[1]), (e[1], e[0])):
                for p in (X - lx, X + lx):
                    if not (0 <= p <= m + 2) or p in (X, Y):
                        continue
                    for q in (Y - ly, Y + ly):
                        if not (0 <= q <= m + 2) or q in (X, Y):
                            continue
                        out.append((g1, g2, old(p), old(q)))
    return out


def is_graceful(E, mm):
    return sorted(abs(a - b) for a, b in E) == list(range(1, mm + 1))


class Placement:
    def __init__(self, atlas, m, rec, tree):
        self.m, self.rec, self.tree = m, rec, tree
        self.key = int(rec['key']); self.flags = int(rec['flags'])
        self.lo = lo_of(self.key, m)
        self.edges = sorted((self.lo[d], self.lo[d] + d) for d in range(1, m + 1))
        p = int(rec['perm']); self._perm = [(p >> (4 * z)) & 15 for z in range(m + 1)]
        self._inv = {v: z for z, v in enumerate(self._perm)}
        self.buildable = bool(self.flags & 4)
        self.tag = ('L+D' if self.flags & 3 == 3 else 'L' if self.flags & 1 else 'D' if self.flags & 2 else
                    'mixed' if self.buildable else 'not-buildable')
        self.receivers = _bits(int(rec['Lr'])); self.Dreceivers = _bits(int(rec['Dr']))
        self.removable = _bits(int(rec['rem'])); self.removableB = _bits(int(rec['remB']))
        self.nD = int(rec['nD']); self.nRemPairs = int(rec['nRP']); self.nRemPairsB = int(rec['nRPB'])
        self._atlas = atlas

    def vert(self, z): return self._perm[z]
    def label(self, v): return self._inv[v]
    @property
    def cedges(self): return sorted(tuple(sorted((self._perm[a], self._perm[b]))) for a, b in self.edges)
    @property
    def gaps(self): return usable_gaps(self.lo, self.m)
    @property
    def Lmoves(self):
        out = []
        for g, r in self.gaps:
            for u in (g - r, g + r - 1):
                if 0 <= u <= self.m: out.append((g, r, u))
        return out
    @property
    def Dmoves(self): return d_moves(self.lo, self.m)
    def degree(self, z): return sum(z in e for e in self.edges)
    def leaves(self): return [z for z in range(self.m + 1) if self.degree(z) == 1]
    def remove(self, labels):
        """edges after deleting the given leaf labels and closing up; None if not graceful"""
        E = [(a, b) for a, b in self.edges if a not in labels and b not in labels]
        sh = lambda z: z - sum(z > x for x in labels)
        E = [(sh(a), sh(b)) for a, b in E]
        return E if is_graceful(E, self.m - len(labels)) else None
    def removable_pairs(self, buildable=False):
        L = self.leaves(); out = []
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                E = self.remove([L[i], L[j]])
                if E is None: continue
                if buildable and not self._atlas.is_buildable(E, self.m - 2): continue
                out.append((L[i], L[j]))
        return out
    def draw(self):
        """one line per bracket, longest first: the rail picture"""
        s = []
        for d in range(self.m, 0, -1):
            a = self.lo[d]; row = [' '] * (2 * self.m + 1)
            for x in range(a, a + d + 1): row[2 * x] = '-'
            row[2 * a] = '['; row[2 * (a + d)] = ']'
            s.append('%3d %s' % (d, ''.join(row)))
        s.append('    ' + ' '.join(chr(ord('a') + self._perm[z]) for z in range(self.m + 1)) + '   (canonical vertex a=0, b=1, ...)')
        return '\n'.join(s)
    def __repr__(self):
        return 'Placement(m=%d %s %s)' % (self.m, self.tag, ' '.join('%d-%d' % e for e in self.edges))


class Tree:
    def __init__(self, line):
        tok = line.split(); self.id = int(tok[1]); self.n = int(tok[2]); self.code = tok[3]
        i = tok.index('E'); j = tok.index('V'); k = tok.index('C')
        self.edges = [tuple(map(int, e.split('-'))) for e in tok[i + 1:j]]
        self.vorb = list(map(int, tok[j + 1:k]))
        c = list(map(int, tok[k + 1:k + 5])); self.counts = dict(zip(CLS, c))
        self.sets = {}; self.counts_by = {}
    def add_class(self, line):
        tok = line.split(); c = CLS[int(tok[0][1])]; d = {}
        for t in tok[1:]:
            name, val = t.split('=', 1)
            if name in ('zero', 'Lrecv', 'Drecv', 'rem', 'remB'):
                d[name] = set(_bits(int(val, 16)))
            else:
                d[name] = set(tuple(map(int, x.split('.'))) for x in val.split(',') if x)
        self.sets[c] = d
    def add_counts(self, line):
        tok = line.split(); c = CLS[int(tok[0][1])]; d = {}
        for t in tok[1:]:
            name, val = t.split('=', 1)
            if name in ('vr', 'vl', 'vz'): d[name] = list(map(int, val.split(',')))
            elif name == 'pc':
                d[name] = {}
                for x in val.split(','):
                    p, k = x.split(':'); d[name][tuple(map(int, p.split('.')))] = int(k)
            else: d[name] = int(val)
        self.counts_by[c] = d
    def _enc(self, v, par, mark):
        if not hasattr(self, '_nb'):
            self._nb = [[] for _ in range(self.n)]
            for a, b in self.edges: self._nb[a].append(b); self._nb[b].append(a)
        ch = sorted(self._enc(w, v, mark) for w in self._nb[v] if w != par)
        return ('<' if v == mark else '(') + ''.join(ch) + ('>' if v == mark else ')')
    def pair_orbit(self, u, v):
        """canonical name of the automorphism orbit of the unordered pair {u, v} (u == v allowed)"""
        if not hasattr(self, '_po'): self._po = {}
        k = (min(u, v), max(u, v))
        if k not in self._po:
            if u == v: self._po[k] = '=' + self._enc(u, -1, u)
            else:
                a, b = self._enc(u, -1, v), self._enc(v, -1, u); self._po[k] = min(a, b) + '|' + max(a, b)
        return self._po[k]
    def leaves(self):
        deg = [0] * self.n
        for a, b in self.edges: deg[a] += 1; deg[b] += 1
        return [v for v in range(self.n) if deg[v] == 1]
    def __repr__(self): return 'Tree(id=%d n=%d %s)' % (self.id, self.n, ' '.join('%d-%d' % e for e in self.edges))


class Atlas:
    def __init__(self, path):
        self.path = path; self._trees = {}; self._recs = {}; self._keys = {}
        self.suffix = '_all' if os.path.exists(os.path.join(path, 'm1_all.bin')) else ''
    def max_m(self):
        m = 1
        while os.path.exists(os.path.join(self.path, 'm%d%s.bin' % (m + 1, self.suffix))): m += 1
        return m
    def trees(self, m):
        if m not in self._trees:
            T = []
            for line in open(os.path.join(self.path, 'trees%d%s.txt' % (m, self.suffix))):
                if line.startswith('T '): T.append(Tree(line))
                elif line.startswith(' c'): T[-1].add_class(line)
                elif line.startswith(' k'): T[-1].add_counts(line)
            self._trees[m] = T
        return self._trees[m]
    def records(self, m):
        if m not in self._recs:
            self._recs[m] = np.fromfile(os.path.join(self.path, 'm%d%s.bin' % (m, self.suffix)), dtype=REC)
        return self._recs[m]
    def placements(self, m, tree=None, cls='LD'):
        R = self.records(m); T = self.trees(m)
        if tree is not None:
            R = R[R['tree'] == tree]
        f = R['flags']
        sel = {'LD': f & 4 > 0, 'L': f & 1 > 0, 'D': f & 2 > 0, 'mixed': (f & 4 > 0) & (f & 3 == 0),
               'G': np.ones(len(R), bool)}[cls]
        for r in R[sel]:
            yield Placement(self, m, r, T[int(r['tree'])])
    def is_buildable(self, E, m):
        if m not in self._keys:
            R = self.records(m); self._keys[m] = set(int(k) for k in R['key'][R['flags'] & 4 > 0])
        key = 0
        for a, b in E:
            a, b = min(a, b), max(a, b); key |= a << (4 * (b - a - 1))
        return key in self._keys[m]


if __name__ == '__main__':
    A = Atlas(sys.argv[1]); m = int(sys.argv[2])
    if len(sys.argv) > 3:
        t = int(sys.argv[3]); print(A.trees(m)[t])
        for P in A.placements(m, tree=t, cls='G' if A.suffix else 'LD'):
            print(P, 'gaps', P.gaps, 'recv', P.receivers, 'rem', P.removable)
    else:
        for T in A.trees(m):
            print(T, T.counts)
