"""Referee port_A: independent primitives. A line is a list of vertex names by slot; the tree is a set of edges."""
import random
def tree_TabL(a, b, L):
    E = [('A', 'w'), ('B', 'w'), ('w', 'p1')] + [('p%d' % i, 'p%d' % (i + 1)) for i in range(1, L)]
    E += [('A', 'x%d' % i) for i in range(1, a + 1)] + [('B', 'y%d' % i) for i in range(1, b + 1)]
    return E
def adj_of(E):
    adj = {}
    for u, v in E: adj.setdefault(u, set()).add(v); adj.setdefault(v, set()).add(u)
    return adj
def brackets(line, adj):
    pos = {v: i for i, v in enumerate(line)}
    out = []
    for v in line:
        for u in adj.get(v, ()):
            if u in pos and pos[u] > pos[v]: out.append((pos[v], pos[u]))
    return out
def is_graceful_tree_line(line, adj):
    m = len(line); br = brackets(line, adj)
    if len(br) != m - 1: return False
    if sorted(h - l for l, h in br) != list(range(1, m)): return False
    # connectivity (m-1 edges + connected = tree)
    s = set(line); seen = {line[0]}; st = [line[0]]
    while st:
        v = st.pop()
        for u in adj.get(v, ()):
            if u in s and u not in seen: seen.add(u); st.append(u)
    return len(seen) == m
def restrict(final, present):
    return [v for v in final if v in present]
def replay_order(final, steps, adj):
    """steps[0] = the start edge (2 dots); later steps add 1 or 2 dots, each a leaf on an old dot.
    Checks every restricted line graceful.  Returns number of steps."""
    present = set(steps[0]); assert len(present) == 2
    line = restrict(final, present); assert is_graceful_tree_line(line, adj), ('start', line)
    for st in steps[1:]:
        assert 1 <= len(st) <= 2, st
        for v in st:
            assert v not in present, v
            nb = [u for u in adj[v] if u in present]
            assert len(nb) == 1, (v, nb)
        if len(st) == 2: assert st[1] not in adj[st[0]]
        present |= set(st)
        line = restrict(final, present)
        assert is_graceful_tree_line(line, adj), ('step', st, line)
    assert present == set(final)
    return len(steps)
def shadow(line, adj, g):
    return sorted(h - l for l, h in brackets(line, adj) if l < g <= h)
def is_port(line, adj, g, hub):
    m = len(line); S = shadow(line, adj, g); k = len(S)
    if S != list(range(m - k, m)): return False
    h = line.index(hub)
    d = h + 1 - g if g <= h else g - h
    return d == m - k
def ports(line, adj, hub):
    return [g for g in range(len(line) + 1) if is_port(line, adj, g, hub)]
def grow_word(line, E, word, a0, b0, check_every=1):
    """insert leaves x (on A) and y (on B) following word, each at an A-port / B-port recomputed from scratch.
    Returns final line or raises."""
    E = list(E); adj = adj_of(E); cnt = {'A': a0, 'B': b0}
    for i, c in enumerate(word):
        hub = 'A' if c == 'x' else 'B'
        P = ports(line, adj, hub)
        assert P, ('no port', hub, i)
        cnt[hub] += 1; v = ('x%d' if hub == 'A' else 'y%d') % cnt[hub]
        g = random.choice(P)
        line = line[:g] + [v] + line[g:]
        E.append((hub, v)); adj.setdefault(hub, set()).add(v); adj[v] = {hub}
        if i % check_every == 0 or i == len(word) - 1:
            assert is_graceful_tree_line(line, adj)
    return line
def grow_tracked(line, E, word, gA, gB, a0=0, b0=0):
    """insert per the port lemma's tracking; assert each tracked gap is a port by definition before use
    and the final line graceful. Returns final line."""
    E = list(E); adj = adj_of(E); g = {'A': gA, 'B': gB}; cnt = {'A': a0, 'B': b0}
    for c in word:
        hub = 'A' if c == 'x' else 'B'; oth = 'B' if hub == 'A' else 'A'
        gg = g[hub]
        if not is_port(line, adj, gg, hub): return None
        h = line.index(hub)
        cnt[hub] += 1; v = ('x%d' if hub == 'A' else 'y%d') % cnt[hub]
        line = line[:gg] + [v] + line[gg:]
        adj.setdefault(hub, set()).add(v); adj[v] = {hub}
        g[hub] = gg if gg <= h else gg + 1
        if g[oth] > gg: g[oth] += 1
        elif g[oth] == gg: return None
    if not is_graceful_tree_line(line, adj): return None
    return line
def two_port_position(line, adj, gA, gB):
    """the lemma's hypothesis, as stated in families2 WRITEUP section 1"""
    kA, kB = len(shadow(line, adj, gA)), len(shadow(line, adj, gB))
    if kA == kB: return False
    hA, hB = line.index('A'), line.index('B')
    if kA > kB: gi, hi, go, ho = gA, hA, gB, hB
    else: gi, hi, go, ho = gB, hB, gA, hA
    if go < gi and ho >= gi and hi >= go: return True
    # mirror: reflect slots s -> m-1-s, gaps g -> m-g
    m = len(line); Gi, Hi, Go, Ho = m - gi, m - 1 - hi, m - go, m - 1 - ho
    return Go < Gi and Ho >= Gi and Hi >= Go
