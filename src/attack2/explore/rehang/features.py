# Features of the trees listed as "missed:" in a chain log (edges after the word "edges").
import sys, re
from collections import Counter, defaultdict

def feats(edges):
    n = max(max(e) for e in edges)
    adj = defaultdict(list)
    for a, b in edges: adj[a].append(b); adj[b].append(a)
    br = [v for v in adj if len(adj[v]) >= 3]
    def legs(b):
        out = []
        for w in adj[b]:
            prev, cur, L = b, w, 1
            while len(adj[cur]) == 2:
                nx = adj[cur][0] if adj[cur][1] == prev else adj[cur][1]
                prev, cur, L = cur, nx, L + 1
            if len(adj[cur]) == 1: out.append(L)
        return sorted(out, reverse=True)
    def bfs(s):
        d = {s: 0}; q = [s]
        for v in q:
            for w in adj[v]:
                if w not in d: d[w] = d[v] + 1; q.append(w)
        return d
    d0 = bfs(1); a = max(d0, key=d0.get); da = bfs(a); diam = max(da.values())
    cherries = sum(1 for v in adj if sum(len(adj[w]) == 1 for w in adj[v]) >= 2)
    alllegs = sorted([l for b in br for l in legs(b)], reverse=True)
    nleaves = sum(1 for v in adj if len(adj[v]) == 1)
    maxln = max(sum(len(adj[w]) == 1 for w in adj[v]) for v in adj)
    return dict(nleaves=nleaves, maxln=maxln, n=n, nbranch=len(br), maxdeg=max(len(adj[v]) for v in adj), diam=diam,
                legs=alllegs, long3=sum(l >= 3 for l in alllegs), cherries=cherries)

text = open(sys.argv[1]).read()
blocks = re.split(r"\n  m=", text)
for blk in blocks:
    m = re.match(r"(\d+) ", blk)
    if not m: continue
    rows = re.findall(r"missed: (.*?)   edges (.*)", blk)
    if not rows: continue
    print(f"n={m.group(1)}: {len(rows)} missed")
    c = Counter()
    for desc, es in rows:
        E = [tuple(map(int, x.split("-"))) for x in es.split()]
        f = feats(E)
        c[("nbranch", f["nbranch"])] += 1
        c[("legs>=3", f["long3"])] += 1
        c[("cherries", f["cherries"])] += 1
        c[("maxdeg", f["maxdeg"])] += 1
        c[("leaves", f["nleaves"])] += 1
        c[("max leaf-nbrs", f["maxln"])] += 1
        if len(sys.argv) > 2: print(f"   {desc:70s} diam={f['diam']} legs={f['legs']} cherries={f['cherries']}")
    print("   ", sorted(c.items()))
