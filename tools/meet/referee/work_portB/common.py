"""Referee port_B: own utilities.  A line is a list of vertex names (slot = index); a tree is a set of frozenset edges."""
from itertools import combinations

def lengths(line, E):
    pos = {v: i for i, v in enumerate(line)}
    out = []
    for e in E:
        u, v = tuple(e)
        if u in pos and v in pos: out.append(abs(pos[u] - pos[v]))
    return out

def induced(line, E):
    s = set(line)
    return [e for e in E if all(v in s for v in e)]

def is_tree_line(line, E):
    ed = induced(line, E); m = len(line)
    if len(ed) != m - 1: return False
    par = {v: v for v in line}
    def f(v):
        while par[v] != v: par[v] = par[par[v]]; v = par[v]
        return v
    for e in ed:
        u, v = tuple(e); a, b = f(u), f(v)
        if a == b: return False
        par[a] = b
    return True

def graceful(line, E):
    m = len(line)
    if not is_tree_line(line, E): return False
    return sorted(lengths(line, E)) == list(range(1, m))

def brackets(line, E):
    pos = {v: i for i, v in enumerate(line)}
    out = []
    for e in induced(line, E):
        u, v = tuple(e); a, b = sorted((pos[u], pos[v])); out.append((a, b))
    return out

def shadow(line, E, g):
    """lengths of brackets with one end < g and the other >= g"""
    return sorted(b - a for a, b in brackets(line, E) if a < g <= b)

def is_top(sh, m):
    k = len(sh); return sh == list(range(m - k, m))

def is_port(line, E, g, hub):
    """gap g is a hub-port (leaf on hub at g is a T2 insert): shadow = k longest and distance m-k"""
    m = len(line); sh = shadow(line, E, g); k = len(sh)
    if not is_top(sh, m): return False
    h = line.index(hub); dist = h + 1 - g if g <= h else g - h
    return dist == m - k

def insert(line, g, v): return line[:g] + [v] + line[g:]

def restrict(line, S): return [v for v in line if v in S]

def check_chain(order, final, E):
    """order: list of steps (tuple of 1 or 2 vertices); first step: the 2 start vertices.  Every line is the
    restriction of final; check graceful at every step and each new vertex a leaf of the new tree.  Returns
    (ok, message)."""
    S = set(order[0])
    if not graceful(restrict(final, S), E): return False, 'start'
    for st in order[1:]:
        S2 = S | set(st)
        if len(S2) != len(S) + len(st): return False, 'repeat %s' % (st,)
        ln = restrict(final, S2)
        if not graceful(ln, E): return False, 'not graceful after %s' % (st,)
        for v in st:   # leaf in the new tree with its neighbour old
            nb = [u for e in induced(ln, E) if v in e for u in e if u != v]
            if len(nb) != 1 or nb[0] not in S: return False, 'not a leaf on an old dot: %s' % v
        S = S2
    if S != set(final): return False, 'chain does not reach final'
    return True, 'ok'

def T_edges(a, b, L):
    E = {frozenset(('A', 'w')), frozenset(('B', 'w')), frozenset(('w', 'p1'))}
    for i in range(2, L + 1): E.add(frozenset(('p%d' % (i - 1), 'p%d' % i)))
    for i in range(1, a + 1): E.add(frozenset(('A', 'x%d' % i)))
    for i in range(1, b + 1): E.add(frozenset(('B', 'y%d' % i)))
    return E

def P(i): return 'w' if i == 0 else 'p%d' % i
