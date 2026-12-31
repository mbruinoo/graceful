"""Construction of blurred_B_31dec.md, sections 1-3, written from that note only."""
import math, random
from collections import defaultdict

def tree(kind, n, D, rng):
    """adjacency lists, node 0 is the root, every degree <= D"""
    adj = [[] for _ in range(n)]
    def add(a, b): adj[a].append(b); adj[b].append(a)
    if kind == 'random':
        open_ = [0]
        for v in range(1, n):
            i = rng.randrange(len(open_)); u = open_[i]; add(u, v)
            if len(adj[u]) >= D: open_[i] = open_[-1]; open_.pop()
            if len(adj[v]) < D: open_.append(v)
    elif kind == 'path':
        for v in range(1, n): add(v - 1, v)
    elif kind == 'full':                      # complete (D-1)-ary
        for v in range(1, n): add((v - 1) // (D - 1), v)
    elif kind == 'comb':                      # spine with hairs
        sp = 0
        v = 1
        while v < n:
            for _ in range(D - 2):
                if v < n: add(sp, v); v += 1
            if v < n: add(sp, v); sp = v; v += 1
    elif kind == 'spider':
        ends = [0] * D
        for v in range(1, n): k = v % D; add(ends[k], v); ends[k] = v
    else: raise ValueError(kind)
    assert max(len(a) for a in adj) <= D and sum(len(a) for a in adj) == 2 * (n - 1)
    return adj

def qof(D, s): return int(D * math.log(s)) + 1

def chunks(adj, s):
    """Lemma 1 repeatedly. returns (chunks, parts per chunk, remainder)"""
    n = len(adj); par = [-1] * n; order = [0]
    for u in order:
        for v in adj[u]:
            if v != par[u]: par[v] = u; order.append(v)
    size = [1] * n
    for u in reversed(order[1:]): size[par[u]] += size[u]
    kids = [[v for v in adj[u] if v != par[u]] for u in range(n)]
    gone = [False] * n
    out, parts, left = [], [], n
    while left > s:
        k, ch, np_ = s, [], 0
        while k:
            v = 0                              # a deepest node with size > k
            while True:
                big = [c for c in kids[v] if not gone[c] and size[c] > k]
                if not big: break
                v = big[0]
            assert size[v] > k
            c = max((c for c in kids[v] if not gone[c]), key=lambda c: size[c])
            m = size[c]; assert m <= k
            st = [c]
            while st:
                x = st.pop(); ch.append(x)
                st += [y for y in kids[x] if not gone[y]]
            gone[c] = True; np_ += 1; k -= m
            x = v
            while x >= 0: size[x] -= m; x = par[x]
        assert len(ch) == s
        out.append(ch); parts.append(np_); left -= s
    rem = [v for v in order if not any_gone(v, gone, par)]
    assert len(rem) == left
    return out, parts, rem, par

def any_gone(v, gone, par):
    while v >= 0:
        if gone[v]: return True
        v = par[v]
    return False

def colours(adj):
    col = [-1] * len(adj); col[0] = 0; st = [0]
    while st:
        u = st.pop()
        for v in adj[u]:
            if col[v] < 0: col[v] = 1 - col[u]; st.append(v)
    return col

def units(adj, ch, col, balanced=True, allow_adjacent=False):
    """pair non-adjacent chunks with equal colour difference. returns (pairs (low,high), unpaired chunk ids)"""
    where = {}
    for i, c in enumerate(ch):
        for v in c: where[v] = i
    nb = [set() for _ in ch]
    for v, i in where.items():
        for w in adj[v]:
            j = where.get(w)
            if j is not None and j != i: nb[i].add(j)
    cls = defaultdict(list); split = []
    for i, c in enumerate(ch):
        a = [v for v in c if col[v] == 0]; b = [v for v in c if col[v] == 1]
        if len(b) > len(a): a, b = b, a
        split.append((a, b))
        cls[len(a) - len(b) if balanced else 0].append(i)
    pairs, lone = [], []
    for d, ids in cls.items():
        pool = list(ids)
        while pool:
            i = pool.pop()
            for t in range(len(pool) - 1, -1, -1):
                if allow_adjacent or pool[t] not in nb[i]:
                    j = pool[t]; pool[t] = pool[-1]; pool.pop()
                    pairs.append((i, j)); break
            else: lone.append(i)
    U = [(split[i][0] + split[j][1], split[i][1] + split[j][0]) for i, j in pairs]   # (low nodes, high nodes)
    return U, lone, split

def number(n, s, U, slot):
    """unit u sits in slot[u]"""
    lab = [None] * n
    for u, (lo, hi) in enumerate(U):
        a = slot[u]
        for r, v in enumerate(lo[:s]): lab[v] = a * s + r
        for r, v in enumerate(hi[:s]): lab[v] = n - 1 - a * s - r
    mid = iter(range(len(U) * s, n - len(U) * s))
    for v in range(n):
        if lab[v] is None: lab[v] = next(mid, None)
    return lab
