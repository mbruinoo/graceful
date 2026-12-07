#!/usr/bin/env python3
"""Independent checker (referee AY) for Theorem PW and Theorem LB of
src/attack2/explore/hairs45/REPORT.md.  Rebuilt only from the formulas in REPORT.md.
Usage: python3 -B check_AY.py [MMAX=300]
"""
import sys, re, ast
sys.dont_write_bytecode = True

# ---------- Theorem PW, tables as stated: list of (lo(a), hi(a), d(a)) with affine (p,q) = p*a+q
def A(p, q): return (p, q)
def ev(f, a): return f[0]*a + f[1]

# rows: (lo, hi, d) each affine (coef_a, const)
TAB = {
 3: [((0,1),(2,2),(6,5)), ((2,3),(3,2),(2,2)), ((3,3),(4,3),(-2,-1)),
     ((4,5),(5,5),(-4,-4)), ((5,6),(6,6),(0,-1)), ((6,7),(8,7),(-4,-4))],
 0: [((0,1),(2,-2),(6,3)), ((2,-1),(2,-1),(4,2)), ((2,0),(4,-2),(0,2)),
     ((4,-1),(4,0),(2,3)), ((4,2),(5,2),(-4,-1)), ((5,3),(6,2),(0,-2)),
     ((6,3),(7,1),(-2,-1)), ((7,2),(8,1),(-6,0))],
 1: [((0,1),(1,0),(4,2)), ((1,1),(1,1),(4,2)), ((1,2),(2,1),(2,-1)),
     ((2,2),(2,2),(6,1)), ((2,3),(4,1),(4,0)), ((4,3),(4,3),(4,-1)),
     ((4,4),(5,2),(-2,-2)), ((5,3),(6,1),(0,1)), ((6,2),(8,2),(-6,-1)),
     ((8,3),(8,3),(-4,-2))],
 2: [((0,1),(1,0),(4,3)), ((1,1),(2,0),(2,2)), ((2,1),(4,2),(4,3)),
     ((4,4),(5,4),(-2,-4)), ((5,5),(6,3),(0,0)), ((6,4),(7,3),(-6,-3)),
     ((7,4),(7,4),(-2,0)), ((7,5),(7,6),(-4,-4)), ((7,7),(8,5),(-6,-6))],
}

def sigma(m):
    a, res = divmod(m, 4)
    sg = {}
    for lo, hi, d in TAB[res]:
        lo, hi, d = ev(lo,a), ev(hi,a), ev(d,a)
        assert lo <= hi + 1, ("negative run", m, lo, hi)
        for r in range(lo, hi+1):
            assert r not in sg, ("overlap", m, r)
            sg[r] = 2*m + 2 - (r + d)
    return sg

def check_pw(m):
    sg = sigma(m)
    R = [r for r in range(1, 2*m+2) if r != m+1]
    assert sorted(sg) == R, ("domain", m)
    assert sorted(sg.values()) == R, ("not a permutation of R_m", m)
    assert sorted(r - sg[r] for r in R) == [x for x in range(-m, m+1) if x], ("jumps", m)
    return sg

# ---------- symbolic chains (affine in a, valid for all a >= a0)
def sym_check(res, a0):
    rows = TAB[res]
    # nonempty for all a>=a0: hi-lo+1 >= 1  (affine: value at a0 >=1 and slope>=0)
    for lo, hi, d in rows:
        s = (hi[0]-lo[0], hi[1]-lo[1]+1)
        assert s[0] >= 0 and ev(s, a0) >= 1, ("empty run for a>=a0", res, lo, hi)
    def ge(f, g):   # f>=g for all a>=a0
        p, q = f[0]-g[0], f[1]-g[1]
        return p >= 0 and ev((p,q), a0) >= 0
    def add(f, g): return (f[0]+g[0], f[1]+g[1])
    def eq(f, g): return f == g
    m = (4, res); two_m2 = (8, 2*res+2)
    # domain chain: sorted by lo, consecutive, covering [1,m] and [m+2,2m+1]
    # simple generic "tile" check: intervals (lo,hi) of step s; verify union == [start,end] step s
    def tile(ivs, step, start, end):
        iv = sorted(ivs, key=lambda t: ev(t[0], a0))
        for x, y in zip(iv, iv[1:]):
            assert ge(y[0], add(x[1], (0, step))), ("overlap/order", ivs)
        cur = start
        for lo, hi in iv:
            assert eq(lo, cur), ("gap", lo, cur)
            cur = add(hi, (0, step))
        assert eq(cur, add(end, (0, step))), ("end", cur, end)
    # parity of runs: lo-sums have parity of d (a-coeffs of d even, 2r always even)
    tau_runs = []   # (img_lo, img_hi) with step 1 ; domain (lo,hi)
    dom, img, sums = [], [], {0: [], 1: []}
    for lo, hi, d in rows:
        assert d[0] % 2 == 0
        dom.append((lo, hi)); img.append((add(lo, d), add(hi, d)))
        sums[d[1] % 2].append((add(add(lo, lo), d), add(add(hi, hi), d)))
    mm = (4, res)
    # domain / image = [1,m] u [m+2,2m+1]: split at m
    for name, ivs in (("dom", dom), ("img", img)):
        lowpart = [t for t in ivs if ge(add(mm,(0,0)), t[1])]
        hipart = [t for t in ivs if not ge(add(mm,(0,0)), t[1])]
        tile(lowpart, 1, (0,1), mm)
        tile(hipart, 1, add(mm,(0,2)), add((8,2*res),(0,1)))
    # sums: targets [m+2,3m+2] minus {2m+2}
    lo_t = add(mm,(0,2)); hi_t = add((12,3*res),(0,2)); hole = add((8,2*res),(0,2))
    # parity of lo_t is res%2 (m=4a+res)
    par_lo = (res + 2) % 2
    # odd/even classes
    for par in (0, 1):
        first = lo_t if lo_t[1] % 2 == par else add(lo_t, (0,1))
        last = hi_t if hi_t[1] % 2 == par else add(hi_t, (0,-1))
        ivs = sums[par]
        if par == 0:   # even class contains hole 2m+2
            below = [t for t in ivs if ge(add(hole,(0,-2)), t[1])]
            above = [t for t in ivs if not ge(add(hole,(0,-2)), t[1])]
            tile(below, 2, first, add(hole,(0,-2)))
            tile(above, 2, add(hole,(0,2)), last)
        else:
            tile(ivs, 2, first, last)
    return True

# ---------- Theorem LB
def build(m, L, s):
    k = 2*m + 1 + s
    a0 = {(1,4):1,(1,5):1,(2,4):3,(2,5):2}[(s, L)]
    base = check_pw(m)
    R = [a0 + r - 1 for r in sorted(base)]
    sg = {a0 + r - 1: a0 + base[r] - 1 for r in base}
    assert sorted(R) == [r for r in range(a0, a0+2*m+1) if r != a0+m]
    Bl = lambda b, r: m + (b-1)*k + r
    legs = []
    for r in R:
        t = sg[r]
        if L == 4: legs.append([Bl(4,r), Bl(1,t), Bl(3,r), Bl(2,t)])
        else: legs.append([Bl(5,r), Bl(1,t), Bl(4,r), Bl(2,t), Bl(3,r)])
    c = m + 1; e = k; p = m + 3 if (s, L) == (2, 4) else m + 2
    if (s, L) == (1, 4):
        legs += [[Bl(4,c),Bl(1,c),Bl(3,e),Bl(1,e)], [Bl(4,e),Bl(3,c),Bl(2,c),Bl(2,e)]]
    elif (s, L) == (1, 5):
        legs += [[Bl(5,e),Bl(3,e),Bl(2,c),Bl(3,c),Bl(2,e)], [Bl(5,c),Bl(1,c),Bl(4,e),Bl(1,e),Bl(4,c)]]
    elif (s, L) == (2, 4):
        legs += [[Bl(4,p),Bl(3,1),Bl(1,p),Bl(2,1)], [Bl(4,2),Bl(2,2),Bl(3,2),Bl(2,p)],
                 [Bl(4,1),Bl(1,1),Bl(3,p),Bl(1,2)]]
    else:
        legs += [[Bl(5,k),Bl(2,p),Bl(4,k),Bl(3,p),Bl(3,1)], [Bl(5,p),Bl(1,k),Bl(4,p),Bl(2,k),Bl(3,k)],
                 [Bl(5,1),Bl(1,1),Bl(4,1),Bl(2,1),Bl(1,p)]]
    return legs

def is_top_block(legs, m, k, L):
    """From the definition: k legs hung at 0, each with L edges; labels exactly m+1..m+N, lengths
    exactly m+1..m+N (N=kL), lengths strictly decreasing outward along every leg."""
    N = k * L
    if len(legs) != k or any(len(g) != L for g in legs): return "shape"
    labs = [x for g in legs for x in g]
    if sorted(labs) != list(range(m+1, m+N+1)): return "labels"
    lens = []
    for g in legs:
        prev = 0; ls = []
        for x in g:
            ls.append(abs(x - prev)); prev = x
        if any(u <= v for u, v in zip(ls, ls[1:])): return "not decreasing"
        lens += ls
    if sorted(lens) != list(range(m+1, m+N+1)): return "lengths"
    return None

def main():
    MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    for m in range(3, MMAX+1): check_pw(m)
    print("PW numeric ok: 3 <= m <=", MMAX)
    # symbolic: smallest a0 such that all runs nonempty, per residue
    for res in range(4):
        a0 = next(a for a in range(0, 10) if all(hi[0]*a+hi[1] >= lo[0]*a+lo[1] for lo,hi,d in TAB[res]))
        # require also affine growth nonneg
        sym_check(res, max(a0, 0 if res==3 else 1))
        print("PW symbolic chains ok: res", res, "for all a >=", max(a0, 0 if res==3 else 1),
              "i.e. m >=", 4*max(a0, 0 if res==3 else 1)+res if max(a0,0 if res==3 else 1)>0 or res>=3 else 4*max(a0,1)+res)
    cnt = 0
    for m in range(3, MMAX+1):
        for L in (4, 5):
            for s in (1, 2):
                k = 2*m+1+s
                err = is_top_block(build(m, L, s), m, k, L)
                assert err is None, (m, L, s, err)
                cnt += 1
    print("LB explicit blocks verified from definition:", cnt, "(3<=m<=%d, L=4,5, k=2m+2,2m+3)" % MMAX)
    # also m=0: gadget alone; stored certificates for m<=2
    d = "/home/user/graceful/src/attack2/explore/hairs45/"
    seen = set()
    for L, fn in ((4, "scan_L4.out"), (5, "scan_L5.out")):
        for line in open(d + fn):
            mt = re.match(r"L=(\d+) m=(\d+) k=(\d+) SAT (.*)", line)
            if not mt: continue
            LL, mm, kk = map(int, mt.groups()[:3])
            if mm <= 2 and kk in (2*mm+2, 2*mm+3):
                legs = ast.literal_eval(mt.group(4))
                err = is_top_block(legs, mm, kk, LL)
                assert err is None, (LL, mm, kk, err)
                seen.add((LL, mm, kk))
    need = {(L, m, 2*m+1+s) for L in (4,5) for m in range(3) for s in (1,2)}
    print("stored certificates verified:", sorted(seen), "missing:", sorted(need - seen))
    # additionally: stacking-validity, all k from stored scans (any m) re-verified
    tot = 0
    for L, fn in ((4, "scan_L4.out"), (5, "scan_L5.out")):
        for line in open(d + fn):
            mt = re.match(r"L=(\d+) m=(\d+) k=(\d+) SAT (.*)", line)
            if mt:
                LL, mm, kk = map(int, mt.groups()[:3])
                assert is_top_block(ast.literal_eval(mt.group(4)), mm, kk, LL) is None
                tot += 1
    print("all SAT lines in scan_L4/L5 re-verified:", tot)
main()
