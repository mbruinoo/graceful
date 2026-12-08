#!/usr/bin/env python3
"""Independent referee replay of dmove3/PROOF.txt (does not import check.py / explore.py).
A placement = (m, frozenset of edges (lo, hi)) on labels 0..m."""
import sys, random
from collections import defaultdict

def E(pairs): return frozenset((min(p), max(p)) for p in pairs)

def graceful(m, Es):
    if len(Es) != m: return False
    labs = set();  [labs.update(e) for e in Es]
    if labs != set(range(m + 1)): return False
    return sorted(h - l for l, h in Es) == list(range(1, m + 1))

def is_tree(m, Es):
    par = list(range(m + 1))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for l, h in Es:
        a, b = f(l), f(h)
        if a == b: return False
        par[a] = b
    return len(Es) == m

def adj(Es):
    A = defaultdict(set)
    for l, h in Es: A[l].add(h); A[h].add(l)
    return A

def spider_legs(m, Es):
    A = adj(Es)
    if m == 0: return None
    deg = {x: len(A[x]) for x in range(m + 1)}
    big = [x for x in deg if deg[x] >= 3]
    if any(d > 2 for x, d in deg.items() if x not in big[:1]) : return None
    if not big: return ('path', m)
    c = big[0]; legs = []
    for s in A[c]:
        prev, cur, L = c, s, 1
        while len(A[cur]) == 2:
            nx = [y for y in A[cur] if y != prev][0]; prev, cur = cur, nx; L += 1
        legs.append(L)
    return tuple(sorted(legs))

def comp(m, Es): return E((m - l, m - h) for l, h in Es)

def peel(m, Es, X, Y):
    """delete leaves X<Y (non-adjacent), close up. Returns (m-2, Es') ; asserts leaf/nonadjacency."""
    A = adj(Es)
    assert X < Y and len(A[X]) == 1 and len(A[Y]) == 1 and Y not in A[X], ('not nonadjacent leaves', X, Y)
    cl = lambda z: z - (z > X) - (z > Y)
    return m - 2, E((cl(l), cl(h)) for l, h in Es if X not in (l, h) and Y not in (l, h))

def D(m, Es, g1, g2, t1, t2):
    """move D from the definition: old z -> z+[z>=g1]+[z>=g2]; X=g1, Y=g2+1; hang X on old t1, Y on old t2."""
    assert 0 <= g1 <= g2 <= m + 1 and 0 <= t1 <= m and 0 <= t2 <= m
    P = lambda z: z + (z >= g1) + (z >= g2)
    X, Y = g1, g2 + 1
    New = set((P(l), P(h)) for l, h in Es) | {(min(P(t1), X), max(P(t1), X)), (min(P(t2), Y), max(P(t2), Y))}
    New = frozenset(New)
    if not graceful(m + 2, New): return None
    return m + 2, New

def is_D_step_witness(m, Es, m2, Es2, X, Y):
    """P'=(m2,Es2) from P=(m,Es) by D with g1=X, g2=Y-1, hangings = preimages of the tips' neighbours."""
    A = adj(Es2); nx, = A[X]; ny, = A[Y]
    if nx in (X, Y) or ny in (X, Y): return False
    inv = lambda z: z - (z > X) - (z > Y)
    r = D(m, Es, X, Y - 1, inv(nx), inv(ny))
    return r is not None and r == (m2, Es2)

def is_D_step_brute(m, Es, m2, Es2):
    """any g1<=g2, any old hangings: exhaustive, independent of Lemma 0."""
    if m2 != m + 2: return False
    for g1 in range(m + 2):
        for g2 in range(g1, m + 2):
            P = lambda z: z + (z >= g1) + (z >= g2)
            mapped = set((P(l), P(h)) for l, h in Es)
            if not mapped <= Es2: continue
            rest = Es2 - mapped; X, Y = g1, g2 + 1
            if len(rest) != 2: continue
            ok = True; hit = set()
            for l, h in rest:
                o = h if l in (X, Y) else l if h in (X, Y) else None
                nw = l if l in (X, Y) else h
                if o is None or o in (X, Y): ok = False; break
                hit.add(nw)
            if ok and hit == {X, Y} and graceful(m2, Es2): return True
    return False

def path_edges(seq): return E(zip(seq, seq[1:]))

def Z(m): return [j // 2 if j % 2 == 0 else m - (j - 1) // 2 for j in range(m + 1)]

def Tb(t, TE, b):
    """T_b per Section 2: T raised by b+1, legs B (b verts), Cc (b+1 verts) at v=C."""
    C = t + b + 1; m = t + 2 * b + 1
    B = [b - i // 2 if i % 2 == 0 else C + 1 + (i - 1) // 2 for i in range(b)]
    Cc = [i // 2 if i % 2 == 0 else m - (i - 1) // 2 for i in range(b + 1)]
    Es = set((l + b + 1, h + b + 1) for l, h in TE)
    Es |= path_edges([C] + B) | path_edges([C] + Cc)
    return m, E(Es), B, Cc, C

def L(a, b, c):
    """REPORT block-zigzag L(a,b,c), written from the REPORT text."""
    m = a + b + c; C = a + b + 1
    A = [C - a + i // 2 if i % 2 == 0 else C - 1 - (i - 1) // 2 for i in range(a)]
    B = [b - i // 2 if i % 2 == 0 else C + 1 + (i - 1) // 2 for i in range(b)]
    Cc = [i // 2 if i % 2 == 0 else m - (i - 1) // 2 for i in range(c)]
    return m, E(path_edges([C] + A) | path_edges([C] + B) | path_edges([C] + Cc)), A, B, Cc, C

SEEDS = {(1, E([(0, 1)])), (2, E([(0, 2), (1, 2)])), (2, E([(0, 2), (0, 1)]))}
SEED021 = (2, E([(0, 2), (1, 2)])); SEED201 = (2, E([(0, 2), (0, 1)])); SEED01 = (1, E([(0, 1)]))

FAIL = []
def chk(cond, *msg):
    if not cond: FAIL.append(msg); print('FAIL', *msg); 
    return cond

def peel_path_to_seed(m, Es, brute=False):
    """Lemma 5 chain: repeatedly delete both ends. returns list top..bottom, checks every step."""
    chain = [(m, Es)]
    while m >= 3:
        A = adj(Es); ends = sorted(x for x in range(m + 1) if len(A[x]) == 1)
        assert len(ends) == 2
        X, Y = ends
        m2, E2 = peel(m, Es, X, Y)
        chk(graceful(m2, E2), 'L5 not graceful', m)
        chk(is_D_step_witness(m2, E2, m, Es, X, Y), 'L5 not D', m)
        if brute: chk(is_D_step_brute(m2, E2, m, Es), 'L5 brute', m)
        m, Es = m2, E2; chain.append((m, Es))
    return chain

def check_lemma5(M):
    for m in range(3, M + 1):
        m2, E2 = peel(m, path_edges(Z(m)), 0, Z(m)[-1])
        chk((m2, E2) == (m - 2, comp(m - 2, path_edges(Z(m - 2)))), 'L5 formula', m)
        # and for comp Z(m)
        cm = comp(m, path_edges(Z(m))); A = adj(cm); ends = sorted(x for x in A if len(A[x]) == 1)
        chk(peel(m, cm, *ends) == (m - 2, path_edges(Z(m - 2))), 'L5 comp', m)

def theoremA_layer(t, TE, bmax, brute=False, tag=''):
    """Lemmas 1-3 for T: every T_k graceful, tips per Lemma 2, peel == T_{k-1}, D move with stated gaps."""
    for k in range(0, bmax + 1):
        m, Es, B, Cc, C = Tb(t, TE, k)
        chk(graceful(m, Es) and is_tree(m, Es), 'L1', tag, k)
        if k == 0: continue
        X, Y = (k + 1) // 2, C + (k + 1) // 2
        tips = sorted([B[-1], Cc[-1]])
        chk(tips == [X, Y], 'L2 tips', tag, k, tips, X, Y)
        A = adj(Es)
        chk(len(A[X]) == 1 and len(A[Y]) == 1 and Y not in A[X], 'L2 leaves', tag, k)
        nx, = A[X]; ny, = A[Y]
        if k % 2 == 0: chk(nx == Y + 1 and ny == X + 1, 'L2 nb even', tag, k)
        else: chk(nx == Y - 1 and ny == X - 1, 'L2 nb odd', tag, k)
        chk(sorted([abs(nx - X), abs(ny - Y)]) == [C - 1, C + 1], 'L2 lengths', tag, k)
        prev = Tb(t, TE, k - 1)
        chk(peel(m, Es, X, Y) == (prev[0], prev[1]), 'L3 peel', tag, k)
        # D forward with the stated gaps g1=ceil(k/2), g2=t+k+ceil(k/2) (in T_{k-1})
        g1, g2 = (k + 1) // 2, t + k + (k + 1) // 2
        chk((g1, g2) == (X, Y - 1), 'gaps', tag, k)
        chk(is_D_step_witness(prev[0], prev[1], m, Es, X, Y), 'L3 D', tag, k)
        if brute: chk(is_D_step_brute(prev[0], prev[1], m, Es), 'L3 brute', tag, k)

def full_chain_B(a, b, brute=False):
    """Theorem B end to end: start from L(a,b,b+1), peel the stated pairs to a seed, then replay forwards from the seed."""
    m, Es, A_, B, Cc, C = L(a, b, b + 1)
    chk(graceful(m, Es) and is_tree(m, Es), 'B graceful', a, b)
    want = tuple(sorted([x for x in (a, b, b + 1) if x > 0]))
    sh = spider_legs(m, Es)
    chk(sh == want if a > 0 else sh == ('path', 2 * b + 1), 'B shape', a, b, sh)
    # identification with T_b, T = comp Z(a)
    TE = comp(a, path_edges(Z(a))) if a > 0 else frozenset()
    chk(Tb(a, TE, b)[:2] == (m, Es), 'B ident T_b', a, b)
    chk(Tb(a, TE, 0)[:2] == (a + 1, path_edges(Z(a + 1))), 'T0=Z(a+1)', a)
    chain = [(m, Es)]; moves = []
    cur = (m, Es)
    for k in range(b, 0, -1):
        C = a + k + 1; X, Y = (k + 1) // 2, C + (k + 1) // 2
        nxt = peel(cur[0], cur[1], X, Y); moves.append((X, Y)); chain.append(nxt); cur = nxt
    chk(cur == (a + 1, path_edges(Z(a + 1))), 'B reaches Z(a+1)', a, b)
    pc = peel_path_to_seed(*cur, brute=brute)
    chain += pc[1:]
    bottom = chain[-1]
    nmoves = len(chain) - 1
    chk(nmoves == b + a // 2, 'move count', a, b, nmoves)
    chk(bottom in SEEDS, 'bottom seed', a, b)
    is201 = bottom == SEED201
    chk(is201 == (a % 4 == 3), 'complement rule', a, b, is201)
    # replay forwards from the 0-1 / 0-2-1 seed, complementing if needed
    if is201: chain = [(mm, comp(mm, ee)) for mm, ee in chain]
    chk(chain[-1] in (SEED01, SEED021), 'seed 01/021', a, b)
    chk(chain[-1] == (SEED01 if a % 2 == 0 else SEED021), 'seed parity', a, b)
    for i in range(len(chain) - 1, 0, -1):
        lo, hi = chain[i], chain[i - 1]
        chk(graceful(*hi) and is_tree(*hi), 'step graceful', a, b, i)
        # find the deleted pair: the leaves whose deletion gives lo (witness), then check D forward
        A = adj(hi[1]); leaves = sorted(x for x in A if len(A[x]) == 1)
        ok = False
        for p in range(len(leaves)):
            for q in range(p + 1, len(leaves)):
                X, Y = leaves[p], leaves[q]
                if Y in A[X]: continue
                if peel(hi[0], hi[1], X, Y) == lo and is_D_step_witness(lo[0], lo[1], hi[0], hi[1], X, Y): ok = True; break
            if ok: break
        chk(ok, 'step not D', a, b, i)
        if brute: chk(is_D_step_brute(lo[0], lo[1], hi[0], hi[1]), 'step brute', a, b, i)
    final = chain[0]
    Lab = L(a, b, b + 1)[:2]
    chk(final == (Lab if not is201 else (Lab[0], comp(*Lab))), 'final label', a, b)

def lemma7(a, b, brute=False):
    if b % 2 == 1:
        m, Es, A_, B, Cc, C = L(a, b, b)
        chk(graceful(m, Es) and is_tree(m, Es), 'L7i graceful', a, b)
        chk(spider_legs(m, Es) == tuple(sorted((a, b, b))), 'L7i shape', a, b)
        ta, tb = A_[-1], B[-1]
        chk(ta == C - (a + 1) // 2 and tb == (b + 1) // 2, 'L7i tips', a, b)
        X, Y = sorted((ta, tb)); r = peel(m, Es, X, Y)
        chk(r == L(a - 1, b - 1, b)[:2], 'L7i peel', a, b)
        chk(is_D_step_witness(r[0], r[1], m, Es, X, Y), 'L7i D', a, b)
        if brute: chk(is_D_step_brute(r[0], r[1], m, Es), 'L7i brute', a, b)
        # continue: L(a-1, b-1, b) -- Theorem B with b' = b-1 (b'=0 means Z(a), Section 3)
        if b - 1 >= 1: full_chain_B(a - 1, b - 1)
        else:
            chk(r == (a, path_edges(Z(a))), 'L7i b=1 is Z(a)', a)
            chk(peel_path_to_seed(*r)[-1] in SEEDS, 'L7i b=1 seed', a)
    else:
        m, Es, A_, B, Cc, C = L(a, b, b + 2)
        chk(graceful(m, Es) and is_tree(m, Es), 'L7ii graceful', a, b)
        chk(spider_legs(m, Es) == tuple(sorted((a, b, b + 2))), 'L7ii shape', a, b)
        ta, tc = A_[-1], Cc[-1]
        chk(ta == C - (a + 1) // 2 and tc == C + b // 2 + 1, 'L7ii tips', a, b)
        X, Y = sorted((ta, tc)); r = peel(m, Es, X, Y)
        chk(r == L(a - 1, b, b + 1)[:2], 'L7ii peel', a, b)
        chk(is_D_step_witness(r[0], r[1], m, Es, X, Y), 'L7ii D', a, b)
        if brute: chk(is_D_step_brute(r[0], r[1], m, Es), 'L7ii brute', a, b)

def corE(x, b):
    TE = path_edges(Z(x + 1)); t = x + 1
    m0, E0 = Tb(t, TE, 0)[:2]
    r = peel(m0, E0, 0, 1)
    chk(r == (x, comp(x, path_edges(Z(x)))), 'E T0 peel', x)
    chk(is_D_step_witness(r[0], r[1], m0, E0, 0, 1), 'E D', x)
    chk(peel_path_to_seed(*r)[-1] in SEEDS, 'E seed', x)
    theoremA_layer(t, TE, b, tag=('E', x))
    m, Es = Tb(t, TE, b)[:2]
    chk(spider_legs(m, Es) == tuple(sorted((1, x, b, b + 1))), 'E shape', x, b)

def corF(s, b):
    TE = E((i, s) for i in range(s)); t = s
    cur = Tb(t, TE, 0)[:2]
    while cur[0] >= 3:
        r = peel(cur[0], cur[1], 0, 1)
        k = r[0]
        chk(r == (k, E((i, k) for i in range(k))), 'F star', s)
        chk(is_D_step_witness(r[0], r[1], cur[0], cur[1], 0, 1), 'F D', s)
        cur = r
    chk(cur in SEEDS, 'F seed', s)
    theoremA_layer(t, TE, b, tag=('F', s))
    m, Es = Tb(t, TE, b)[:2]
    want = tuple(sorted([1] * s + [b, b + 1]))
    sh = spider_legs(m, Es)
    chk(sh == want or (s <= 1 and sh[0] == 'path'), 'F shape', s, b, sh)

def random_graceful_tree(m, rng):
    """random graceful tree on 0..m by randomized backtracking over lengths m..1."""
    lo = [None] * (m + 1); par = list(range(m + 1))
    order = list(range(m, 0, -1))
    def find(p, x):
        while p[x] != x: x = p[x]
        return x
    def rec(i, p):
        if i == len(order): return True
        d = order[i]; opts = list(range(0, m - d + 1)); rng.shuffle(opts)
        for l in opts:
            a, bb = find(p, l), find(p, l + d)
            if a == bb: continue
            q = p[:]; q[a] = bb; lo[d] = l
            if rec(i + 1, q): return True
        return False
    rec(0, par)
    return E((lo[d], lo[d] + d) for d in range(1, m + 1))

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    BR = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    check_lemma5(300); print('lemma5 done, fails', len(FAIL))
    for a in range(0, N + 1):
        for b in range(1, N + 1):
            full_chain_B(a, b, brute=(a <= BR and b <= BR))
            theoremA_layer(a, comp(a, path_edges(Z(a))) if a else frozenset(), min(b, 3), tag=('B', a))
    print('theorem B a,b<=%d done, fails' % N, len(FAIL))
    for a in range(1, N + 1):
        for b in range(1, N + 1): lemma7(a, b, brute=(a <= BR and b <= BR))
    print('lemma7 done, fails', len(FAIL))
    for x in range(1, N + 1):
        for b in range(1, N + 1): corE(x, b)
    print('corE done, fails', len(FAIL))
    for s in range(0, N + 1):
        for b in range(1, N + 1): corF(s, b)
    print('corF done, fails', len(FAIL))
    rng = random.Random(12345)
    for trial in range(400):
        t = rng.randint(0, 25); TE = random_graceful_tree(t, rng) if t else frozenset()
        assert graceful(t, TE) or t == 0
        theoremA_layer(t, TE, rng.randint(1, 20), brute=(trial < 60), tag=('rand', trial))
    print('random T layers done, fails', len(FAIL))
    for (a, b) in [(rng.randint(31, 150), rng.randint(31, 150)) for _ in range(6)] + [(200, 1), (1, 200), (151, 150), (0, 300)]:
        full_chain_B(a, b)
    print('big B done, fails', len(FAIL))
    print('TOTAL FAILS', len(FAIL))
