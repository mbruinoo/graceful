"""Is "needs max debt 2" inherited when a leaf is added? And which trees needing 2 are minimal
(every leaf deletion gives a tree that needs at most 1)?
Reads md_<n>.txt (or md_<n>_<p>.txt parts) written by mindebt: lines "D : u v u v ...".
Usage: python3 -B heredity.py 10 17
"""
import sys, glob, collections

def canon(edges, n):
    adj = collections.defaultdict(list)
    for u, v in edges:
        adj[u].append(v); adj[v].append(u)
    deg = {v: len(adj[v]) for v in range(n)}
    leaves = [v for v in range(n) if deg[v] <= 1]; rem = n
    while rem > 2:
        nl = []; rem -= len(leaves)
        for v in leaves:
            for w in adj[v]:
                deg[w] -= 1
                if deg[w] == 1: nl.append(w)
        leaves = nl
    def c(v, p):
        return "(" + "".join(sorted(c(w, v) for w in adj[v] if w != p)) + ")"
    if len(leaves) == 1: return c(leaves[0], -1)
    a, b = sorted([c(leaves[0], leaves[1]), c(leaves[1], leaves[0])])
    return a + "|" + b

def load(n):
    out = {}
    for f in glob.glob(f"md_{n}.txt") + glob.glob(f"md_{n}_*.txt"):
        for line in open(f):
            d, rest = line.split(":")
            nums = list(map(int, rest.split()))
            edges = list(zip(nums[::2], nums[1::2]))
            out[canon(edges, n)] = (int(d), edges)
    return out

lo, hi = int(sys.argv[1]), int(sys.argv[2])
data = {n: load(n) for n in range(lo, hi + 1)}
for n in range(lo + 1, hi + 1):
    bad = 0; tot = 0
    for key, (d, edges) in data[n - 1].items():
        for v in range(n - 1):
            e2 = edges + [(v, n - 1)]
            tot += 1
            if canon(e2, n) not in data[n]:
                bad += 1
                if bad <= 2:
                    print(f"  n={n}: adding a leaf at vertex {v} of {key} (needs 2) gives a tree needing <= 1")
    print(f"n={n}: (tree needing 2 on {n-1}, vertex) pairs = {tot}; leaf added -> still needs 2 in {tot - bad}")
for n in range(lo, hi + 1):
    minimal = []
    for key, (d, edges) in data[n].items():
        deg = collections.Counter(x for e in edges for x in e)
        ok = True
        for leaf in [v for v in range(n) if deg[v] == 1]:
            e2 = [e for e in edges if leaf not in e]
            relabel = {v: i for i, v in enumerate(sorted(set(range(n)) - {leaf}))}
            e2 = [(relabel[a], relabel[b]) for a, b in e2]
            if canon(e2, n - 1) in data.get(n - 1, {}):
                ok = False; break
        if ok: minimal.append(key)
    print(f"n={n}: trees needing 2 = {len(data[n])}; minimal (every leaf deletion needs <= 1) = {len(minimal)}")
    for k in minimal[:12]:
        print("   ", k)
