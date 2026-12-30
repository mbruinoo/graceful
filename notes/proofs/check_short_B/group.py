"""Construction of short_B_30dec.md for any A = Z_d1 x ... x Z_dg (reader B's own code). Elements are 0..k-1 (mixed radix), tables add, sub."""
import itertools, math, random
from collections import Counter, defaultdict
class Grp:
    def __init__(s, *d):
        s.d = d; s.g = len(d); s.el = list(itertools.product(*map(range, d))); ix = {a: i for i, a in enumerate(s.el)}; s.k = len(s.el); R = range(s.k)
        s.add = [[ix[tuple((x+y) % m for x, y, m in zip(a, b, d))] for b in s.el] for a in s.el]; s.sub = [[0]*s.k for _ in R]
        for a in R:
            for b in R: s.sub[s.add[a][b]][b] = a
        s.e = [0]+[ix[tuple(int(i == j) for j in range(s.g))] for i in range(s.g)]      # e[0] = 0, e[1..g] the generators
        s.memo = {}
    def mul(s, c, a): return s.ix([c*x % m for x, m in zip(s.el[a], s.d)])
    def ix(s, t):
        i = 0
        for x, m in zip(t, s.d): i = i*m+int(x)
        return i
    def sum(s, xs): return s.wsum(Counter(xs).items())
    def wsum(s, pairs):
        t = [0]*s.g
        for a, c in pairs:
            for i, x in enumerate(s.el[a]): t[i] += c*x
        return s.ix([x % m for x, m in zip(t, s.d)])
def swap(A, ys, ls, r):
    ys = list(ys); D = len(ys); k = A.k; sub = A.sub
    if not D: return ys, 0
    K = max(Counter(ys).values())+max(Counter(ls).values())+2; cnt = [0]*k; at = [[] for _ in range(k)]
    for i in range(D): z = sub[ys[i]][ls[i]]; cnt[z] += 1; at[z].append(i)
    for z0 in range(k):
        while cnt[z0] > K:
            i = at[z0].pop()
            if sub[ys[i]][ls[i]] != z0: continue
            while True:
                j = r.randrange(D); a, b = sub[ys[j]][ls[i]], sub[ys[i]][ls[j]]
                if cnt[a] < K-1 and cnt[b] < K-1: break
            cnt[z0] -= 1; cnt[sub[ys[j]][ls[j]]] -= 1; cnt[a] += 1; cnt[b] += 1; ys[i], ys[j] = ys[j], ys[i]; at[a].append(i); at[b].append(j)
    assert max(cnt) <= K; return ys, max(cnt)
def zero_k(A, vals):
    k = A.k; reach = {(0, 0): ()}
    for i, v in enumerate(vals[:2*k-1]):
        for (c, s), p in list(reach.items()):
            if c < k: reach.setdefault((c+1, A.add[s][v]), p+(i,))
    return reach[k, 0]                               # Erdos-Ginzburg-Ziv in A
def hall(A, zs):
    """an ordering y of A with all y_i - z_i different (None if there is none); search with random restarts, complete if a run ends by itself"""
    key = tuple(zs); k = A.k; r = random.Random(1)
    if key in A.memo: return A.memo[key]
    out = [None]*k; budget = 200; full = [0]*k; sub, add = A.sub, A.add
    def go(uy, ul, left):
        nonlocal nodes
        if not left: return True
        nodes -= 1
        if nodes < 0: raise TimeoutError
        best = None
        for z in {zs[i] for i in left}:
            ch = [y for y in range(k) if not uy >> y & 1 and not ul >> sub[y][z] & 1]
            if best is None or len(ch) < len(best[1]): best = (z, ch)
        for y in range(k):                           # a number, or a difference, with few places left
            if not uy >> y & 1 and not any(not ul >> sub[y][zs[i]] & 1 for i in left): return False
            if not ul >> y & 1 and not any(not uy >> add[y][zs[i]] & 1 for i in left): return False
        i = next(i for i in left if zs[i] == best[0]); rest = [j for j in left if j != i]; r.shuffle(best[1])
        for y in best[1]:
            out[i] = y
            if go(uy | 1 << y, ul | 1 << sub[y][zs[i]], rest): return True
        return False
    while True:
        nodes = budget
        try: A.memo[key] = out[:] if go(0, 0, list(range(k))) else None; return A.memo[key]
        except TimeoutError: budget = int(budget*1.2)
def blocks(A, pool, ans):
    k = A.k; rest = []
    for z in range(k):
        L = pool[z]; same = A.mul(k, z) == 0; assert same
        while len(L) >= k:
            for y in range(k): ans[L.pop()] = y
        rest += [(z, u) for u in L]
    assert len(rest) % k == 0
    if A.sum(z for z, _ in rest): raise ValueError('sum not 0')
    while rest:
        P = zero_k(A, [z for z, _ in rest]) if len(rest) > k else range(k); B = sorted(rest[i] for i in P); S = set(P); rest = [e for i, e in enumerate(rest) if i not in S]
        for (z, u), y in zip(B, hall(A, [z for z, _ in B])): ans[u] = y
def leaves(A, N, M, z, r):
    ans = {}; pool = defaultdict(list); R = range(A.k)
    for u, v in enumerate(z): pool[v].append(u)
    s = min(min(N), min(M)); assert s >= 0
    ls = [l for l in R for _ in range(M[l]-s)]; ys, _ = swap(A, [y for y in R for _ in range(N[y]-s)], ls, r)
    for y, l in zip(ys, ls): ans[pool[A.sub[y][l]].pop()] = y
    blocks(A, pool, ans); return [ans[u] for u in range(len(z))]
def cut(A, b, n, target, flip=0):
    """section 6, steps 3 and 4: pairs (top, type); n[i] free nodes of class i; target: the wanted sum of all tops. flip: control, take the wrong option"""
    k, g, add, sub, e, d = A.k, A.g, A.add, A.sub, A.e, A.d; b = b[:]; P = [[] for _ in range(g+1)]; R = range(k)
    def pair(t, i): P[i].append(t); b[t] -= 1; b[sub[t][e[i]]] -= 1
    # odd counts: sweep the tree whose edges a - a+e_i need a_i <= d_i - 2 and a_j = 0 for j < i, from the far ends to 0
    par = [x & 1 for x in b]
    for a in sorted(range(1, k), key=lambda a: (next(i for i, x in enumerate(A.el[a]) if x), -next(x for x in A.el[a] if x))):
        i = next(i for i, x in enumerate(A.el[a]) if x)
        if par[a]: pair(a, i+1); par[a] = 0; par[sub[a][e[i+1]]] ^= 1
    assert not any(par) and all(x % 2 == 0 for x in b)
    def coset(i):
        a = 0; out = []
        for _ in range(d[i-1]): out.append(a); a = add[a][e[i]]
        return out
    for i in range(1, g+1):                           # number of pairs of type i: = n_i mod k
        if k % 2 == 0 and d[i-1] % 2 and (len(P[i])-n[i]) % 2:
            for a in coset(i): pair(a, i)
        extra = d[i-1] if d[i-1] % 2 == 0 else 0      # the option of step 4 adds d_i pairs either way
        R1 = [x for x in range(1, k+1) if (len(P[i])+extra+2*x-n[i]) % k == 0]; assert len(R1) == (1 if k % 2 else 2), 'parity'
        for a in range(R1[0]): pair(add[a][e[i]], i); pair(add[a][e[i]], i)
    S = 0                                            # tops so far, with cycles for all even d_i and doubles for the rest
    for i in range(1, g+1): S = add[S][A.sum(P[i])]
    ev = [i for i in range(1, g+1) if d[i-1] % 2 == 0]
    for i in ev: S = add[S][A.sum(coset(i))]
    c = b[:]
    for i in ev:
        for a in coset(i): c[a] -= 2
    S = add[S][A.wsum((l, x//2) for l, x in enumerate(c))]; miss = sub[target][S]; assert A.mul(2, miss) == 0
    for i in ev:
        half = A.el[miss][i-1] == d[i-1]//2; assert half or A.el[miss][i-1] == 0; C = coset(i)
        if flip and i == ev[0]: half = not half
        for t in (C[1::2]*2 if half else C): pair(t, i)
    assert min(b) >= 0; P[0] = [l for l in R for _ in range(b[l]//2)]; return P
def two(A, N, M, z, h, r, flip=0):
    k, g, add, sub, e = A.k, A.g, A.add, A.sub, A.e; q = len(z); n = Counter(h); s = min(min(N), min(x//2 for x in M))-6*g; assert s >= 0
    a = [x-s for x in N]; Sz = A.sum(z); P = cut(A, [x-2*s for x in M], n, sub[A.wsum(enumerate(a))][Sz], flip)
    pool = [defaultdict(list) for _ in range(g+1)]; ans = {}
    for u in range(q): pool[h[u]][z[u]].append(u)
    for i in list(range(1, g+1))+[0]:
        T = P[i]
        if i:
            assert (len(T)-n[i]) % k == 0 and 0 < len(T) <= 5*k and max(Counter(T).values()) <= 5
            deck = [y for y in range(k) for _ in range(5)]; r.shuffle(deck); ys = deck[:len(T)-1]
            ys.append(sub[add[A.sum(zz for zz, c in zip(z, h) if c == i)][A.sum(T)]][A.sum(ys)])
            for y in ys: a[y] -= 1
            assert min(a) >= 0
        else: ys = [y for y in range(k) for _ in range(a[y])]
        ys, top = swap(A, ys, T, r); assert not i or top <= 13
        for y, t in zip(ys, T): ans[pool[i][sub[y][t]].pop()] = y
    for i in range(g+1): blocks(A, pool[i], ans)
    return [ans[u] for u in range(q)]
