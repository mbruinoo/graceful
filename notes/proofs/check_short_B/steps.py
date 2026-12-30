"""The construction of short_B_30dec.md, written from its text (reader B's own code): swap lemma, zero-sum blocks, Hall orderings,
the finish for free leaves (section 5) and for free nodes with two neighbours (section 6)."""
import random
from collections import defaultdict, Counter
def swap(ys, ls, k, r):
    """permute ys so that every value of y - l occurs at most K = beta + beta' + 2 times; returns ys, K, number of swaps"""
    ys = list(ys); D = len(ys)
    if not D: return ys, 2, 0
    K = max(Counter(ys).values())+max(Counter(ls).values())+2; cnt = [0]*k; at = [[] for _ in range(k)]
    for i in range(D): z = (ys[i]-ls[i]) % k; cnt[z] += 1; at[z].append(i)
    n = 0
    for z0 in range(k):
        while cnt[z0] > K:
            i = at[z0].pop()
            if (ys[i]-ls[i]) % k != z0: continue        # moved away earlier
            for tries in range(100000):
                j = r.randrange(D); a, b = (ys[j]-ls[i]) % k, (ys[i]-ls[j]) % k
                if cnt[a] < K-1 and cnt[b] < K-1: break
            else: raise AssertionError('no partner')
            cnt[z0] -= 1; cnt[(ys[j]-ls[j]) % k] -= 1; cnt[a] += 1; cnt[b] += 1; ys[i], ys[j] = ys[j], ys[i]; at[a].append(i); at[b].append(j); n += 1
    assert max(cnt) <= K; return ys, K, n
def zero_k(vals, k):
    """positions of k of the first 2k - 1 values that add to 0 (Erdos-Ginzburg-Ziv)"""
    vals = vals[:2*k-1]; reach = {(0, 0): ()}
    for i, v in enumerate(vals):
        for (c, s), p in list(reach.items()):
            if c < k: reach.setdefault((c+1, (s+v) % k), p+(i,))
    return reach[k, 0]
memo = {}
def hall(zs, k):
    """an ordering y of Z_k with y_i - z_i all different; needs sum z = 0"""
    key = tuple(zs)
    if key in memo: return memo[key]
    out = [None]*k
    def go(i, uy, ul):
        if i == k: return True
        for y in range(k):
            l = (y-zs[i]) % k
            if not uy >> y & 1 and not ul >> l & 1:
                out[i] = y
                if go(i+1, uy | 1 << y, ul | 1 << l): return True
        return False
    memo[key] = out[:] if go(0, 0, 0) else None; return memo[key]
def blocks(pool, k, ans):
    """pool: z -> list of free nodes, sizes adding to a multiple of k, sum of z = 0. Gives every node its number."""
    rest = []
    for z in range(k):
        L = pool[z]
        while len(L) >= k:
            for y in range(k): ans[L.pop()] = y          # k equal values: the numbers 0..k-1 in any order
        rest += [(z, u) for u in L]
    rest.sort(); assert len(rest) % k == 0
    if sum(z for z, _ in rest) % k: raise ValueError('sum not 0')
    while rest:
        P = zero_k([z for z, _ in rest], k) if len(rest) > k else range(k); B = [rest[i] for i in P]; S = set(P); rest = [e for i, e in enumerate(rest) if i not in S]
        for (z, u), y in zip(B, hall([z for z, _ in B], k)): ans[u] = y
def leaves(k, N, M, z, r):
    """section 5: numbers for free leaves with patterns z"""
    ans = {}; pool = defaultdict(list)
    for u, v in enumerate(z): pool[v].append(u)
    s = min(min(N), min(M)); assert s >= 0
    ys = [y for y in range(k) for _ in range(N[y]-s)]; ls = [l for l in range(k) for _ in range(M[l]-s)]; ys, K, n = swap(ys, ls, k, r)
    for y, l in zip(ys, ls): ans[pool[(y-l) % k].pop()] = y
    blocks(pool, k, ans); return [ans[u] for u in range(len(z))], K, n
def cut(k, b, m):
    """section 6, step 2: excess lengths b into pairs (top, type), with m moves"""
    b = b[:]; P = []; odd = 0; J = 0
    for j in range(k-1):
        odd ^= b[j] & 1
        if odd: J += 1
    odd = 0; b0 = b[:]
    for j in range(k-1):
        odd ^= b0[j] & 1
        if odd: P.append((j+1, 1)); b[j] -= 1; b[j+1] -= 1
    assert all(x % 2 == 0 for x in b)
    for i in range(m): j = i % k; P += [((j+1) % k, 1)]*2; b[j] -= 2; b[(j+1) % k] -= 2
    assert min(b) >= 0; P += [(l, 0) for l in range(k) for _ in range(b[l]//2)]; return P, J
def two(k, N, M, z, h, r, wrong=False):
    """section 6: numbers for free nodes with lengths y - z, y - z - h; wrong=True takes the other admissible number of moves"""
    q = len(z); n1 = sum(h); s = min(min(N), min(x//2 for x in M))-6; assert s >= 0
    a = [x-s for x in N]; b = [x-2*s for x in M]; good = []; adm = []
    for m in range(k, 2*k):
        P, J = cut(k, b, m); t1 = J+2*m; assert t1 == sum(t for _, t in P) and 2*k <= t1 < 5*k and len(P) == sum(a)
        if (t1-n1) % k == 0:
            adm.append(m); Z = sum(y*c for y, c in enumerate(a))-sum(t for t, _ in P)
            if (Z-sum(z)) % k == 0: good.append(m)
    assert len(adm) == (1 if k % 2 else 2) and len(good) == 1, (adm, good)
    m = good[0]
    if wrong: m = next(x for x in adm if x != m)
    P, J = cut(k, b, m); P.sort(key=lambda p: -p[1]); t1 = J+2*m; top1 = [t for t, _ in P[:t1]]; top0 = [t for t, _ in P[t1:]]; assert max(Counter(top1).values()) <= 5
    deck = [y for y in range(k) for _ in range(5)]; r.shuffle(deck); y1 = deck[:t1-1]
    y1.append((sum(x for x, g in zip(z, h) if g)+sum(top1)-sum(y1)) % k); c1 = Counter(y1); assert max(c1.values()) <= 6
    y0 = [y for y in range(k) for _ in range(a[y]-c1[y])]; y1, K1, _ = swap(y1, top1, k, r); y0, K0, n = swap(y0, top0, k, r); assert K1 <= 13
    ans = {}; pool = [defaultdict(list), defaultdict(list)]
    for u in range(q): pool[h[u]][z[u]].append(u)
    for g, ys, ts in ((1, y1, top1), (0, y0, top0)):
        for y, t in zip(ys, ts): ans[pool[g][(y-t) % k].pop()] = y
    blocks(pool[1], k, ans); blocks(pool[0], k, ans); return [ans[u] for u in range(q)], K0, n
