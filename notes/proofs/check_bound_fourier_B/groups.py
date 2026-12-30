"""Small abelian groups, trees, and the count vectors of bound_fourier_B_30dec.md (reader B's own code)."""
import itertools, math, random
import numpy as np
class G:
    """Z_{m1} x Z_{m2} x ...; elements 0..k-1; add, neg tables; ch[c][a] in [0,1): the character c at a."""
    def __init__(s, *mod):
        s.mod = mod; el = list(itertools.product(*map(range, mod))); ix = {a: i for i, a in enumerate(el)}
        s.k = len(el); s.el = el
        s.add = np.array([[ix[tuple((x+y) % m for x, y, m in zip(a, b, mod))] for b in el] for a in el])
        s.neg = np.array([ix[tuple(-x % m for x, m in zip(a, mod))] for a in el])
        s.ch = np.array([[sum(x*y/m for x, y, m in zip(c, a, mod)) % 1 for a in el] for c in el])
        s.exp = math.lcm(*mod)
    def mul(s, c, a): return el_index(s, [c*x % m for x, m in zip(s.el[a], s.mod)])
    def sub(s): return s.add[:, s.neg]              # sub[a][b] = a - b
def el_index(s, t):
    i = 0
    for x, m in zip(t, s.mod): i = i*m + x
    return i
def tree(n, r, kind=0):
    """parent list; kind 0 uniform attachment, 1 long (attach near the end), 2 path-like with few leaves"""
    return [None]+[r.randrange(v) if kind == 0 else r.randrange(max(0, v-3), v) if kind == 1 else (v-1 if r.random() < .93 else r.randrange(v)) for v in range(1, n)]
def adj(p):
    a = [[] for _ in p]
    for v, u in enumerate(p):
        if u is not None: a[v].append(u); a[u].append(v)
    return a
def colour(a):
    c = [None]*len(a); c[0] = 0; st = [0]
    for v in st:
        for u in a[v]:
            if c[u] is None: c[u] = 1-c[v]; st.append(u)
    return c
def free(a):
    """section 2: (delta, I)"""
    n = len(a); c = colour(a); lv = [v for v in range(n) if len(a[v]) == 1]
    if 9*len(lv) >= n:
        s = max((0, 1), key=lambda s: sum(c[v] == s for v in lv)); return 1, [v for v in lv if c[v] == s]
    good = [v for v in range(n) if len(a[v]) == 2 and all(len(a[u]) == 2 for u in a[v])]
    s = max((0, 1), key=lambda s: sum(c[v] == s for v in good)); used = set(); I = []
    for v in good:
        if c[v] == s and not used & {v, *a[v]}: I.append(v); used |= {v, *a[v]}
    return 2, I
