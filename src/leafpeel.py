"""For every tree T' on m vertices and every leaf l: is there a graceful line of T'
such that lifting l out and closing the gap leaves a graceful line of T' - l?
Usage: python3 leafpeel.py M   (exhaustive over all trees on 3..M vertices)"""
import sys
import networkx as nx

def lines(n, adj, order, par):
    lab = [-1]*n; usedl = [False]*n; usedd = [False]*n
    def rec(i):
        if i == n:
            yield lab[:]; return
        v = order[i]; p = par[v]
        for x in range(n):
            if usedl[x]: continue
            if p >= 0:
                d = abs(x-lab[p])
                if usedd[d]: continue
                usedd[d] = True
            lab[v] = x; usedl[x] = True
            yield from rec(i+1)
            usedl[x] = False; lab[v] = -1
            if p >= 0: usedd[d] = False
    yield from rec(0)

def main():
    M = int(sys.argv[1])
    for n in range(3, M+1):
        pairs = ok = trees = bad_trees = 0; worst = None
        for T in nx.nonisomorphic_trees(n):
            adj = [list(T[v]) for v in range(n)]
            order = [0]; par = [-1]*n; seen = {0}
            for v in order:
                for w in adj[v]:
                    if w not in seen: seen.add(w); par[w] = v; order.append(w)
            leaves = [v for v in range(n) if len(adj[v]) == 1]
            E = list(T.edges())
            served = set()
            for lab in lines(n, adj, order, par):
                for l in leaves:
                    if l in served: continue
                    x = lab[l]
                    c = [y - (y > x) for y in lab]
                    ds = {abs(c[a]-c[b]) for a, b in E if a != l and b != l}
                    if len(ds) == n-2: served.add(l)
                if len(served) == len(leaves): break
            trees += 1; pairs += len(leaves); ok += len(served)
            if len(served) < len(leaves):
                bad_trees += 1
                if worst is None: worst = (sorted(E), sorted(set(leaves)-served))
        print(n, "trees", trees, "leaf pairs", pairs, "served", ok, "trees with an unserved leaf", bad_trees, flush=True)
        if worst: print("  first unserved:", worst, flush=True)
if __name__ == "__main__": main()
