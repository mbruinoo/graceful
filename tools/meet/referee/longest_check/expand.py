"""Formula (1) built from scratch: all forests E with pairs from D_i (i in I), N(E,T) by search."""
import itertools, math
def forests(I):
    D = [[(a, i - 1 - a) for a in range(i)] for i in I]
    subsets = [[c for r in range(1, len(d) + 1) for c in itertools.combinations(d, r)] for d in D]
    out = []
    for choice in itertools.product(*subsets):
        E = [p for s in choice for p in s]
        par = {}
        def find(x):
            while par.setdefault(x, x) != x: x = par[x]
            return x
        for a, b in E:
            x, y = find(('l', a)), find(('h', b))
            if x == y: break
            par[x] = y
        else:
            out.append([(('l', a), ('h', b)) for a, b in E])
    return out

def shape(E):
    nb = {}
    for u, v in E:
        nb.setdefault(u, []).append(v); nb.setdefault(v, []).append(u)
    seen = set(); comps = []
    def f(u, p):
        return '(' + ''.join(sorted(f(v, u) for v in nb[u] if v != p)) + ')'
    for s in nb:
        if s in seen: continue
        st = [s]; c = []
        seen.add(s)
        while st:
            u = st.pop(); c.append(u)
            for v in nb[u]:
                if v not in seen: seen.add(v); st.append(v)
        comps.append(min(f(u, None) for u in c))
    return tuple(sorted(comps))

def N(E, a):
    """one-to-one maps of the forest E into the tree with adjacency a"""
    nb = {}
    for u, v in E:
        nb.setdefault(u, []).append(v); nb.setdefault(v, []).append(u)
    order, par, seen = [], {}, set()
    for s in nb:
        if s in seen: continue
        st = [(s, None)]
        while st:
            u, p = st.pop()
            if u in seen: continue
            seen.add(u); order.append(u); par[u] = p
            st.extend((v, u) for v in nb[u] if v != p)
    img, used = {}, [False] * len(a)
    def go(k):
        if k == len(order): return 1
        u = order[k]; p = par[u]; t = 0
        for x in (range(len(a)) if p is None else a[img[p]]):
            if not used[x]:
                used[x] = True; img[u] = x
                t += go(k + 1)
                used[x] = False
        return t
    return go(0)
