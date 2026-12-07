"""Which trees on N vertices are NOT in the dump of reached trees?  usage: missing.py N reached.txt"""
import sys, networkx as nx
def canon(adj, n):
    deg = [len(adj[v]) for v in range(n)]; lv = [v for v in range(n) if deg[v] <= 1]; left = n
    while left > 2:
        left -= len(lv); nx_ = []
        for v in lv:
            for w in adj[v]:
                deg[w] -= 1
                if deg[w] == 1: nx_.append(w)
        lv = nx_
    def f(v, p): return "(" + "".join(sorted(f(w, v) for w in adj[v] if w != p)) + ")"
    if len(lv) == 1: return f(lv[0], -1)
    return "".join(sorted([f(lv[0], lv[1]), f(lv[1], lv[0])]))
sys.setrecursionlimit(10000)
N = int(sys.argv[1]); seen = set()
for line in open(sys.argv[2]):
    t = list(map(int, line.split())); adj = [[] for _ in range(N)]
    for i in range(0, len(t), 2): adj[t[i]].append(t[i+1]); adj[t[i+1]].append(t[i])
    seen.add(canon(adj, N))
print("reached classes in dump:", len(seen), file=sys.stderr)
for T in nx.nonisomorphic_trees(N):
    adj = [list(T[v]) for v in range(N)]
    if canon(adj, N) not in seen: print(" ".join(f"{u} {v}" for u, v in T.edges()))
