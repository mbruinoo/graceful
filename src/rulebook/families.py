"""Sort the trees of y.txt (no longest-first build in any cut order, rule S) into families."""
import sys, collections

def adj(es):
    g = collections.defaultdict(set)
    for e in es:
        a, b = map(int, e.split("-")); g[a].add(b); g[b].add(a)
    return g

def code(g, v, p=None):
    return "(" + "".join(sorted(code(g, w, v) for w in g[v] if w != p)) + ")"

def canon(g):
    live, deg = set(g), {v: len(g[v]) for v in g}
    while len(live) > 2:
        out = [v for v in live if deg[v] <= 1]
        for v in out:
            live.discard(v)
            for w in g[v]:
                deg[w] -= 1
    return min(code(g, v) for v in live)

def delete(g, S):
    return {v: {w for w in g[v] if w not in S} for v in g if v not in S}

trees = [(int(l.split()[1]), adj(l[2:].split("|")[0].split()[1:])) for l in open(sys.argv[1]) if l.startswith("E ")]
bad = {canon(g) for _, g in trees}
for n in sorted({n for n, _ in trees}):
    T = [g for m, g in trees if m == n]
    grown = sum(any(canon(delete(g, {v})) in bad for v in g if len(g[v]) == 1) for g in T)
    diam = collections.Counter()
    legs2 = collections.Counter()
    for g in T:
        def far(s):
            d, q = {s: 0}, [s]
            for v in q:
                for w in g[v]:
                    if w not in d:
                        d[w] = d[v] + 1; q.append(w)
            return q[-1], d
        a, _ = far(next(iter(g))); b, d = far(a)
        diam[d[b] + 1] += 1
        legs2[sum(1 for v in g if len(g[v]) == 2 and any(len(g[w]) == 1 for w in g[v]))] += 1
    print(f"{n} nodes: {len(T)} trees; one leaf added to a smaller one on the list: {grown}; "
          f"nodes on a longest path {dict(sorted(diam.items()))}; number of pendant paths of 2 nodes {dict(sorted(legs2.items()))}")
