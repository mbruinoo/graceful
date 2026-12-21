# feat.py: features of an opening (subtree S of T with a line L) relative to the whole tree T.
# Library used by mine.py / tourney.py. A row of op output: "O tag s live v0,v1,..." after "T tag n a-b a-b ... buildable B lines X".
import sys
from collections import deque

def parse(path):
    """yield (tag, n, adj, rows) per tree; rows = list of (line tuple, live)"""
    cur = None
    with open(path) as f:
        for ln in f:
            p = ln.split()
            if not p: continue
            if p[0] == 'T':
                if cur: yield cur
                tag, n = p[1], int(p[2]); adj = [[] for _ in range(n)]
                for e in p[3:]:
                    if '-' not in e: break
                    a, b = map(int, e.split('-')); adj[a].append(b); adj[b].append(a)
                cur = (tag, n, adj, [])
            elif p[0] == 'O':
                cur[3].append((tuple(map(int, p[4].split(','))), int(p[3])))
    if cur: yield cur

def bfs(adj, s):
    d = [-1] * len(adj); d[s] = 0; q = deque([s])
    while q:
        x = q.popleft()
        for y in adj[x]:
            if d[y] < 0: d[y] = d[x] + 1; q.append(y)
    return d

class TreeInfo:
    def __init__(self, adj):
        n = len(adj); self.n = n; self.adj = adj
        self.D = [bfs(adj, v) for v in range(n)]
        ecc = [max(r) for r in self.D]; self.ecc = ecc; diam = max(ecc); self.diam = diam
        self.centre = {v for v in range(n) if ecc[v] == min(ecc)}
        # centroid: max component of T - v minimal
        def maxcomp(v):
            best = 0
            for y in adj[v]:
                best = max(best, self.sub(y, v))
            return best
        self._sub = {}
        mc = [maxcomp(v) for v in range(n)]; self.maxcomp = mc
        self.centroid = {v for v in range(n) if mc[v] == min(mc)}
        md = max(len(a) for a in adj); self.maxdeg = {v for v in range(n) if len(adj[v]) == md}; self.md = md
        self.diamend = {v for v in range(n) if ecc[v] == diam}
        # edges on some longest path: u-w with D[a][u]+1+D[w][b] == diam for some diametral pair a,b
        ends = sorted(self.diamend); self.lpedge = set()
        for a in ends:
            for b in ends:
                if self.D[a][b] != diam: continue
                for u in range(n):
                    for w in adj[u]:
                        if self.D[a][u] + 1 + self.D[w][b] == diam: self.lpedge.add((min(u, w), max(u, w)))
        self.cedge = set()  # central edges: both ends in centre, or edges at the centre vertex
        self.leaf = [len(a) == 1 for a in adj]
    def sub(self, c, p):
        k = (c, p)
        if k in self._sub: return self._sub[k]
        s = 1
        for y in self.adj[c]:
            if y != p: s += self.sub(y, c)
        self._sub[k] = s; return s

def brackets(line, adj):
    pos = {v: i for i, v in enumerate(line)}; B = []
    for i, v in enumerate(line):
        for y in adj[v]:
            j = pos.get(y)
            if j is not None and j > i: B.append((i, j))
    return B

def t2slots(line, adj):
    """set of slots i such that the dot at slot i has a T2 slot (some sorted gap at distance m - k)."""
    m = len(line); B = brackets(line, adj); B.sort(key=lambda b: b[1] - b[0], reverse=True)
    cover = [0] * (m + 1)
    for a, b in B:
        for g in range(a + 1, b + 1): cover[g] += 1
    # intersection of top-k brackets as gap interval
    lo = [0] * m; hi = [m] * m; L, H = 0, m
    for k in range(1, m):
        a, b = B[k - 1]; L = max(L, a + 1); H = min(H, b); lo[k] = L; hi[k] = H
    ok = set(); nsg = 0
    for g in range(m + 1):
        k = cover[g]
        if k >= m: continue
        if not (lo[k] <= g <= hi[k]): continue
        nsg += 1; d = m - k
        for p in (g - d, g + d - 1):
            if 0 <= p < m and (g - p if p < g else p + 1 - g) == d: ok.add(p)
    return ok, nsg

def demands(line, ti):
    """demand[v] for v in S: number of vertices of T - S hanging on v."""
    S = set(line); dem = {}
    for v in line:
        t = 0
        for y in ti.adj[v]:
            if y not in S: t += ti.sub(y, v)
        dem[v] = t
    return dem
