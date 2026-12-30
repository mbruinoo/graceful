"""Direct search for a listed piece in an (unrooted) tree, taken literally from CERTIFICATE.md:
any node may be a cut node, a taken branch may point in any direction."""
import itertools
from common import load, parse_forest, canon

class Tree:
    def __init__(self, adj):
        self.adj = adj
        self.n = len(adj)
        col = [None]*self.n; col[0] = 0
        st = [0]
        while st:
            v = st.pop()
            for w in adj[v]:
                if col[w] is None:
                    col[w] = 1-col[v]; st.append(w)
        self.col = col
        self.memo = {}

    def branch(self, v, w, limit):
        """(shape, node set) of the branch at v through w, or None if more than limit nodes."""
        key = (v, w)
        if key not in self.memo:
            nodes = [w]; par = {w: v}; i = 0
            while i < len(nodes) and len(nodes) <= limit:
                x = nodes[i]; i += 1
                for y in self.adj[x]:
                    if y != par[x]:
                        par[y] = x; nodes.append(y)
            if len(nodes) > limit:
                self.memo[key] = None
            else:
                def shape(x):
                    return tuple(sorted(shape(y) for y in self.adj[x] if y != par[x]))
                self.memo[key] = (shape(w), frozenset(nodes))
        return self.memo[key]

class Pieces:
    def __init__(self, lines):
        self.lines = []
        big = 0
        for d in lines:
            need = {j for j, _ in d.get('repair', {}).values()}
            cuts = [(c[0], tuple(sorted(canon(b) for b in parse_forest(c[1]))), i in need)
                    for i, c in enumerate(d['cuts'])]
            self.lines.append((cuts, d))
            big = max(big, max(len(c[1])//2 for c in d['cuts']))
        self.limit = big

    def placements(self, T, forest, cache):
        """all (v, taken node set, full, x) where forest can be taken off at v."""
        r = cache.get(forest)
        if r is None:
            r = []
            want = {}
            for b in forest:
                want[b] = want.get(b, 0) + 1
            for v in range(T.n):
                have = {b: [] for b in want}
                for w in T.adj[v]:
                    br = T.branch(v, w, self.limit)
                    if br and br[0] in have:
                        have[br[0]].append((w, br[1]))
                if any(len(have[b]) < c for b, c in want.items()):
                    continue
                for choice in itertools.product(*[itertools.combinations(have[b], c) for b, c in want.items()]):
                    ws = [x for grp in choice for x in grp]
                    taken = frozenset().union(*[s for _, s in ws])
                    assert len(taken) == sum(len(s) for _, s in ws)
                    kept = set(T.adj[v]) - {w for w, _ in ws}
                    full = len(kept) == 1
                    r.append((v, taken, full, next(iter(kept)) if full else None))
                    if len(r) > 3000:       # enough choices; ignoring more is on the safe side
                        break
                if len(r) > 3000:
                    break
            cache[forest] = r
        return r

    def find(self, T):
        cache = {}
        for cuts, d in self.lines:
            opts = []
            for colour, forest, need in cuts:
                pl = [p for p in self.placements(T, forest, cache) if p[2] or not need]
                opts.append(pl)
            if not all(opts):
                continue
            for flip in (0, 1):
                chosen = []
                def go(i):
                    if i == len(cuts):
                        # a repaired cut's parent must lie in no other taken branch
                        for a, (c, p) in enumerate(zip(cuts, chosen)):
                            if c[2] and any(p[3] in q[1] for b, q in enumerate(chosen) if b != a):
                                return False
                        return True
                    for p in opts[i]:
                        v, taken = p[0], p[1]
                        if T.col[v] != cuts[i][0] ^ flip:
                            continue
                        if any(v == q[0] or v in q[1] or q[0] in taken or taken & q[1] for q in chosen):
                            continue
                        chosen.append(p)
                        if go(i+1):
                            return True
                        chosen.pop()
                    return False
                if go(0):
                    return d, list(chosen)
        return None
