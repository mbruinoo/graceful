# typefit.py -- does the block "type" of a solution of P(k) extend to an affine family in k?
# Unknowns per block b: h0, n, c (hubs [h0, h0+n-1], leaf = c - h).  Equations: in each hub segment, leaf
# segment and length segment (per parity) the blocks tile it in the order seen in the instance.  Right-hand
# sides are affine in k.  If both the k-part and the constant part lie in the column space, the type extends:
# u(k) = u* + a (k - k*) with A a = alpha.  Valid at k iff all u integral and all n >= 1.
import sys
from fractions import Fraction as Fr
sys.path.insert(0, '../a4even'); import resP

def segs(k):
    # (lo, hi) as affine pairs (a, b) meaning a*k + b
    if k % 2 == 0:
        H = [((1, 1), (2, -2)), ((2, 1), (2, 1)), ((2, 1), (2, 1)), ((2, 3), (3, 0))]
        Lo = [((0, 1), (0, 1)), ((0, 5), (2, -3))]
    else:
        H = [((1, 1), (2, -1)), ((2, 1), (2, 1)), ((2, 1), (2, 1)), ((2, 3), (2, 3)), ((2, 5), (3, 0))]
        Lo = [((0, 2), (2, -2))]   # placeholder, odd lengths for k odd handled below
    F = [((0, 1), (1, -1)), ((3, 1), (3, 1)), ((3, 3), (4, 0))]
    if k % 2 == 0:
        Le = [((0, 2), (2, 0))]
    else:
        # k odd: lengths [2, 2k] minus 2k-1: odd 3..2k-3, even 2..2k
        Lo = [((0, 3), (2, -3))]; Le = [((0, 2), (2, 0))]
    return H, F, Lo, Le

def blocks(P):
    P = sorted(P); out = []; i = 0
    while i < len(P):
        j = i
        while j+1 < len(P) and P[j+1] == (P[j][0]+1, P[j][1]-1): j += 1
        out.append(P[i:j+1]); i = j+1
    return out

def fit(k, P):
    bl = blocks(P); nb = len(bl); nv = 3*nb
    ustar = []
    for b in bl: ustar += [b[0][0], len(b), b[0][0] + b[0][1]]
    def v(**kw):
        r = [0]*nv
        for key, val in kw.items(): pass
        return r
    # linear forms: list of (coef vector, const)
    def form(terms, const=0):
        r = [0]*nv
        for idx, cf in terms: r[idx] += cf
        return (r, const)
    items = []   # per block: dict of forms
    for i, b in enumerate(bl):
        h0, n, c = 3*i, 3*i+1, 3*i+2
        up = b[0][1] > b[0][0]
        d = dict(hlo=form([(h0, 1)]), hhi=form([(h0, 1), (n, 1)], -1),
                 flo=form([(c, 1), (h0, -1), (n, -1)], 1), fhi=form([(c, 1), (h0, -1)]))
        if up: d.update(llo=form([(c, 1), (h0, -2), (n, -2)], 2), lhi=form([(c, 1), (h0, -2)]))
        else: d.update(llo=form([(h0, 2), (c, -1)]), lhi=form([(h0, 2), (n, 2), (c, -1)], -2))
        d['par'] = (abs(b[0][1]-b[0][0])) % 2
        d['hv'] = (b[0][0], b[-1][0]); d['fv'] = (b[-1][1], b[0][1])
        L = sorted(abs(h-f) for h, f in b); d['lv'] = (L[0], L[-1])
        items.append(d)
    eqs = []   # (coef vector, (ak, b))  meaning form = ak*k + b
    def ev(ab): return ab[0]*k + ab[1]
    def tile(seglist, key_lo, key_hi, val, members_of):
        for si, (lo, hi) in enumerate(seglist):
            mem = members_of(si, lo, hi)
            if not mem: return False
            mem.sort(key=lambda i: items[i][val][0])
            r, c0 = items[mem[0]][key_lo]; eqs.append((r, (lo[0], lo[1]-c0)))
            r, c0 = items[mem[-1]][key_hi]; eqs.append((r, (hi[0], hi[1]-c0)))
            for a, b in zip(mem, mem[1:]):
                ra, ca = items[a][key_hi]; rb, cb = items[b][key_lo]
                step = 1 if key_lo != 'llo' else 2
                eqs.append(([x-y for x, y in zip(rb, ra)], (0, step - cb + ca)))
        return True
    H, F, Lo, Le = segs(k)
    # hubs: D segment(s) used twice in seglist; assign blocks to segments greedily
    used = set()
    def hub_members(si, lo, hi):
        lo_v, hi_v = ev(lo), ev(hi)
        if lo_v == hi_v and (lo, hi) == ((2, 1), (2, 1)):
            for i, d in enumerate(items):
                if i not in used and d['hv'] == (lo_v, lo_v): used.add(i); return [i]
            return []
        m = [i for i, d in enumerate(items) if lo_v <= d['hv'][0] and d['hv'][1] <= hi_v and i not in used]
        used.update(m); return m
    if not tile(H, 'hlo', 'hhi', 'hv', hub_members): return None
    def leaf_members(si, lo, hi):
        return [i for i, d in enumerate(items) if ev(lo) <= d['fv'][0] and d['fv'][1] <= ev(hi)]
    if not tile(F, 'flo', 'fhi', 'fv', leaf_members): return None
    def len_members(par):
        def f(si, lo, hi): return [i for i, d in enumerate(items) if d['par'] == par and ev(lo) <= d['lv'][0] and d['lv'][1] <= ev(hi)]
        return f
    if not tile(Lo, 'llo', 'lhi', 'lv', len_members(1)): return None
    if not tile(Le, 'llo', 'lhi', 'lv', len_members(0)): return None
    # sanity at instance
    for r, (a, b0) in eqs:
        assert sum(x*y for x, y in zip(r, ustar)) == a*k + b0, (r, a, b0)
    A = [[Fr(x) for x in r] for r, _ in eqs]; al = [Fr(a) for _, (a, b) in eqs]
    a = solve_any(A, al)
    if a is None: return ('overdetermined', bl)
    return ('family', bl, ustar, a)

def solve_any(A, y):
    # Gaussian elimination; returns some solution of A x = y or None
    m = len(A); n = len(A[0]); M = [row[:] + [y[i]] for i, row in enumerate(A)]
    piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, m) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        inv = 1 / M[r][c]; M[r] = [x*inv for x in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [x - f*z for x, z in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == m: break
    for i in range(r, m):
        if M[i][n] != 0: return None
    x = [Fr(0)]*n
    for i, c in enumerate(piv): x[c] = M[i][n]
    return x
