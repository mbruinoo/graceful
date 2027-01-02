# Referee A, Theorem N section 5, written from the page only: a real labelling by
# outer opening with the special edge e-i (backtracking), shift passes, inner
# opening (solved state with exceptions, then moving rounds), and the meeting.
import random, sys

def C2(x): return x*(x-1)//2

class Stop(Exception): pass

def solve(nodes, deg, edges_wanted, sums_of, bad, final, rng, limit=20000):
    """forest: one edge for each wanted sum, exact degrees, no cycle, no forbidden merge"""
    res = dict(deg); cnt = [0]
    par = {v: v for v in nodes}; tags = {v: set(t for t in [v] if v in bad[1]) for v in nodes}
    def find(v):
        while par[v] != v: v = par[v]
        return v
    todo = set(edges_wanted); out = []
    def options(z):
        r = []
        for (a, b) in sums_of[z]:
            if res[a] and res[b]:
                ra, rb = find(a), find(b)
                if ra != rb and not any((s, t) in bad[0] or (t, s) in bad[0] for s in tags[ra] for t in tags[rb]):
                    r.append((a, b, ra, rb))
        return r
    def rec():
        if not todo:
            return final(out, find)
        cnt[0] += 1
        if cnt[0] > limit: raise Stop
        best = None
        for z in todo:
            o = options(z)
            if best is None or len(o) < len(best[1]): best = (z, o)
            if len(o) <= 1: break
        z, o = best; rng.shuffle(o); todo.remove(z)
        for a, b, ra, rb in o:
            res[a] -= 1; res[b] -= 1; old = tags[ra]
            par[rb] = ra; tags[ra] = old | tags[rb]; out.append((a, b, z))
            if rec(): return True
            out.pop(); tags[ra] = old; par[rb] = rb; res[a] += 1; res[b] += 1
        todo.add(z)
        return False
    return out if rec() else None

def outer(k, V0, npass, rng):
    """spider with three legs, centre = v on left place 0; legs a,b,c; leg c carries e-i"""
    p = 2*k-1
    ystar = V0 + p*(npass+1)
    for _ in range(100000):
        sides = [rng.choice('XY') for _ in range(3)]
        delta = -1 + sides.count('X'); U = V0+k-1+delta; V = V0
        need = ystar + k*(k-1) + C2(delta)            # (I4'): S - y* = k(k-1)+C2(delta)
        size = {'X': U-p, 'Y': V}
        pl = [rng.randrange(1 if s == 'X' else 0, size[s]) for s in sides[:2]]
        last = need - sum(pl)
        if not (1 <= last < size[sides[2]]): continue
        leaves = [(sides[0], pl[0]), (sides[1], pl[1]), (sides[2], last)]
        if len(set(leaves)) < 3: continue
        e = ('X', rng.randrange(1, U-p))
        if e in leaves: continue
        nodes = [('X', i) for i in range(U)] + [('Y', j) for j in range(V)]
        deg = {v: 2 for v in nodes}; cen = ('X', 0); a, b, c = leaves
        deg[cen] = 3
        for w in leaves: deg[w] = 1
        deg[e] = 1
        for i in range(U-p, U): deg[('X', i)] = 1
        assert sum(deg.values()) == 2*(U+V-k-1), (sum(deg.values()), U, V, k)
        sums = list(range(U+V-k)); sp = e[1]+ystar
        if sp not in sums: continue
        sums.remove(sp)                                # the special edge pays this sum
        sums_of = {z: [(('X', x), ('Y', z-x)) for x in range(U) if 0 <= z-x < V] for z in sums}
        special = [cen, a, b, c, e]
        bad = (set((s, t) for s in special for t in special if s != t and {s, t} != {c, e}), set(special))
        final = lambda out, find: find(c) == find(e)
        try:
            out = solve(nodes, deg, sums, sums_of, bad, final, rng)
        except Stop:
            continue
        if out is None: continue
        edges = [(u, w) for u, w, z in out]
        return dict(U=U, V=V, edges=edges, e=e, ystar=ystar, k=k, delta=delta, cen=cen)
    raise RuntimeError('no outer opening found')

def passes(o, n):
    k = o['k']; p = 2*k-1; U, V, edges = o['U'], o['V'], list(o['edges'])
    for _ in range(n):
        for i in range(p):
            edges.append((('X', U-p+i), ('Y', V+(i+k-1) % p)))
            edges.append((('X', U+(i+k-1) % p), ('Y', V+i)))
        U += p; V += p
    return U, V, edges

def state_with_exceptions(r, V, exc, rng):
    """state r: X has r places more than Y, marks the last 2r of X, sums 0..U+V-r-1.
    exc = [(list, i, j)] : an edge i -- i+j inside one list, paying the sum j-1"""
    U = V+r
    nodes = [('A', i) for i in range(U)] + [('B', j) for j in range(V)]
    deg = {v: 2 for v in nodes}
    for i in range(U-2*r, U): deg[('A', i)] = 1
    for L, i, j in exc:
        assert deg[(L, i)] == 2 and deg[(L, i+j)] == 2
        deg[(L, i)] -= 1; deg[(L, i+j)] -= 1
    sums = [z for z in range(U+V-r) if z not in [j-1 for L, i, j in exc]]
    sums_of = {z: [(('A', x), ('B', z-x)) for x in range(U) if 0 <= z-x < V] for z in sums}
    exn = [(L, i) for L, i, j in exc] + [(L, i+j) for L, i, j in exc]
    for _ in range(100000):
        # each exception on its own path: the ends of different exceptions are not merged
        bad = (set(((L, i), (M, s)) for L, i, j in exc for M, s, t in exc if (L, i) != (M, s)), set((L, i) for L, i, j in exc) | set((L, i+j) for L, i, j in exc))
        for L, i, j in exc:
            for M, s, t in exc:
                if (L, i) != (M, s):
                    for x in [(L, i), (L, i+j)]:
                        for y in [(M, s), (M, s+t)]:
                            bad[0].add((x, y))
        par = {}
        # pre-merge the two ends of every exception by listing the edge first
        def final(out, find): return True
        try:
            out = solve_pre(nodes, deg, sums, sums_of, bad, [((L, i), (L, i+j)) for L, i, j in exc], final, rng)
        except Stop:
            continue
        if out is not None:
            return U, V, [(u, w) for u, w, z in out] + [((L, i), (L, i+j)) for L, i, j in exc]
    raise RuntimeError('no state')

def solve_pre(nodes, deg, sums, sums_of, bad, pre, final, rng):
    # exception edges as forced "sums" with a single option
    sums_of = dict(sums_of); wanted = list(sums)
    for n, (a, b) in enumerate(pre):
        sums_of[('exc', n)] = [(a, b)]; wanted.append(('exc', n))
    d = dict(deg)
    for a, b in pre: d[a] += 1; d[b] += 1
    out = solve(nodes, d, wanted, sums_of, bad, final, rng)
    if out is None: return None
    return [t for t in out if not isinstance(t[2], tuple)]

def rounds(U, V, edges, r, k):
    while r < k:
        ends = [('A', U-2*r+i) for i in range(2*r)] + [('A', U)]
        block2 = [('A', U+1+i) for i in range(2*r+1)]
        ys = [('B', V+i) for i in range(2*r+1)]
        for blk in (ends, block2):
            for i in range(2*r+1):
                edges.append((blk[i], ys[(i+r) % (2*r+1)]))
        U += 2*r+2; V += 2*r+1; r += 1
        check_state(U, V, edges, r)
    return U, V, edges

def check_state(U, V, edges, r):
    assert U == V+r
    d = {}; sums = []
    for a, b in edges:
        d[a] = d.get(a, 0)+1; d[b] = d.get(b, 0)+1
        if a[0] != b[0]: sums.append(a[1]+b[1])
        else: sums.append(abs(a[1]-b[1])-1)
    assert sorted(sums) == list(range(U+V-r)), 'sums'
    for i in range(U): assert d.get(('A', i), 0) == (1 if i >= U-2*r else 2), ('deg', i)
    for j in range(V): assert d.get(('B', j), 0) == 2

def meet(o, npass, inner, k, rng):
    p = 2*k-1
    U, V, oe = passes(o, npass)
    Ui, Vi, ie = inner
    assert Ui == Vi+k and V+p == o['ystar']
    n1 = U+V; n2 = Ui+Vi; N = n1+n2-1
    def lab_o(v): return v[1] if v[0] == 'X' else N-v[1]
    def lab_i(v):
        if v[0] == 'A': return N-(V+Ui-1-v[1])
        return U+Vi-1-v[1]
    E = [(lab_o(a), lab_o(b)) for a, b in oe]
    E.append((lab_o(o['e']), N-o['ystar']))
    E += [(lab_i(a), lab_i(b)) for a, b in ie]
    marks_in = [N-(V+j) for j in range(2*k)]
    assert set(marks_in) == set(lab_i(('A', a)) for a in range(Ui-2*k, Ui))
    for i in range(p):
        E.append((U-p+i, N-(V+(i+k-1) % p)))
    assert len(E) == N, ('edges', len(E), N)
    lengths = sorted(abs(a-b) for a, b in E)
    assert lengths == list(range(1, N+1)), 'lengths'
    par = list(range(N+1))
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    tree = True
    for a, b in E:
        if find(a) == find(b): tree = False; break
        par[find(a)] = find(b)
    return tree, N, E

if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    done = 0
    for (k, V0, npass, r0, Vin0, exc) in [
            (5, 26, 0, 0, 0, []), (5, 30, 1, 0, 0, []),
            (5, 26, 0, 5, 15, [('A', 1, 1), ('B', 3, 2)]),
            (5, 34, 2, 5, 15, [('A', 3, 1), ('B', 1, 2)]),
            (5, 30, 1, 3, 5, [('A', 0, 1), ('B', 1, 2)])]:
        if exc:
            C = sum(2*i+1 for L, i, j in exc); assert r0*r0 == Vin0+C
        good = 0; tries = 0
        while good < 2 and tries < 200:
            tries += 1
            o = outer(k, V0, npass, rng)
            if exc:
                Ui, Vi, ie = state_with_exceptions(r0, Vin0, exc, rng); check_state(Ui, Vi, ie, r0)
            else:
                Ui, Vi, ie = 0, 0, []
            Ui, Vi, ie = rounds(Ui, Vi, ie, r0, k)
            tree, N, E = meet(o, npass, (Ui, Vi, ie), k, rng)
            if tree:
                deg0 = sum(1 for a, b in E if 0 in (a, b))
                assert deg0 == 3
                good += 1
        print('k=%d V0=%d passes=%d inner r0=%d exceptions=%d: %d graceful trees (N=%d, v of degree 3 on 0) in %d tries; all numbers and lengths once in every try' % (k, V0, npass, r0, len(exc), good, N, tries), flush=True)
