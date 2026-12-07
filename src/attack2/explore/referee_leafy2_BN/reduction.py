"""Referee BN: checks for the Reduction (leafy2/REPORT.md section 5).
(a) buildable placements are closed under the flip x -> m-x;
(b) Z0 = {(T,z): z at label 0 in a buildable placement of T}; for every leafy T and every non-hard Z*-target z
    the reduction's smaller pair is in Z0 and the construction lands in Z0 (and literally rebuild it);
(c) the closure of {(K2,v)} under R1, R2, R3 contains only caterpillars."""
import sys
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else "12"]
N = int(sys.argv[1])
import bsearch as B   # reuses my BFS (prints its own summary)
levels = B.levels
def canon_rooted(adj, root):
    def f(x, p): return "(" + "".join(sorted(f(y, x) for y in adj[x] if y != p)) + ")"
    return f(root, -1)
def adj_of(P, nv):
    adj = [[] for _ in range(nv)]
    for x, y in P: adj[x].append(y); adj[y].append(x)
    return adj
# (a) flip closure
flipok = True
for m, lev in enumerate(levels, start=1):
    for P in lev:
        Q = frozenset(tuple(sorted((m - x, m - y))) for x, y in P)
        if Q not in lev: flipok = False
print("(a) buildable set closed under flip for n<=%d:" % N, flipok)
Z0 = set()
for m, lev in enumerate(levels, start=1):
    for P in lev: Z0.add(canon_rooted(adj_of(P, m + 1), 0))
# parse rooted canonical string into adjacency
def parse(s):
    adj = [[]]; stack = [0]; i = 1
    for ch in s[1:-1]:
        if ch == '(':
            v = len(adj); adj.append([]); adj[stack[-1]].append(v); adj[v].append(stack[-1]); stack.append(v)
        else: stack.pop()
    return adj
def all_trees(n):
    # all trees on n vertices up to iso via canonical forms of rooted versions found in Z0 is NOT complete;
    # generate free trees by adding leaves (all trees on n built from trees on n-1)
    pass
# generate all rooted trees (T, z) for n <= N by leaf addition, as canonical strings
rooted = {2: {"(())"}}
def add_leaf_all(s):
    adj = parse(s); out = set()
    for v in range(len(adj)):
        a2 = [list(x) for x in adj] + [[v]]; a2[v].append(len(adj))
        for root in (0, len(adj)):  # keep root, or new leaf as root (re-rooting at all vertices below)
            pass
        out.add(canon_rooted(a2, 0))
    return out
# all rooted trees: from free tree adjacency, root at every vertex
free = {2: [parse("(())")]}
seen_free = {}
def free_canon(adj):
    return min(canon_rooted(adj, r) for r in range(len(adj)))
for n in range(3, N + 1):
    fs = {}
    for adj in free[n - 1]:
        for v in range(len(adj)):
            a2 = [list(x) for x in adj] + [[v]]; a2[v].append(len(adj))
            c = free_canon(a2)
            if c not in fs: fs[c] = a2
    free[n] = list(fs.values())
def leafy(adj):
    for v in range(len(adj)):
        if len(adj[v]) >= 2 and not any(len(adj[u]) == 1 for u in adj[v]): return False
    return True
bad = []; checked = 0; hardcnt = 0
for n in range(3, N + 1):
    for adj in free[n]:
        if not leafy(adj): continue
        for z in range(n):
            leaves = [u for u in adj[z] if len(adj[u]) == 1]
            nonleaf = [u for u in adj[z] if len(adj[u]) >= 2]
            if len(adj[z]) >= 2:
                if len(leaves) >= 2: case = "R1"
                elif len(leaves) == 1 and len(nonleaf) == 1: case = "R2"
                elif len(leaves) == 1 and len(nonleaf) >= 2: case = "hard"
                else: case = "??"
            else:
                p = adj[z][0]
                if any(u != z and len(adj[u]) == 1 for u in adj[p]): case = "R3"
                else: continue
            if case == "hard": hardcnt += 1; continue
            if case == "??": bad.append(("uncovered case", n, z)); continue
            checked += 1
            def sub(remove, root):
                keep = [v for v in range(n) if v not in remove]; idx = {v: i for i, v in enumerate(keep)}
                a = [[idx[u] for u in adj[v] if u not in remove] for v in keep]
                return a, idx[root]
            if case == "R1":
                a, rt = sub({leaves[0]}, z)
            elif case == "R2":
                a, rt = sub({z, leaves[0]}, nonleaf[0])
            else:
                a, rt = sub({z}, adj[z][0])
            if len(a) >= 3 and not leafy(a): bad.append(("smaller not leafy", case, n))
            # smaller root must be a Z*-target (non-leaf) or the tree is K2
            if len(a) > 2 and len(a[rt]) < 2: bad.append(("smaller root is leaf", case, n))
            if canon_rooted(a, rt) not in Z0: bad.append(("smaller pair not in Z0", case, n))
            if canon_rooted(adj, z) not in Z0: bad.append(("target not in Z0", case, n))
print(f"(b) non-hard Z*-targets checked (n<={N}): {checked}; hard targets skipped: {hardcnt}; problems: {bad[:5]} ({len(bad)})")
# literal constructions on placements: R2 = top-insert z on label 0, bottom-insert lambda on top, flip
def top(P, m): return frozenset(set(P) | {(0, m + 1)})
def bottom(P, m): return frozenset({(x + 1, y + 1) for x, y in P} | {(0, m + 1)})
def flip(P, m): return frozenset(tuple(sorted((m - x, m - y))) for x, y in P)
cnt = 0; okc = True
for m, lev in enumerate(levels[:-2], start=1):
    for P in lev:
        Q = flip(bottom(top(P, m), m + 1), m + 2)
        if Q not in levels[m + 1]: okc = False
        adjQ = adj_of(Q, m + 3)
        # z at 0 with neighbours: lambda (leaf) and y
        if len(adjQ[0]) != 2: okc = False
        Q3 = flip(top(P, m), m + 1)
        if Q3 not in levels[m]: okc = False
        cnt += 1
print("R2/R3 placement constructions land in the buildable set:", okc, "(", cnt, "placements )")
# (c) closure of (K2, v) under unconditional R1, R2, R3
def is_cat(adj):
    core = [v for v in range(len(adj)) if len(adj[v]) >= 2]
    cs = set(core)
    return all(sum(1 for u in adj[v] if u in cs) <= 2 for v in core)  # tree: core is a path iff max core-degree <= 2
D = {"(())"}; frontier = set(D); allD = set(D)
for step in range(N - 2):
    new = set()
    for s in frontier:
        adj = parse(s); n = len(adj)
        if n + 1 <= N:
            a = [list(x) for x in adj] + [[0]]; a[0].append(n); new.add(canon_rooted(a, 0))          # R1
            a = [list(x) for x in adj] + [[0]]; a[0].append(n); new.add(canon_rooted(a, n))          # R3
        if n + 2 <= N:
            a = [list(x) for x in adj] + [[0, n + 1], [n]]; a[0].append(n); new.add(canon_rooted(a, n))  # R2
    frontier = new - allD; allD |= new
noncat = [s for s in allD if not is_cat(parse(s))]
print(f"(c) closure under R1-R3 to n<={N}: {len(allD)} rooted pairs, non-caterpillars: {len(noncat)}")
