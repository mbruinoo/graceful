"""Referee checker: builds G(m,v) and T1(m) directly from the REPORT text (not famg/famt),
checks against the definition, compares with the code's legs, and tests G with every CP solution."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'explore', 'cpsum'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'explore', 'windowodd'))

def ok_block(m, k, legs):
    # legs: list of (outer, d, inner) as written; verify from definition
    if len(legs) != k: return 'count'
    labs = sorted([l[0] for l in legs] + [l[2] for l in legs])
    if labs != list(range(m+1, m+2*k+1)): return 'labels'
    ids = sorted([l[1] for l in legs] + [l[2] for l in legs])
    if ids != list(range(m+1, m+2*k+1)): return 'inner/d'
    for o, d, i in legs:
        if abs(i-o) != d: return 'd mismatch'
        if not d < i: return 'd<inner'
    return None

def frame_legs(m, t, beta, a, b, c):
    B = m+t; R = 3*t+6; mu = lambda r: R+1-r
    assert a+b+c == 2*t+7-m
    L = []
    for p, x in beta.items():
        L.append((B+p, x, B+p-x))                  # difference leg
        L.append((x, B+mu(p), x+B+mu(p)))          # sum leg
    for u, w in ((a, b), (b, c), (c, a)):
        L.append((B+u, B+w, 2*B+u+w))
    return L

def G(m, v, sig):
    t = 2*m+v; n = 2*m-v-4; beta = {}
    for i in range(v+2):
        beta[m+3+2*i] = m+1+i
        beta[5*m+3*v+4-2*i] = 3*m+v-i
    for i in range(1, n+1):
        beta[2*m+2*v+5+i] = 3*m-1-sig[i]
    assert len(beta) == t and sorted(beta.values()) == list(range(m+1, 3*m+v+1))
    return frame_legs(m, t, beta, 1, m+1, 2*m+2*v+5)

def T1(m):
    t = 3*m-2; beta = {}
    for i in range(m): beta[m+3+2*i] = m+1+i
    for i in range(1, m-1): beta[4*m+1+i] = 3*m-1-i
    for j in range(m//2):
        beta[8*m-2-4*j] = 4*m-3-2*j; beta[8*m-4-4*j] = 4*m-2-2*j
    assert len(beta) == t
    return frame_legs(m, t, beta, 1, m+2, 4*m)

def cp_all(h, s, limit=None):
    n = 2*h+1-s; c = n+1
    T = set(range(c-h, c+h+1)) - set(range(c-s+1, c+s, 2))
    out = []; sig = {}; used = set(); usedsum = set()
    def rec(i):
        if limit and len(out) >= limit: return
        if i > n: out.append(dict(sig)); return
        for y in range(1, n+1):
            if y in used or (i+y) not in T or (i+y) in usedsum: continue
            used.add(y); usedsum.add(i+y); sig[i] = y
            rec(i+1)
            used.discard(y); usedsum.discard(i+y)
    rec(1); return out

def norm(legs):  # to (inner, outer) multiset
    return sorted((i, o) for o, d, i in legs)

if __name__ == '__main__':
    from cpsum import solve
    from famg import G_legs
    from famt import T1_legs
    M = int(sys.argv[1]); bad = 0; cnt = 0; diff = 0
    for m in range(3, M+1):
        for v in range(0, m-2):
            sig = solve(m-1, v+3)
            L = G(m, v, sig); cnt += 1
            r = ok_block(m, 4*m+3+2*v, L)
            if r: bad += 1; print('G FAIL', m, v, r)
            if norm(L) != sorted(G_legs(m, v)): diff += 1
    print(f'G stored sigma: {cnt} blocks m<= {M}, fails {bad}, code mismatches {diff}')
    cnt = bad = diff = 0
    for m in range(2, M+1, 2):
        L = T1(m); cnt += 1
        r = ok_block(m, 6*m-1, L)
        if r: bad += 1; print('T1 FAIL', m, r)
        if norm(L) != sorted(T1_legs(m)): diff += 1
    print(f'T1: {cnt} blocks m<= {M}, fails {bad}, code mismatches {diff}')
    # all CP solutions for small m
    MA = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    tot = bad = 0
    for m in range(3, MA+1):
        for v in range(0, m-2):
            sols = cp_all(m-1, v+3, 20000)
            for s in sols:
                tot += 1
                if ok_block(m, 4*m+3+2*v, G(m, v, s)): bad += 1
            print(f'  m={m} v={v}: {len(sols)} CP solutions tried')
    print(f'G with every (up to 20000 per cell) CP solution, m<= {MA}: {tot} blocks, fails {bad}')
