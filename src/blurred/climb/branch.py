# Irreducible branches for a list of bad trees: a rooted tree is irreducible if every rooted subtree has < g nodes or is bad.
# For each: w nodes, b = nodes of the root's colour, and for each depth t of the root from the top of its colour's block
# the most different lengths of a bipartite numbering with the root's colour high (all numberings tried).
import itertools
def rooted(n):                                  # rooted trees as sorted tuples of child trees
    if n == 1: return [()]
    out = set()
    def parts(rem, mx):
        if rem == 0: yield []; return
        for s in range(min(rem, mx), 0, -1):
            for t in R[s]:
                for rest in parts(rem-s, s): yield [t]+rest
    for p in parts(n-1, n-1): out.add(tuple(sorted(p)))
    return sorted(out)
R = {}
for n in range(1, 12): R[n] = rooted(n)
size = lambda t: 1+sum(map(size, t))
def edges(t):
    E = []; col = [0]
    def go(t, me):
        for c in t:
            k = len(col); col.append(1-col[me]); E.append((me, k)); go(c, k)
    go(t, 0); return E, col
def unrooted(t):
    E, col = edges(t); n = len(col); adj = [[] for _ in range(n)]
    for u, v in E: adj[u].append(v); adj[v].append(u)
    canon = lambda v, up: tuple(sorted(canon(u, v) for u in adj[v] if u != up))
    return min(canon(v, -1) for v in range(n))
def best_by_depth(t):
    E, col = edges(t); n = len(col)
    hi = [v for v in range(n) if col[v] == 0]; lo = [v for v in range(n) if col[v] == 1]
    a, b = len(lo), len(hi); res = [0]*b; lab = [0]*n
    for P in itertools.permutations(range(a, n)):
        for v, x in zip(hi, P): lab[v] = x
        tdepth = n-1-lab[0]
        for Q in itertools.permutations(range(a)):
            for v, x in zip(lo, Q): lab[v] = x
            c = len({lab[u]-lab[v] if lab[u] > lab[v] else lab[v]-lab[u] for u, v in E})
            if c > res[tdepth]: res[tdepth] = c
    return a, b, res
def S(*legs):                                   # spider, rooted at the centre
    def path(k): return () if k == 1 else (path(k-1),)
    return tuple(sorted(path(k) for k in legs))
BAD = {"P4": S(1, 2), "K13": S(1, 1, 1), "Y": S(2, 2, 2), "8a": S(2, 2, 2, 1),
       "8b": tuple(sorted([((),), ((),), ((), ())]))}
if __name__ == "__main__":
    bad = {unrooted(t): k for k, t in BAD.items()}
    irr = {}
    for n in range(1, 9):
        for t in R[n]:
            if all(c in irr for c in t) and (n < 4 or unrooted(t) in bad):
                irr[t] = bad.get(unrooted(t), "%d" % n)
    for t, name in irr.items():
        a, b, res = best_by_depth(t)
        print(name, t, "w", size(t), "b", b, "by depth", res)
