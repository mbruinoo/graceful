"""Lemma 22.4 versus the Huang-Kotzig-Rosa amalgamation (as restated in
Superdock, arXiv:1403.1564, Thm 2.33/2.34): g = f1' on T1 below the boundary
k1, f1' + n2 above it, k1 + f2 on T2.  T1 = the new stem with its hub star,
alpha-labelled by the walk; T2 = S(J,A,M) with a centre-0 growth placement.
For even A both give the same labels; for odd A, Lemma 22.4 is the same
construction applied to the complementary labelling of T2 (reflection y -> -y)."""
import itertools

def spider_tree(J, A, M):
    E, idx = [], 1
    for _ in range(J):
        prev = 0
        for _ in range(A):
            E.append((prev, idx)); prev = idx; idx += 1
        for _ in range(M):
            E.append((prev, idx)); idx += 1
    return idx, E

def growth_placements(nv, E):
    adj = {v: [] for v in range(nv)}
    for a, b in E: adj[a].append(b); adj[b].append(a)
    m = nv - 1
    for perm in itertools.permutations(range(1, nv)):
        lab = (0,) + perm
        if sorted(abs(lab[a]-lab[b]) for a, b in E) != list(range(1, m+1)): continue
        ok, st = True, [(0, -1, 10**9)]
        while st and ok:
            v, p, L = st.pop()
            for w in adj[v]:
                if w != p:
                    l = abs(lab[v]-lab[w]); ok &= l < L; st.append((w, v, l))
        if ok: yield lab

def lemma_22_4(J, A, M, lab, E):
    N = len(E); m = N + A + M
    new = {('h',): 0}
    for i in range(M): new[('l', i)] = m - M + 1 + i
    xs = [0]
    for j in range(1, A + 1):
        xs.append(m - M - (j+1)//2 + 1 if j % 2 else j // 2)
    xA = xs[A]
    old = {v: (xA + y if A % 2 == 0 else xA - y) for v, y in enumerate(lab)}
    return xs, old, m

def hkr(J, A, M, lab, E):
    N = len(E)
    # T1 alpha-labelling: the walk with leaves, lengths 1..A+M, boundary k1
    n1 = A + M
    xs1 = [0] + [ (n1 - (j+1)//2 + 1 - M) if j % 2 else j//2 for j in range(1, A+1)]
    k1 = A // 2
    g1 = [x if x <= k1 else x + N for x in xs1]
    old = {v: k1 + y for v, y in enumerate(lab)}
    return g1, old

for (J, A, M) in [(1, 2, 1), (1, 2, 2), (2, 2, 1), (1, 4, 1), (2, 1, 2)]:
    nv, E = spider_tree(J, A, M)
    cnt = 0
    for lab in growth_placements(nv, E):
        xs, old, m = lemma_22_4(J, A, M, lab, E)
        if A % 2 == 0:
            g1, old2 = hkr(J, A, M, lab, E)
            assert g1 == xs and old == old2, (J, A, M, lab, xs, g1)
        cnt += 1
        if cnt >= 20: break
    print((J, A, M), "placements compared:", cnt, "(identical labels)" if A % 2 == 0 else "(odd A: not compared)")
