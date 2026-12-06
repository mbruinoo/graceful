# Fast test: does permutation pi (pi-form, dict or list 1-based) admit a type choice for design(p,q)?
# Slots: d-slots 1..p, s-slots (classes) 0..q-1.  Column c is an edge between d-slot |c+pi(c)-n-1|
# (if in 1..p) and s-slot class(pi(c)-c) (if < q).  A choice exists iff every component of the slot
# graph has #edges == #vertices (pseudoforest with in-degree exactly 1).
def ok(pi, n, p, q, want=False):
    par = list(range(p + q)); ecount = [0] * (p + q); vcount = [1] * (p + q)
    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    edges = []
    for c in range(1, n + 1):
        t = pi[c]
        d = abs(c + t - n - 1); j = t - c; k = j if j >= 0 else -j - 1
        a = d - 1 if 1 <= d <= p else None
        b = p + k if k < q else None
        if a is None and b is None: return None
        edges.append((c, a, b))
        if a is not None and b is not None:
            ra, rb = find(a), find(b)
            if ra != rb:
                par[ra] = rb; ecount[rb] += ecount[ra] + 1; vcount[rb] += vcount[ra]
            else: ecount[rb] += 1
        else:
            r = find(a if a is not None else b); ecount[r] += 1
    for x in range(p + q):
        if find(x) == x and ecount[x] != vcount[x]: return None
    if not want: return True
    # build an explicit choice (orientation): peel leaves, then cycles
    import collections
    adj = collections.defaultdict(list)
    for c, a, b in edges:
        if a is not None: adj[a].append(c)
        if b is not None: adj[b].append(c)
    col = {c: (a, b) for c, a, b in edges}
    assign = {}; used = set()
    deg = {v: len(adj[v]) for v in range(p + q)}
    stack = [v for v in range(p + q) if deg[v] == 1]
    while stack:
        v = stack.pop()
        if v in used: continue
        cs = [c for c in adj[v] if c not in assign]
        if len(cs) != 1: continue
        c = cs[0]; assign[c] = v; used.add(v)
        a, b = col[c]; o = b if v == a else a
        if o is not None and o not in used:
            deg[o] -= 1
            if deg[o] == 1: stack.append(o)
    for c, a, b in edges:  # remaining: cycles / half-edges
        if c in assign: continue
        # walk
        cur = c; v = a if a is not None and a not in used else b
        while cur is not None and cur not in assign:
            assign[cur] = v; used.add(v)
            a2, b2 = col[cur]; o = b2 if v == a2 else a2
            nxt = [c2 for c2 in adj[o] if c2 not in assign] if o is not None and o not in used else []
            if not nxt: break
            cur = nxt[0]; v = o
    S = sorted(c for c, v in assign.items() if v >= p)
    return S
