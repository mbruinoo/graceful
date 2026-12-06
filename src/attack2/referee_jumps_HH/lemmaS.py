# Independent implementation of Lemma S and Theorem A from REPORT.md text only.
import random, sys
from collections import Counter

def lemmaS(b, c):
    """b,c nondecreasing, b_i<=c_i. returns permutation rho as dict on 1..alpha+beta (list index 1..)."""
    alpha = len(b); beta = max(c) if c else 0
    assert all(b[i] <= b[i+1] for i in range(alpha-1)) and all(c[i] <= c[i+1] for i in range(alpha-1))
    assert all(b[i] <= c[i] for i in range(alpha))
    n = alpha + beta
    # lower path steps
    s = [i+1 + b[i] for i in range(alpha)]
    x = [y+1 + sum(1 for bi in b if bi <= y) for y in range(beta)]
    t = [i+1 + c[i] for i in range(alpha)]
    l = [y+1 + sum(1 for ci in c if ci <= y) for y in range(beta)]
    assert sorted(s+x) == list(range(1, n+1)) and sorted(t+l) == list(range(1, n+1))
    rho = [0]*(n+1)
    for i in range(alpha): rho[s[i]] = t[i]
    for y in range(beta): rho[x[y]] = l[y]
    return rho

def jumps(rho):
    return Counter(rho[i]-i for i in range(1, len(rho)))

def euler_trail(edges, nverts, start, rng):
    # edges: list of (u,v,label); Hierholzer, returns vertex sequence
    adj = [[] for _ in range(nverts)]
    for idx, (u, v, _) in enumerate(edges):
        adj[u].append(idx)
        if u != v: adj[v].append(idx)
    if rng:
        for a in adj: rng.shuffle(a)
    used = [False]*len(edges)
    stack = [start]; trail = []
    ptr = [0]*nverts
    while stack:
        v = stack[-1]
        while ptr[v] < len(adj[v]) and used[adj[v][ptr[v]]]:
            ptr[v] += 1
        if ptr[v] == len(adj[v]):
            trail.append(stack.pop())
        else:
            e = adj[v][ptr[v]]; used[e] = True
            u, w, _ = edges[e]
            stack.append(w if u == v else u)
    trail.reverse()
    assert all(used), "not connected"
    return trail

def theoremA(X, rng=None, oprime_mode='greedy'):
    """X: list of ints, sum 0, negatives in {-1,-2}, positives contain 1..M. returns rho (perm list idx 1..len(X))."""
    nz = [h for h in X if h != 0]; zeros = len(X) - len(nz)
    P = [h for h in nz if h > 0]
    n1 = nz.count(-1); n2 = nz.count(-2)
    assert len(P)+n1+n2 == len(nz)
    if not P:
        return list(range(len(X)+1))
    M = max(P); sigma = sum(P); assert sigma == n1 + 2*n2
    assert all(v in P for v in range(1, M+1))
    r = sigma % 2
    K = (M+1)//2
    # edges with a "loop-available" record
    edges = []
    for h in P:
        if h % 2: k = (h-1)//2; edges.append([k, k+1, h])
        else: k = h//2; edges.append([k, k, h])
    deg = [0]*(K+1)
    for u, v, h in edges: deg[u] += 1; deg[v] += 1
    O = {v for v in range(K+1) if deg[v] % 2}
    T = {0, 1} if r else set()
    F = O ^ T
    for par in (0, 1):
        cls = sorted(v for v in F if v % 2 == par)
        assert len(cls) % 2 == 0, ("odd class", par)
        for j in range(0, len(cls), 2):
            u, v = cls[j], cls[j+1]
            for k in range(u+1, v, 2):
                # find a loop at k not yet toggled
                idx = [e for e in range(len(edges)) if edges[e][0] == k and edges[e][1] == k and edges[e][2] == 2*k]
                assert idx, ("no loop", k)
                e = idx[0]
                edges[e] = [k-1, k+1, 2*k]
                edges[e].append('t')
    # each loop used at most once: edges with 't' count per k
    tk = Counter(e[2]//2 for e in edges if len(e) == 4)
    assert all(c == 1 for c in tk.values()), tk
    deg = [0]*(K+1)
    for e in edges: deg[e[0]] += 1; deg[e[1]] += 1
    assert {v for v in range(K+1) if deg[v] % 2} == T
    trail = euler_trail([tuple(e[:3]) for e in edges], K+1, 0, rng)
    alpha = len(P); assert len(trail) == alpha+1
    assert trail[0] == 0 and trail[-1] == r, (trail[-1], r)
    h = [trail[i-1]+trail[i] for i in range(1, alpha+1)]
    assert sorted(h) == sorted(P)
    o = [trail[i] for i in range(1, alpha)]   # o_1..o_{alpha-1}
    assert sum(o) == (sigma-r)//2
    assert n1 >= r and n2 <= sum(o)
    # choose o'
    op = [0]*len(o); rem = n2
    order = list(range(len(o)))
    if oprime_mode == 'random' and rng: rng.shuffle(order)
    if oprime_mode == 'random' and rng:
        # random split
        while rem > 0:
            i = rng.choice([i for i in range(len(o)) if op[i] < o[i]])
            op[i] += 1; rem -= 1
    else:
        for i in order:
            t = min(o[i], rem); op[i] = t; rem -= t
    assert rem == 0
    b = [0]*alpha
    for i in range(alpha-1): b[i+1] = b[i] + h[i] - op[i]
    c = [b[i]+h[i] for i in range(alpha)]
    rho = lemmaS(b, c)
    n = alpha + max(c)
    rho = rho + [n+j for j in range(1, zeros+1)]
    return rho

def check(X, rho):
    n = len(X)
    assert len(rho) == n+1 and sorted(rho[1:]) == list(range(1, n+1)), "not perm"
    assert Counter(rho[i]-i for i in range(1, n+1)) == Counter(X), "jumps wrong"

def invneg(rho):
    n = len(rho)-1
    inv = [0]*(n+1)
    for i in range(1, n+1): inv[rho[i]] = i
    return inv

def gen_all(maxsize):
    """all zero-free multisets with negatives in {-1,-2}, positives containing 1..M, sum 0, size<=maxsize."""
    out = []
    def rec(M, k, counts, size):
        # counts for values 1..M, choose multiplicity >=1 each
        pass
    # enumerate M and multiplicities m_1..m_M >=1
    def comps(M, maxP):
        # yield lists of multiplicities
        def rr(v, left, cur):
            if v == M+1:
                yield list(cur); return
            # remaining values need at least 1 each
            need = M - v
            for m in range(1, left-need+1):
                cur.append(m); yield from rr(v+1, left-m, cur); cur.pop()
        yield from rr(1, maxP, [])
    for M in range(1, maxsize+1):
        for tot in range(M, maxsize+1):
            for ms in comps(M, tot):
                if sum(ms) != tot: continue
                sigma = sum((v+1)*ms[v] for v in range(M))
                for n2 in range(0, sigma//2+1):
                    n1 = sigma - 2*n2
                    if tot + n1 + n2 <= maxsize:
                        X = [v+1 for v in range(M) for _ in range(ms[v])] + [-1]*n1 + [-2]*n2
                        out.append(X)
    return out

if __name__ == '__main__':
    N = int(sys.argv[1]); rng = random.Random(1)
    allX = gen_all(N)
    bysize = Counter(len(x) for x in allX)
    print("multisets", len(allX), dict(sorted(bysize.items())))
    cnt = 0
    for X in allX:
        for mode in ('greedy', 'random'):
            for rep in range(2 if mode == 'random' else 1):
                rho = theoremA(X, rng, mode); check(X, rho)
                nx = [-x for x in X]; check(nx, invneg(rho)); cnt += 2
        # with zeros
        Z = X + [0, 0]
        check(Z, theoremA(Z, rng))
    print("verified outputs", cnt, "OK")
