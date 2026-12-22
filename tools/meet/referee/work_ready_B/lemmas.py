"""Every graceful line with node 0 on slot 0, small sizes. Lemma 1 with every clean set; Lemma 2 by brute force;
the 'same gap' question: M ready at p, M - z ready at p, but not through one common gap."""
import sys, itertools, collections
from r5 import graceful_tree, lift, clean
def lines(n):
    """all graceful lines of trees on slots 0..n-1 (arcs by length, longest first)"""
    def go(d, E, f):
        if d == 0: yield list(E); return
        for a in range(n - d):
            x, y = f[a], f[a + d]
            if x != y:
                g = [x if t == y else t for t in f]; yield from go(d - 1, E + [(a, a + d)], g)
    yield from go(n - 1, [], list(range(n)))
def ports(E, p):
    """slots g >= 1 for a new leaf at p that give a graceful line"""
    n = len(E) + 1; out = []
    for g in range(1, n + 1):
        f = lambda x: x + (x >= g)
        if sorted([abs(f(a) - f(b)) for a, b in E] + [abs(f(p) - g)]) == list(range(1, n + 1)): out.append(g)
    return out
def adj(E):
    A = collections.defaultdict(list)
    for a, b in E: A[a].append(b); A[b].append(a)
    return A
def twin(E, D):
    A = adj(E); n = len(E) + 1; pos = {}; cop = {}; k = 0
    for x in range(n):
        if x in D and A[x][0] > x: cop[x] = k; k += 1; pos[x] = k; k += 1
        else:
            pos[x] = k; k += 1
            if x in D: cop[x] = k; k += 1
    return [(pos[a], pos[b]) for a, b in E] + [(cop[x], pos[A[x][0]]) for x in D], pos, cop
if __name__ == '__main__':
    n1, n2 = int(sys.argv[1]), int(sys.argv[2]); T = V = 0; sizes = collections.Counter()
    for n in range(5, n1 + 1):
        for E in lines(n):
            A = adj(E)
            if len(A[0]) < 3: continue
            lf = [x for x in range(1, n) if len(A[x]) == 1]
            for y in lf:
                p = A[y][0]
                if p == 0 or not clean(E, [y]): continue
                if len(A[p]) < 3: continue          # p inner in T'
                own = [l for l in lf if A[l][0] not in (0, p)]
                CS = [D for k in range(1, len(own) + 1) for D in itertools.combinations(own, k) if clean(E, D)]
                for D in CS:
                    G, pos, cop = twin(E, D); T += 1; sizes[len(D)] += 1; Y = pos[y]
                    ok = graceful_tree(G) and pos[0] == 0 and graceful_tree(lift(G, [Y])) and len(ports(lift(G, [Y]), pos[p] - (Y < pos[p]))) > 0
                    ok = ok and all(clean(G, [pos[l] for l in F]) for F in CS) and clean(G, [Y])
                    V += not ok
    print('Lemma 1: lines T on 5 to', n1, 'nodes; doublings', T, 'by size of set', dict(sizes), 'violations', V)
    for n in range(7, n2 + 1):                       # T' = ((A)[()]()) has A + 5 nodes: v, its leaf, h, p, leaf of p, A leaves
        c = collections.Counter()
        for E in lines(n):
            A = adj(E)
            if len(A[0]) != 3: continue
            deg = sorted((len(A[x]), x) for x in A[0])
            if [d for d, _ in deg] != sorted([1, 2, n - 4]): continue
            for h, p in ([(deg[2][1], deg[1][1])] if n > 6 else []):
                if any(len(A[x]) > 1 for x in A[h] + A[p] if x): continue
                P = ports(E, p)
                if not P: continue
                c['ready lines'] += 1
                for z in A[h]:
                    if z == 0 or not clean(E, [z]): continue
                    Q = ports(lift(E, [z]), p - (z < p)); c['clean z of h'] += 1
                    if Q: c['z step works'] += 1; c['example'] = (E, z, P, Q)
                c['pair of h works'] += any(clean(E, D) and ports(lift(E, D), p - sum(d < p for d in D)) for D in itertools.combinations([x for x in A[h] if x], 2))
        print('Lemma 2: A =', n - 5, dict(c), flush=True)
