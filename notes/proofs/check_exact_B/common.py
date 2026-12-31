"""Reader B's own code for exact_blocks_B_31dec.md. A tree is given by its growing order: node i is the i-th node
met, par[i] < i its earlier neighbour (par[0] = -1). Written without reading the writer's programs' internals into it."""
import random

def colours(par):
    col = [0] * len(par)
    for i in range(1, len(par)): col[i] = 1 - col[par[i]]
    return col

def numbering(par):
    """section 1: colour 0 counted up from 0, colour 1 down from n-1. Returns col, P, Q (prefix counts), x."""
    n = len(par); col = colours(par); P = [0] * (n + 1); Q = [0] * (n + 1); x = [0] * n
    for i in range(n):
        P[i + 1] = P[i] + (col[i] == 0); Q[i + 1] = Q[i] + col[i]
        x[i] = P[i] if col[i] == 0 else n - 1 - Q[i]
    return col, P, Q, x

def longer(par, x):
    """N[t] = number of edges longer than t, t = 0..n-1, from the definition."""
    n = len(par); cnt = [0] * (n + 1)
    for i in range(1, n): cnt[abs(x[i] - x[par[i]])] += 1
    N = [0] * n
    for t in range(n - 2, -1, -1): N[t] = N[t + 1] + cnt[t + 1]
    return N

def cuts(par):
    """c[K] = edges from nodes 0..K-1 to the rest."""
    n = len(par); d = [0] * (n + 1)
    for i in range(1, n): d[par[i] + 1] += 1; d[i + 1] -= 1
    c = [0] * n; s = 0
    for K in range(n): s += d[K]; c[K] = s
    return c

def degrees(par):
    d = [0] * len(par)
    for i in range(1, len(par)): d[i] += 1; d[par[i]] += 1
    return d

def adjacency(par):
    nb = [[] for _ in par]
    for i in range(1, len(par)): nb[i].append(par[i]); nb[par[i]].append(i)
    return nb

def depth_first(nb, root, key="size", rng=None):
    """depth-first order from root, children by increasing size of their branch; returns par in the new names."""
    n = len(nb); up = [-1] * n; order = [root]
    for u in order:
        for v in nb[u]:
            if v != up[u]: up[v] = u; order.append(v)
    size = [1] * n
    for u in reversed(order[1:]): size[up[u]] += size[u]
    name = [0] * n; par = []; st = [root]
    while st:
        u = st.pop(); name[u] = len(par); par.append(-1 if u == root else name[up[u]])
        ch = [v for v in nb[u] if v != up[u]]
        if key == "size": ch.sort(key=lambda v: -size[v])
        else: rng.shuffle(ch)
        st.extend(ch)
    return par

def random_growing(nb, root, rng):
    """a random order in which each new node hangs on an earlier one."""
    name = {root: 0}; par = [-1]; front = [(root, v) for v in nb[root]]
    while front:
        k = rng.randrange(len(front)); front[k], front[-1] = front[-1], front[k]
        u, v = front.pop(); name[v] = len(par); par.append(name[u])
        front.extend((v, w) for w in nb[v] if w != u)
    return par
