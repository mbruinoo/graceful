# Referee Y: independent check of the pk4 tables (written from REPORT.md text, not pk4.py).
import sys
from collections import Counter

def R_table(k):
    """rows (lo, hi, d) of R(u) + top block, in mirrored coords, from the REPORT tables."""
    u = (k + 2) // 4; N = 3 * u
    if u % 2 == 0:
        v = u // 2; assert k == 8*v - 2
        rows = [(1,1,-1),(2,v,1),(v+1,2*v-2,3),(2*v-1,2*v-1,2*v+1),(2*v,2*v,3),(2*v+1,2*v+1,1-2*v),
                (2*v+2,3*v-3,3),(3*v-2,3*v-2,2*v+3),(3*v-1,3*v-1,3-2*v),(3*v,3*v,1),(3*v+1,3*v+1,2*v+1),
                (3*v+2,3*v+2,1-2*v),(3*v+3,4*v-1,-1),(4*v,4*v,1),(4*v+1,4*v+1,1-2*v),(4*v+2,4*v+2,2*v-1),
                (4*v+3,5*v+1,-1),(5*v+2,6*v-1,1),(6*v,6*v,4-4*v),(6*v+1,8*v-4,1)]
    else:
        v = (u - 1) // 2; assert k == 8*v + 2
        rows = [(1,1,-1),(2,v,1),(v+1,v+2,2*v-3),(v+3,2*v-1,-1),(2*v,2*v,2*v-1),(2*v+1,2*v+1,1-2*v),
                (2*v+2,2*v+2,2*v+3),(2*v+3,3*v-1,-3),(3*v,3*v+2,1),(3*v+3,3*v+3,2*v+3),(3*v+4,4*v-4,1),
                (4*v-3,4*v-3,3),(4*v-2,4*v-2,1-2*v),(4*v-1,4*v+1,3),(4*v+2,4*v+2,4),(4*v+3,5*v-3,5),
                (5*v-2,5*v-2,-2*v-1),(5*v-1,5*v-1,1-2*v),(5*v,5*v+2,3),(5*v+3,5*v+3,1-2*v),(5*v+4,6*v+1,3),
                (6*v+2,6*v+2,5-2*v),(6*v+3,6*v+3,-2*v-5),(6*v+4,8*v,1)]
    return v, rows

def pairs(k, strict=True):
    v, rows = R_table(k)
    if strict:
        for lo, hi, d in rows: assert hi >= lo - 1, (k, lo, hi)
    P = []
    p = 3*k//2 + 3
    for a in range(1, k-1):
        if a != k//2 + 3: P.append((k+a, k-a))
    P += [(2*k+1, 1), (2*k+1, k//2 - 3), (p, 7*k//2 + 1)]
    for lo, hi, d in rows:
        for i in range(lo, hi+1): P.append((3*k+1-i, 3*k+1+i+d))
    return P

def P_def(k):
    """P(k) from README for k even: hub multiset, leaf set, length set."""
    assert k % 2 == 0
    hubs = list(range(k+1, 2*k-1)) + [2*k+1, 2*k+1] + list(range(2*k+3, 3*k+1))
    leaves = list(range(1, k)) + [3*k+1] + list(range(3*k+3, 4*k+1))
    lengths = [L for L in range(1, 2*k+1) if L not in (3, 2*k-1)]
    return Counter(hubs), sorted(leaves), sorted(lengths)

def checkP(k, P):
    H, Lf, Ln = P_def(k)
    if Counter(h for h, f in P) != H: return 'hubs'
    if sorted(f for h, f in P) != Lf: return 'leaves'
    if sorted(abs(h-f) for h, f in P) != Ln: return 'lengths'
    return 'ok'

def inclass(k):
    return (k % 8 == 6 and k >= 38) or (k % 8 == 2 and k >= 58)

def tree(k, M, P):
    """Build S(2k,4,M) from the README skeleton + P(k) via Lemma 22.1; return (labels-edges)."""
    J = 2*k; m = J*(4+M)
    r = lambda c: J-1 if c == 0 else (0 if c == 1 else J-c)
    def w(c):
        sp = {k-2: k, k-1: k-1, k: k+1}
        return sp.get(c, J-1-c)
    stems = []
    for c in range(J):
        u1, b2, u3, b4, dl = c, J + r(c) - c, J + c, 2*J + w(c) - c, 2*J + 1 + c
        stems.append((u1, b2, u3, b4, dl))
    leaves = {s[3]: [] for s in stems}
    assert len(leaves) == J
    # cross
    for h in leaves:
        if h % 2 == 1 and J+1 <= h <= 2*J-3: leaves[h].append(2*h+2)
        if h % 2 == 1 and 2*J+5 <= h <= 3*J-1: leaves[h].append(2*h-2*J)
    if k % 2 == 0:
        leaves[2*J] += [2*J+3, 2*J+6]; leaves[2*J+2] += [3*J+3, 4*J]; leaves[2*J-3].append(2*J-2)
    else:
        leaves[2*J] += [2*J-2, 2*J+3]; leaves[2*J+2] += [3*J+3, 4*J]; leaves[2*J+7].append(2*J+6)
    for h, f in P: leaves[2*h-1].append(2*f-1)
    edges = []
    for (u1, b2, u3, b4, dl) in stems:
        x1, x2, x3, x4 = m - u1, b2, m - u3, b4
        edges += [(0, x1), (x1, x2), (x2, x3), (x3, x4)]
        assert len(leaves[b4]) == 2, (b4, leaves[b4])
        for f in leaves[b4]: edges.append((x4, f))
        for t in range(M - 2): edges.append((x4, b4 + dl + J*t))
    return m, edges, stems

def check_tree(k, M, m, edges, stems):
    J = 2*k
    verts = set(x for e in edges for x in e)
    if verts != set(range(m+1)): return 'labels'
    if len(edges) != m: return 'edgecount'
    if sorted(abs(a-b) for a, b in edges) != list(range(1, m+1)): return 'lengths'
    # shape: centre 0 deg J, each neighbour starts path of length 4 ending in hub with M leaves
    adj = {x: [] for x in verts}
    for a, b in edges: adj[a].append(b); adj[b].append(a)
    if len(adj[0]) != J: return 'centre'
    for s in adj[0]:
        prev, cur = 0, s
        for step in range(3):
            nb = [y for y in adj[cur] if y != prev]
            if len(nb) != 1: return 'stem'
            prev, cur = cur, nb[0]
        lv = [y for y in adj[cur] if y != prev]
        if len(lv) != M or any(len(adj[y]) != 1 for y in lv): return 'hub'
    # growth: definition (longest first, exactly one foot already used)
    es = sorted(edges, key=lambda e: -abs(e[0]-e[1]))
    used = set(es[0])
    for a, b in es[1:]:
        if (a in used) == (b in used): return 'growth'
        used.add(a); used.add(b)
    # Theorem 7 form from centre 0: lengths strictly decrease away from 0
    stack = [(0, None, 10**9)]
    while stack:
        x, p, L = stack.pop()
        for y in adj[x]:
            if y == p: continue
            l = abs(x-y)
            if l >= L: return 'decrease'
            stack.append((y, x, l))
    return 'ok'

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'P':
        lo, hi = int(sys.argv[2]), int(sys.argv[3])
        cnt = Counter(); bad = []
        for k in range(lo, hi+1):
            if not inclass(k): continue
            res = checkP(k, pairs(k))
            cnt[k % 8] += 1; cnt[k % 12 == 10] += 0
            if res != 'ok': bad.append((k, res))
        n10 = sum(1 for k in range(lo, hi+1) if inclass(k) and k % 12 == 10)
        print('P(k) checked: k%8==6:', cnt[6], ' k%8==2:', cnt[2], ' of which k%12==10:', n10, ' bad:', bad[:10])
    elif mode == 'below':
        for k in range(10, 60, 4):
            if inclass(k): continue
            try: res = checkP(k, pairs(k, strict=False))
            except Exception as e: res = repr(e)
            print(k, res)
    elif mode == 'T':
        ks = [int(x) for x in sys.argv[2].split(',')]; Ms = [int(x) for x in sys.argv[3].split(',')]
        bad = []; n = 0
        for k in ks:
            for M in Ms:
                m, E, S = tree(k, M, pairs(k)); n += 1
                res = check_tree(k, M, m, E, S)
                if res != 'ok': bad.append((k, M, res))
        print('trees:', n, 'bad:', bad)
