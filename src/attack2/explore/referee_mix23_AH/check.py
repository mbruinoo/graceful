"""Independent referee check for mix23/REPORT.md (Rot3, the lift, c(m)).
Built only from the written formulas; nothing imported from mix23."""
import sys
from math import isqrt

def check_block(m, legs):
    """legs: list of label tuples (x1..xl), centre 0. Return (E,O) or raise."""
    labels = [x for L in legs for x in L]
    N = len(labels)
    assert sorted(labels) == list(range(m+1, m+N+1)), "labels"
    lens = []
    for L in legs:
        prev, ls = 0, []
        for x in L:
            ls.append(abs(prev-x)); prev = x
        assert all(ls[i] > ls[i+1] for i in range(len(ls)-1)), ("decr", L, ls)
        lens += ls
    assert sorted(lens) == list(range(m+1, m+N+1)), "lengths"
    E = sum(1 for L in legs if len(L) == 2)
    O = sum(1 for L in legs if len(L) == 3)
    assert E + O == len(legs)
    return E, O

def d(p, x):            # 2x mod p in [1,p]
    r = (2*x) % p
    return r if r else p

def cp_h0(h):           # n = 2h+1 rotation
    n = 2*h+1
    return [None] + [i+h+1 if i <= h else i-h for i in range(1, n+1)]

def cp_h1(h):           # n = 2h, from topblock3/REPORT.md tables
    pi = [None]*(2*h+1)
    if h % 2 == 0:
        p = h//2
        for i in range(1, 4*p+1):
            if i <= p: pi[i] = i+2*p
            elif i == p+1: pi[i] = p
            elif i <= 2*p+1: pi[i] = i+2*p-1
            elif i <= 3*p: pi[i] = i-2*p-1
            else: pi[i] = i-2*p
    else:
        p = (h-1)//2
        for i in range(1, 4*p+3):
            if i <= p: pi[i] = i+2*p+1
            elif i == p+1: pi[i] = p+1
            elif i <= 2*p+2: pi[i] = i+2*p
            elif i <= 3*p+2: pi[i] = i-2*p-2
            else: pi[i] = i-2*p-1
    return pi

def lemma_S(n):
    return cp_h0((n-1)//2) if n % 2 else cp_h1(n//2)

def check_lemmas(NMAX):
    for p in range(1, 2*NMAX, 2):
        dif = sorted(d(p, x)-x for x in range(1, p+1))
        assert sorted(d(p, x) for x in range(1, p+1)) == list(range(1, p+1))
        assert dif == list(range(-(p-1)//2, (p-1)//2+1))
    for n in range(1, NMAX+1):
        pi = lemma_S(n)
        assert sorted(pi[1:]) == list(range(1, n+1)), n
        S = sorted(i+pi[i] for i in range(1, n+1))
        assert len(set(S)) == n
        if n % 2 == 0:
            h = n//2
            assert set(S) == set(range(h+1, 3*h+2)) - {2*h+1}, n
            sm = n//2+1
        else:
            h = (n-1)//2
            assert S == list(range(h+2, 3*h+3)), n
            sm = (n+3)//2
        assert min(S) >= sm and max(S) <= 3*n//2+1, n

def rot3(m, n):
    p = 4*n-2*m-1; q = 2*m+1-2*n; mu = 4*n-3*m-1
    pi = lemma_S(n)
    V = [i+pi[i]+mu-n-1 for i in range(1, n+1)]
    assert all(1 <= v <= p for v in V)
    rho = lambda x: 5*n-p+d(p, x)
    rho3 = lambda x: 3*n+d(q, x-p)
    legs = [(rho(V[i-1]), V[i-1], 2*n+i) for i in range(1, n+1)]
    Vs = set(V)
    legs += [(rho(x), x) for x in range(1, p+1) if x not in Vs]
    legs += [(rho3(x), x) for x in range(p+1, 2*n+1)]
    return [tuple(m+r for r in L) for L in legs]   # to labels

def c_of(m):            # least k with 4k-2Y >= sqrt2 * Y, exact
    Y = 2*m+1
    k = 0
    while not (4*k-2*Y >= 0 and (4*k-2*Y)**2 >= 2*Y*Y): k += 1
    return k

def c_fast(m):
    Y = 2*m+1
    # X >= sqrt(2) Y, X = 4k-2Y  -> X >= ceil(sqrt(2Y^2))
    s = isqrt(2*Y*Y)
    if s*s < 2*Y*Y: s += 1
    return -(-(s+2*Y)//4)

def in_frame(m, legs):
    k = len(legs); O = sum(len(L) == 3 for L in legs); E = k-O
    R = E+2*O
    r = [tuple(x-m for x in L) for L in legs]
    if sorted(L[0] for L in r) != list(range(R+1, R+k+1)): return False
    if sorted(L[2] for L in r if len(L) == 3) != list(range(k+1, R+1)): return False
    return all(L[1] <= k-m for L in r if len(L) == 3)

def lift(mp, legs):
    """From block (labels) at offset mp in frame Phi, the written construction."""
    r = [tuple(x-mp for x in L) for L in legs]
    kp = len(r); Op = sum(len(L) == 3 for L in r); Rp = kp+Op
    m = 2*Rp+mp-1; p = 2*Rp-1; c = Rp+mp; k = kp+p+c; O = Op+c; R = k+O
    sig = {}; tip = {}
    for L in r:
        sig[L[1]] = L[0]+(R-Rp)
        if len(L) == 3: tip[L[1]] = L[2]+(R-Rp)
    for y in range(1, p+1): sig[kp+y] = R+k-p+d(p, y)
    for j in range(1, c+1): sig[kp+p+j] = R+kp+c+1-j
    a = kp-mp
    for i in range(1, c+1):
        assert a+i not in tip
        tip[a+i] = k+c+1-i
    assert sorted(sig) == list(range(1, k+1))
    out = [(sig[x], x, tip[x]) if x in tip else (sig[x], x) for x in range(1, k+1)]
    return m, [tuple(m+v for v in L) for L in out]

def main():
    MR = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    MBIG = int(sys.argv[2]) if len(sys.argv) > 2 else 200000
    check_lemmas(1000)
    print("Lemma R (odd p < 2000) and Lemma S (n <= 1000): ok")
    for m in range(0, 2001): assert c_of(m) == c_fast(m)
    # Rot3
    cnt = 0; exact = []; maxgap = 0
    for m in range(1, MR+1):
        for n in range(1, m+1):
            if 7*n < 6*m+3: continue
            legs = rot3(m, n)
            E, O = check_block(m, legs)
            assert (E, O) == (n, n)
            cnt += 1
        nmin = -(-(6*m+3)//7)
        if nmin <= m:
            assert 2*nmin <= 2*m
            g = 2*nmin - c_fast(m); maxgap = max(maxgap, g)
            assert g >= 0
            if g == 0: exact.append(m)
        else:
            assert m < 3
    print(f"Rot3: {cnt} blocks checked, 1<=m<={MR}, all n with 7n>=6m+3, n<=m")
    print(f"  2*nmin == c(m) at {len(exact)} offsets: {exact}; max gap {maxgap}")
    # coin bound with E=O=n equivalent to 7n>=6m+3
    for m in range(0, 400):
        for n in range(1, 400):
            cb = 2*m*(5*n-2*n) <= (2*n-1)*(5*n-2*n) + n*n
            assert cb == (7*n >= 6*m+3)
    print("Coin bound at E=O=n <=> 7n>=6m+3: ok (m<400, n<400)")
    for m in range(3, 100000): assert -(-(6*m+3)//7) <= m
    # Lift: four bases
    bases = [(0, [(3, 1, 2)]),
             (1, [(6, 2), (8, 3, 5), (7, 4)]),
             (2, [(9, 3), (12, 4), (10, 5, 8), (13, 6), (11, 7)]),
             (3, [(12, 4, 11), (15, 5, 10), (17, 6), (16, 7), (14, 8), (13, 9)])]
    for mp, legs in bases:
        E, O = check_block(mp, legs); assert in_frame(mp, legs)
        v0 = E-mp
        seq = []; m = mp; first = True
        while True:
            k = len(legs)
            seq.append((m, E, O, k, c_fast(m)))
            if not first or mp == 3:
                pass
            if m > MBIG: break
            m2, legs2 = lift(m, legs)
            E2, O2 = check_block(m2, legs2)
            assert in_frame(m2, legs2)
            assert E2-m2 == v0
            m, legs, E, O = m2, legs2, E2, O2
            first = False
        print(f"base m'={mp}: v0={v0}, orbit (m,E,O,k,c(m)):")
        for t in seq: print("   ", t, "k==c" if t[3] == t[4] else "")
    # induction rule on random frame-like triples: algebra identity
    import random
    for _ in range(20000):
        mp = random.randint(0, 10**6); Ep = mp+random.randint(0, 5); Op = random.randint(1, 10**6)
        kp = Ep+Op; Rp = Ep+2*Op
        X = 4*kp-4*mp-2; Y = 2*mp+1; v = Ep-mp; D = X*X-2*Y*Y
        m = 2*Rp+mp-1; E = Ep+2*Rp-1; O = Op+Rp+mp; k = E+O
        X2 = 4*k-4*m-2; Y2 = 2*m+1; D2 = X2*X2-2*Y2*Y2
        assert X2 == 3*X+4*Y-4*v and Y2 == 2*X+3*Y-4*v
        assert D2 == D+4*v*(2*X+4*Y)-16*v*v
        assert D2-8*X2+16 == (D-8*X+16)+(v-2)*(8*X+16*Y-16*v)
    print("lift on (X,Y,D): identities ok on 20000 random triples")
    # k=c(m) <=> D<8X-16 for X>=4: check on all (m,k) with k>=c(m)
    bad = []
    for m in range(0, 3000):
        cm = c_fast(m)
        for k in range(cm, cm+4):
            X = 4*k-4*m-2; Y = 2*m+1; D = X*X-2*Y*Y
            if (k == cm) != (D < 8*X-16): bad.append((m, k, X))
    print("equivalence failures (m,k,X):", bad)

main()
