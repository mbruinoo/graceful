"""Which trees need the leg move?  Compare trees reached by leaf-adding only with all trees (paren strings from moves.cpp)."""
import sys, collections
def parse(s):
    # one rooted tree "(...)" or two concatenated (bicentral): return adjacency
    adj = collections.defaultdict(list); n = 0; stack = []; roots = []
    for ch in s:
        if ch == '(':
            v = n; n += 1
            if stack: adj[stack[-1]].append(v); adj[v].append(stack[-1])
            else: roots.append(v)
            stack.append(v)
        else: stack.pop()
    if len(roots) == 2: adj[roots[0]].append(roots[1]); adj[roots[1]].append(roots[0])
    return n, adj
def feats(s):
    n, adj = parse(s); deg = {v: len(adj[v]) for v in range(n)}
    leaves = [v for v in range(n) if deg[v] == 1]
    twig = sum(1 for v in leaves if deg[adj[v][0]] == 2)          # leaves at the end of a path of length >= 2
    bare = len(leaves) - twig                                        # leaves hanging directly on a branch vertex
    hubs = sum(1 for v in range(n) if deg[v] >= 3)
    sib = sum(1 for v in range(n) if sum(1 for w in adj[v] if deg[w] == 1) >= 2)   # vertices with 2+ leaf children
    return len(leaves), bare, hubs, sib
for N in (12, 13, 14):
    a = set(open(f"m1_{N}.txt").read().split()); b = set(open(f"m5_{N}.txt").read().split()); miss = b - a
    def tab(S, i): return sorted(collections.Counter(feats(s)[i] for s in S).items())
    print(f"{N} vertices: {len(miss)} trees need the leg move, of {len(b)}")
    print("   leaves hanging directly on a branch vertex  (missed):", tab(miss, 1), " (all):", tab(b, 1))
    print("   vertices with two or more leaf children      (missed):", tab(miss, 3))
    print("   number of leaves (missed):", tab(miss, 0), "  branch vertices (missed):", tab(miss, 2))
    allbare0 = [s for s in b if feats(s)[1] == 0]
    print("   trees with NO leaf directly on a branch vertex:", len(allbare0), "of which missed:", len([s for s in allbare0 if s in miss]))
