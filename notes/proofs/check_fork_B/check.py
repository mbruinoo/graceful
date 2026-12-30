"""Reader B's check of notes/proofs/fork_B_30dec.md. Written from the statement alone.
usage: check.py            all checks, exit 0 if they pass
       check.py --control  claims 'no labelling' from L = 1 on; must exit 1
"""
import sys, itertools

def tree(L):
    E = [('c', 'a'), ('a', 'b'), ('b', 'x'), ('b', 'y')]
    for i in range(L):
        E += [('c', 'p%d' % i), ('p%d' % i, 'q%d' % i)]
    return E

def choice(L):
    N = 2 * L + 4
    return N, {'b': 0, 'a': N, 'x': N - 1, 'y': N - 2}

def is_graceful(E, f):
    N = len(E)
    nodes = {v for e in E for v in e}
    return (set(f) == nodes and sorted(f.values()) == list(range(N + 1))
            and sorted(abs(f[u] - f[v]) for u, v in E) == list(range(1, N + 1)))

def search(L, fixed):
    """Complete backtracking, lengths placed from the largest down.
    Only symmetry used: the L legs are interchangeable, so an untouched leg is
    entered only if it is the first untouched one."""
    E = tree(L)
    N = len(E)
    nb = {}
    for u, v in E:
        nb.setdefault(u, []).append(v)
        nb.setdefault(v, []).append(u)
    f, used, lens = {}, set(), set()

    def put(v, k):
        if not 0 <= k <= N or k in used:
            return None
        new = [abs(k - f[w]) for w in nb[v] if w in f]
        if len(set(new)) != len(new) or any(d in lens for d in new):
            return None
        f[v] = k; used.add(k); lens.update(new)
        return (v, k, new)

    def undo(t):
        v, k, new = t
        del f[v]; used.discard(k); lens.difference_update(new)

    for v, k in fixed.items():
        if put(v, k) is None:
            return None

    def first_free_leg():
        for i in range(L):
            if 'p%d' % i not in f and 'q%d' % i not in f:
                return i
        return L

    def rec(d):
        while d and d in lens:
            d -= 1
        if not d:
            return dict(f)
        lead = first_free_leg()
        for u, v in E:
            if u in f and v in f:
                continue
            leg = [int(w[1:]) for w in (u, v) if w[0] in 'pq']
            if leg and 'p%d' % leg[0] not in f and 'q%d' % leg[0] not in f and leg[0] != lead:
                continue
            if u in f or v in f:
                s, t = (u, v) if u in f else (v, u)
                for k in (f[s] - d, f[s] + d):
                    a = put(t, k)
                    if a:
                        r = rec(d); undo(a)
                        if r:
                            return r
            else:
                for low in range(0, N - d + 1):
                    for i, j in ((low, low + d), (low + d, low)):
                        a = put(u, i)
                        if not a:
                            continue
                        b = put(v, j)
                        if b:
                            r = rec(d); undo(b)
                            if r:
                                undo(a); return r
                        undo(a)
        return None

    return rec(N)

def brute(L):
    """All placings of 1..N-3 on c and the legs; count the graceful ones."""
    N, f0 = choice(L)
    free = ['c'] + [s + str(i) for i in range(L) for s in 'pq']
    return sum(is_graceful(tree(L), {**f0, **dict(zip(free, P))})
               for P in itertools.permutations(range(1, N - 2)))

def need(ok, what):
    if not ok:
        print('FAIL:', what)
        sys.exit(1)

def main():
    control = '--control' in sys.argv
    for L in range(1 if control else 2, 12):
        N, f0 = choice(L)
        r = search(L, f0)
        need(r is None, 'a labelling exists at L=%d: %s' % (L, r))
        print('L=%d n=%d: no labelling (complete search)' % (L, 2 * L + 5), flush=True)

    # L = 1: the stated labelling, and the search finds one
    N, f0 = choice(1)
    stated = {**f0, 'c': 3, 'p0': 1, 'q0': 2}
    need(is_graceful(tree(1), stated), 'stated L=1 labelling')
    r = search(1, f0)
    need(r is not None and is_graceful(tree(1), r), 'search misses L=1')
    # second method, sharing only is_graceful
    need([brute(L) for L in (1, 2, 3)] == [1, 0, 0], 'brute force L=1..3')
    # the search is not vacuous for large L: with y left free it finds labellings
    for L in range(2, 7):
        N, f0 = choice(L)
        del f0['y']
        r = search(L, f0)
        need(r is not None and is_graceful(tree(L), r), 'two edges fixed, L=%d' % L)
    print('L=1 labelling, brute force, two-edge searches: ok')

    # the arithmetic steps of the hand proof, and the parity exchange
    for L in range(1, 201):
        E = tree(L)
        N, f0 = choice(L)
        need(len(E) == N, 'size')
        deg = {}
        for e in E:
            for v in e:
                deg[v] = deg.get(v, 0) + 1
        need(sum(d > 1 for d in deg.values()) == L + 3, 'non-leaf count')
        free = [v for v in deg if v not in f0]
        need(sorted(free) == sorted(['c'] + [s + str(i) for i in range(L) for s in 'pq']), 'free nodes')
        g = dict(f0, p0=1, q0=2)
        g.update(zip([v for v in free if v not in ('p0', 'q0')], range(3, N - 2)))
        h = dict(g, p0=2, q0=1)
        even = lambda m: sum(m[v] for v in deg if deg[v] % 2 == 0) % 2
        need(sorted(g.values()) == list(range(N + 1)) and {even(g), even(h)} == {0, 1}, 'parity')
        if L >= 2:
            R = range(1, N - 2)
            pairs = lambda d: [(i, j) for i in R for j in R if j - i == d]
            need(max(R) - min(R) == N - 4, 'N-3 only on a-c')
            need(max(abs(k - 3) for k in R) == N - 6, 'reach of c')
            need(pairs(N - 4) == [(1, N - 3)], 'length N-4')
            need(pairs(N - 5) == [(1, N - 4), (2, N - 3)], 'length N-5')
            need(all(set(P) & {1, N - 3} for P in pairs(N - 5)), 'shared number')
    print('proof steps and parity, L up to 200: ok')
    print('PASS')

main()
