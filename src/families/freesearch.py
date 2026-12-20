"""Free-order chain search (L steps, optional D steps) for a tree given as parent dict over named vertices.
Exploration tool only.  goal(line) is an extra condition on the final line."""
import sys
sys.setrecursionlimit(10000)
def lens(line, adj):
    pos = {v: i for i, v in enumerate(line)}
    return sorted(abs(pos[u] - pos[v]) for u in line for v in adj[u] if v in pos and pos[v] > pos[u])
def ok(line, adj): return lens(line, adj) == list(range(1, len(line)))
def chain(adj, goal=lambda l: True, useD=False, start=None, limit=200000):
    V = list(adj); n = len(V); seen = set(); cnt = [0]
    def rec(line):
        key = tuple(line)
        if key in seen: return None
        seen.add(key); cnt[0] += 1
        if cnt[0] > limit: return None
        if len(line) == n: return [line] if goal(line) else None
        S = set(line); m = len(line)
        cand = [v for v in V if v not in S and any(u in S for u in adj[v])]
        for v in cand:
            for g in range(m + 1):
                nl = line[:g] + [v] + line[g:]
                if ok(nl, adj):
                    r = rec(nl)
                    if r: return [line] + r
        if useD:
            for i, v1 in enumerate(cand):
                for v2 in cand[i + 1:]:
                    for g1 in range(m + 1):
                        for g2 in range(m + 2):
                            if g1 == g2: continue
                            nl = line[:]; nl.insert(g1, v1); nl.insert(g2, v2)
                            if ok(nl, adj):
                                r = rec(nl)
                                if r: return [line] + r
        return None
    if start and len(start[0]) > 2:
        for l0 in start:
            r = rec(list(l0))
            if r: return r
        return None
    starts = start or [(u, v) for u in V for v in adj[u]]
    for u, v in starts:
        r = rec([u, v])
        if r: return r
    return None
def adj_of(par):
    adj = {}
    for c, p in par.items(): adj.setdefault(c, []).append(p); adj.setdefault(p, []).append(c)
    return adj
