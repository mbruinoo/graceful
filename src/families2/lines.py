"""Shared helpers for families2: the tree T(a,b,L), graceful test, ports (WRITEUP.md section 1)."""
def tree_par(L):
    par = {'A': 'w', 'B': 'w', 'w': None, 'p1': 'w'}
    for i in range(2, L + 1): par['p%d' % i] = 'p%d' % (i - 1)
    return par
def parent(v, par):
    if v[0] == 'x': return 'A'
    if v[0] == 'y': return 'B'
    return par[v]
def lengths(line, par):
    pos = {v: i for i, v in enumerate(line)}
    out = []
    for v in line:
        p = parent(v, par)
        if p is not None and p in pos: out.append((abs(pos[v] - pos[p]), v, p))
    return out
def graceful(line, par):
    ls = sorted(l for l, _, _ in lengths(line, par))
    return ls == list(range(1, len(line)))
def is_port(line, par, g, hub):
    """gap g (before slot g, 0..m): shadow = the k longest brackets and a leaf on hub at gap g has length m-k"""
    m = len(line); pos = {v: i for i, v in enumerate(line)}; h = pos[hub]
    sh = [l for l, v, p in lengths(line, par) if min(pos[v], pos[p]) < g <= max(pos[v], pos[p])]
    k = len(sh)
    if k and min(sh) != m - k: return False
    e = h + 1 - g if g <= h else g - h
    return e == m - k
def ports(line, par, hub):
    return [g for g in range(len(line) + 1) if is_port(line, par, g, hub)]
def shadow_size(line, par, g):
    pos = {v: i for i, v in enumerate(line)}
    return sum(1 for l, v, p in lengths(line, par) if min(pos[v], pos[p]) < g <= max(pos[v], pos[p]))
def compatible(line, par, gA, gB):
    """two ports that survive every later insert (WRITEUP section 1). With gi the port with the larger shadow
    (inner) and go the other (outer): go < gi, the outer hub at a slot >= gi and the inner hub at a slot >= go;
    or the mirror image."""
    pos = {v: i for i, v in enumerate(line)}
    kA, kB = shadow_size(line, par, gA), shadow_size(line, par, gB)
    if kA == kB: return False
    (gi, hi), (go, ho) = ((gA, pos['A']), (gB, pos['B'])) if kA > kB else ((gB, pos['B']), (gA, pos['A']))
    if go < gi: return ho >= gi and hi >= go
    return ho < gi and hi < go
