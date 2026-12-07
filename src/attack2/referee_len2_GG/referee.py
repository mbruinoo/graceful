#!/usr/bin/env python3
"""Independent referee check of src/rules/len2/REPORT.txt (spiders with k legs of length 2).

Written from the REPORT text only (does not import rule.py).

  referee.py sym              n-free proof check of every cap by generating functions (see below)
  referee.py caps NMAX        every cap_c(n), n <= NMAX, checked as a stand-alone graph from its definition
  referee.py rule KMAX        the rule for every k <= KMAX, dealt m..1 from the definition of a deal
  referee.py spot k1 k2 ...   the rule at single large k

Symbolic check.  For n >= n0(c) every cap is a finite union of 'families': single points a*n+b, and
arithmetic progressions {start + t*step : 0 <= t < L} with start and L affine in n and step 1 or 2.
Let D = multiset of edge endpoints (vertex counted once per edge end), Lab = multiset of edge labels,
Lset = the target label set.  The single multiset identity  D + 2*Lab = 2*Lset  says exactly: every
label in Lset is either a vertex of degree 2 and no edge label, or an edge label used once and no vertex,
and nothing outside Lset is used.  With X = x^n, the generating function of a progression is
x^start (1 - x^(step*L)) / (1 - x^step), valid whenever L >= 0.  Multiplying the identity by (1 - x^2)
turns every family into a few monomials X^a x^b, so the identity is an equality of Laurent polynomials in
two variables; if it holds there it holds for every n with all L >= 0.
"""
import sys

# ------------------------------------------------------------------ data transcribed from REPORT.txt
CAPS = {
 3: dict(beta=0, g=1, J0=0, J1=0, small=[], cross=[(1,2)], bottom=[], top=[]),
 6: dict(beta=0, g=3, J0=1, J1=2, small=[(1,3)], cross=[(1,5)], bottom=[(1,2),(1,4)], top=[(1,1),(2,2),(2,3),(1,5)]),
 9: dict(beta=-1, g=7, J0=5, J1=5, small=[(1,4),(1,6)], cross=[(3,6)],
         bottom=[(1,3),(1,4),(4,2),(5,2),(3,5),(2,7),(2,8),(3,9),(4,10),(5,11)],
         top=[(1,-2),(1,0),(4,-1),(2,3),(5,1),(5,2),(4,4),(3,6),(2,8),(3,8)]),
 2: dict(beta=0, g=1, J0=0, J1=1, small=[], cross=[], bottom=[], top=[(1,1)]),
 5: dict(beta=0, g=3, J0=1, J1=2, small=[(1,3)], cross=[], bottom=[(1,2),(1,4)], top=[(1,1),(2,2),(2,3)]),
 8: dict(beta=-2, g=7, J0=5, J1=5, small=[(1,3)], cross=[(3,5)],
         bottom=[(2,2),(3,2),(5,1),(1,6),(1,7),(4,5),(3,8),(4,9),(5,10)],
         top=[(1,-3),(1,-1),(4,-2),(2,2),(5,0),(5,1),(4,3),(3,5),(2,7),(3,7)]),
}
# difference edge (o*, x*) as affine (a,b) pairs meaning a*n+b, from the REPORT text
DIFF = {2: ((4,3),(1,1)), 5: ((4,6),(1,1)), 8: ((3,10),(1,4))}
STORED = {
 (6,0):"5+7 3+8 2+8 2+7 1+5 1+3",
 (9,0):"8+10 6+11 6+10 4+11 2+12 1+12 1+8 3+4 2+3",
 (9,3):"11+25 13+22 10+24 11+22 7+25 10+21 6+24 9+20 7+21 8+19 6+20 4+19 5+13 5+9 4+8",
 (9,6):"18+36 17+35 17+36 18+33 15+35 14+34 13+33 12+32 11+31 10+30 15+34 19+28 14+31 11+32 12+29 9+30 8+29 10+28 7+9 7+13 8+19",
 (5,0):"5+5 3+6 4+4 1+6 3-1",
 (8,0):"8+8 5+10 5+9 4+9 6+6 1+10 3+4 3-1",
 (8,3):"17+17 13+20 11+21 7+24 8+22 7+22 4+24 6+21 6+20 12+13 11+12 9+10 8+10 9-4",
 (8,6):"26+26 19+32 19+31 18+31 12+36 11+36 9+37 11+34 7+37 9+34 10+32 13+28 13+27 12+27 10+28 17+18 16+17 14+16 14+15 15-7",
}

def h3(c): return (c+1)//3

def n0(c):
    D = CAPS[c]; return D['g']+D['J0']+D['J1']-h3(c)

def general_cap(c, n):
    """edges (u, w, sign): sign +1 -> label u+w, sign -1 -> label u-w (u = o*, w = x*)"""
    D = CAPS[c]; h = n+h3(c); b, g, J0, J1 = D['beta'], D['g'], D['J0'], D['J1']
    lo = lambda v: n+v
    hi = lambda j: 3*n+c+j
    E = [(lo(a), lo(bb), 1) for a, bb in D['small']]
    E += [(lo(p), 2*n+q, 1) for p, q in D['cross']]
    E += [(hi(j), lo(v), 1) for j, v in D['bottom']]
    E += [(hi(h-J1+jp), lo(n+vp), 1) for jp, vp in D['top']]
    for j in range(J0+1, h-J1+1):
        E += [(hi(j), lo(j+b), 1), (hi(j), lo(j+b+g), 1)]
    if c in DIFF:
        (a1, b1), (a2, b2) = DIFF[c]
        E.append((a1*n+b1, a2*n+b2, -1))
    return E

def cap(c, n):
    if (c, n) in STORED:
        E = []
        for t in STORED[(c, n)].split():
            if '+' in t: u, w = map(int, t.split('+')); E.append((u, w, 1))
            else: u, w = map(int, t.split('-')); E.append((u, w, -1))
        return E
    return general_cap(c, n)

def check_cap(c, E, n):
    """stand-alone check from the definitions"""
    L = set(range(n+1, 2*n+c)) | set(range(3*n+c, 6*n+2*c+1))
    deg = {}; labs = []
    for u, w, s in E:
        deg[u] = deg.get(u, 0)+1; deg[w] = deg.get(w, 0)+1
        labs.append(u+w if s == 1 else u-w)
        if s == -1 and not (u-w > w > 0): return "diff edge order"
    if any(d != 2 for d in deg.values()): return "degree"
    if len(set(labs)) != len(labs): return "repeated label"
    if set(labs) & set(deg): return "label = vertex"
    if set(labs) | set(deg) != L: return "label set"
    if sum(1 for e in E if e[2] == -1) != (1 if c % 3 == 2 else 0): return "diff count"
    if c % 3 == 0:
        T = 3*n+c
        if any((u > T)+(w > T) != (u+w > T) for u, w, s in E): return "split"
    return None

# ------------------------------------------------------------------ symbolic (generating function) check
def sym_check(c):
    D = CAPS[c]; H3 = h3(c); b, g, J0, J1 = D['beta'], D['g'], D['J0'], D['J1']
    poly = {}
    def add(key, coef):
        poly[key] = poly.get(key, 0)+coef
        if poly[key] == 0: del poly[key]
    def point(p, mult):            # p = (a,b) : x^(a n + b) * (1 - x^2)
        add(p, mult); add((p[0], p[1]+2), -mult)
    lengths = []
    def prog(start, step, Lf, mult):   # start=(a,b), Lf=(la,lb) length a n + b
        lengths.append(Lf)
        end = (start[0]+step*Lf[0], start[1]+step*Lf[1])
        if step == 2:
            add(start, mult); add(end, -mult)
        else:                          # (x^s - x^e)(1+x)
            for sh in (0, 1):
                add((start[0], start[1]+sh), mult); add((end[0], end[1]+sh), -mult)
    lo = lambda v: (1, v)               # n+v, v constant
    lo2 = lambda vp: (2, vp)            # 2n+v'
    hi = lambda j: (3, c+j)             # 3n+c+j, j constant
    hiT = lambda jp: (4, c+H3-J1+jp)    # 3n+c+(n+h3-J1+j')
    S = lambda p, q: (p[0]+q[0], p[1]+q[1])
    # endpoints (weight 1) and labels (weight 2)
    for a, bb in D['small']:
        point(lo(a), 1); point(lo(bb), 1); point(S(lo(a), lo(bb)), 2)
    for p, q in D['cross']:
        point(lo(p), 1); point(lo2(q), 1); point(S(lo(p), lo2(q)), 2)
    for j, v in D['bottom']:
        point(hi(j), 1); point(lo(v), 1); point(S(hi(j), lo(v)), 2)
    for jp, vp in D['top']:
        point(hiT(jp), 1); point(lo2(vp), 1); point(S(hiT(jp), lo2(vp)), 2)
    if c in DIFF:
        o, x = DIFF[c]
        point(o, 1); point(x, 1); point((o[0]-x[0], o[1]-x[1]), 2)
    # backbone: j = J0+1 .. n+h3-J1, length Lb = n + h3-J1-J0
    Lb = (1, H3-J1-J0)
    for off in (b, b+g):
        prog(hi(J0+1), 1, Lb, 1)                       # high endpoint
        prog((1, J0+1+off), 1, Lb, 1)                  # low endpoint n+j+off
        prog((4, c+2*(J0+1)+off), 2, Lb, 2)            # label 4n+c+2j+off
    # target: 2*([n+1, 2n+c-1] u [3n+c, 6n+2c])
    prog((1, 1), 1, (1, c-1), -2)
    prog((3, c), 1, (3, c+1), -2)
    # every progression length >= 0 for n >= n0: affine with slope >= 0, so check at n0
    N0 = n0(c)
    lens_ok = all(la >= 0 and la*N0+lb >= 0 for la, lb in lengths)
    return poly == {}, lens_ok, N0, poly

# ------------------------------------------------------------------ the rule and the deal check
DD = lambda c: c-1
def build(k):
    if k == 0: return []
    if k % 3 == 1:
        T = k-1
        return [(u+(u > T), w+(w > T), s) for u, w, s in build(k-1)]+[(k, k, 1)]
    c = {3: 3, 6: 6, 0: 9, 2: 2, 5: 5, 8: 8}[k % 9]
    n = (k-c)//3; d = n+DD(c)
    return [(u+d*(u > n), w+d*(w > n), s) for u, w, s in build(n)]+cap(c, n)

def deal(E):
    """orient each component cycle, diff edge u->w; return legs as lists of (number, +1/-1)"""
    adj = {}
    for i, (u, w, s) in enumerate(E):
        adj.setdefault(u, []).append(i); adj.setdefault(w, []).append(i)
    used = [False]*len(E); legs = []
    def walk(start, e):
        cur = start
        while True:
            used[e] = True; u, w, s = E[e]
            nxt = w if cur == u else u
            if s == 1: legs.append([(cur+nxt, 1), (nxt, -1)])
            else:
                assert cur == u; legs.append([(u-w, 1), (w, 1)])
            cur = nxt
            if cur == start: return
            rest = [i for i in adj[cur] if not used[i]]
            e = rest[0]
    for i, (u, w, s) in enumerate(E):
        if s == -1 and not used[i]: walk(u, i)
    for i, (u, w, s) in enumerate(E):
        if not used[i]: walk(u, i)
    return legs

def check_deal_def(k, legs):
    """deal numbers m, m-1, ..., 1 one at a time; each number to a leg, legs take decreasing numbers,
    tip moves up or down by the number, every vertex label distinct in 0..m."""
    m = 2*k
    assert len(legs) == k
    owner = {}
    for i, l in enumerate(legs):
        assert len(l) == 2
        for p, (w, s) in enumerate(l):
            assert w not in owner; owner[w] = (i, p, s)
    assert sorted(owner) == list(range(1, m+1))
    pos = [0]*k; got = [0]*k; seen = {0}; ups = 0
    for w in range(m, 0, -1):
        i, p, s = owner[w]
        assert p == got[i]
        if p == 0: assert s == 1
        elif s == 1: ups += 1
        pos[i] += s*w
        assert 1 <= pos[i] <= m and pos[i] not in seen
        seen.add(pos[i]); got[i] += 1
    assert len(seen) == m+1
    return ups

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "sym":
        for c in (3, 6, 9, 2, 5, 8):
            ok, lok, N0, poly = sym_check(c)
            print("cap_%d: n0=%d  identity D+2Lab=2L holds symbolically: %s  all lengths>=0 for n>=n0: %s %s"
                  % (c, N0, ok, lok, "" if ok else poly))
    elif mode == "caps":
        NMAX = int(sys.argv[2])
        for c in (3, 6, 9, 2, 5, 8):
            gen_fail = [n for n in range(0, NMAX+1) if check_cap(c, general_cap(c, n), n)]
            used = [n for n in range(0, NMAX+1, 3)]
            rule_fail = [n for n in used if check_cap(c, cap(c, n), n)]
            print("cap_%d: general pattern fails for n in %s (all others <= %d pass); n0=%d; caps used by rule (n=0 mod 3, stored where stored) failing: %s"
                  % (c, gen_fail, NMAX, n0(c), rule_fail))
    elif mode == "rule":
        KMAX = int(sys.argv[2])
        for k in range(1, KMAX+1):
            E = build(k); assert len(E) == k
            ups = check_deal_def(k, deal(E))
            assert ups == (1 if k % 3 == 2 else 0), k
        print("rule: every k = 1..%d gives a valid deal (checked by dealing m..1)" % KMAX)
    elif mode == "spot":
        sys.setrecursionlimit(10000)
        for k in map(int, sys.argv[2:]):
            ups = check_deal_def(k, deal(build(k)))
            print("k=%d valid, legs going up twice: %d" % (k, ups))
