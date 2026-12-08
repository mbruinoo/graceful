# Band placements of D(beta; s_1..s_k): centre c at 0, c's neighbours in a bottom block 1..p and a
# top block m-q+1..m, every arm leaf in the band p+1..p+N (N = sum s_i).
# A band placement is given by (p, q, bot, top, word):
#   bot[b-1] = arm id at bottom label b (b = 1..p) or None (centre leaf),
#   top[t-1] = arm id at top label p+N+t (t = 1..q) or None,
#   word[i-1] = arm id of the leaf at band position i (label p+i).
# lam (band length = length - p):  bottom arm at b, position i: i-b;  top arm at t: N+t-p-i.
import numpy as np

def labelling(p, q, bot, top, word):
    N = len(word); m = p + q + N
    lab = {'c': 0}; E = []; where = {}
    for b in range(1, p + 1):
        v = ('A', bot[b-1]) if bot[b-1] is not None else ('X', 'b', b)
        lab[v] = b; E.append(('c', v))
        if bot[b-1] is not None: where[bot[b-1]] = v
    for t in range(1, q + 1):
        v = ('A', top[t-1]) if top[t-1] is not None else ('X', 't', t)
        lab[v] = p + N + t; E.append(('c', v))
        if top[t-1] is not None: where[top[t-1]] = v
    leaves = []
    for i, a in enumerate(word, 1):
        v = ('L', i); lab[v] = p + i; E.append((where[a], v)); leaves.append(v)
    return lab, E, leaves

def criterion(p, q, bot, top, word):
    """Fast band criterion: graceful, (i) B-lengths increase, (ii) T-lengths decrease, chain.
    Returns 'OK' or a reason."""
    N = len(word)
    bpos = {a: b for b, a in enumerate(bot, 1) if a is not None}
    tpos = {a: t for t, a in enumerate(top, 1) if a is not None}
    lam = []; typ = []
    for i, a in enumerate(word, 1):
        if a in bpos: lam.append(i - bpos[a]); typ.append('B')
        else: lam.append(N + tpos[a] - p - i); typ.append('T')
    if sorted(lam) != list(range(1, N + 1)): return 'not graceful'
    B = [l for l, t in zip(lam, typ) if t == 'B']; T = [l for l, t in zip(lam, typ) if t == 'T']
    if any(B[x] >= B[x+1] for x in range(len(B) - 1)): return '(i) fails'
    if any(T[x] <= T[x+1] for x in range(len(T) - 1)): return '(ii) fails'
    iv = chain_intervals(lam, typ)
    if not is_chain(iv): return 'chain fails'
    return 'OK'

def chain_intervals(lam, typ):
    Tl = sorted(l for l, t in zip(lam, typ) if t == 'T')
    import bisect
    out = []; A = 0
    for l, t in zip(lam, typ):
        if t == 'T': A += 1; continue
        L = len(Tl) - bisect.bisect_right(Tl, l)
        out.append((min(A, L), max(A, L)))
    return out

def is_chain(iv):
    iv = sorted({x for x in iv if x[0] < x[1]}, key=lambda x: x[1] - x[0])
    return all(iv[j][0] <= iv[j-1][0] and iv[j-1][1] <= iv[j][1] for j in range(1, len(iv)))

def verify(lab, E, leaves, beta, sizes):
    """Independent check (no band theory): labels 0..m, graceful, tree = centre with beta leaves and
    arms of the given sizes, and greedy peel of the arm leaves by the definition of a removable leaf
    down to a star with the centre at an end (nested, so buildable by end insertions)."""
    n = len(lab); m = n - 1
    if sorted(lab.values()) != list(range(n)): return 'labels'
    if sorted(abs(lab[a] - lab[b]) for a, b in E) != list(range(1, m + 1)): return 'not graceful'
    if len(E) != m: return 'edges'
    deg = {}
    for a, b in E: deg[a] = deg.get(a, 0) + 1; deg[b] = deg.get(b, 0) + 1
    c = 'c'
    nb = [b if a == c else a for a, b in E if c in (a, b)]
    if sorted(deg[v] - 1 for v in nb) != sorted([0] * beta + list(sizes)): return 'wrong tree'
    if sum(1 for v in deg if deg[v] == 1 and v != c) != beta + sum(sizes): return 'wrong tree'
    names = sorted(lab, key=lambda v: lab[v]); idx = {v: i for i, v in enumerate(names)}
    ea = np.array([idx[a] for a, b in E]); eb = np.array([idx[b] for a, b in E])
    alive = np.ones(len(E), bool); valive = np.ones(n, bool)
    leafedge = {}
    for j, (a, b) in enumerate(E):
        if b in leaves: leafedge[idx[b]] = j
        if a in leaves: leafedge[idx[a]] = j
    rem = set(leafedge)
    while rem:
        rank = np.cumsum(valive) - 1          # current label of each original index
        pa = rank[ea]; pb = rank[eb]; lo = np.minimum(pa, pb); hi = np.maximum(pa, pb); ln = hi - lo
        for v in sorted(rem, reverse=True):
            j = leafedge[v]; r = ln[j]; x = rank[v]
            ok = ((lo < x) & (x < hi)) == (ln > r)
            if ok[alive].all(): break
        else: return 'stuck with %d leaves left' % len(rem)
        rem.remove(v); alive[leafedge[v]] = False; valive[v] = False
        # graceful re-check
        rank = np.cumsum(valive) - 1; L = np.sort(np.abs(rank[ea] - rank[eb])[alive])
        if not (L == np.arange(1, alive.sum() + 1)).all(): return 'peel broke gracefulness'
    rank = np.cumsum(valive) - 1
    if rank[idx['c']] != 0: return 'centre not at 0 after peel'
    return 'OK'
