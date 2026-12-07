# Independent referee program for mix23 (written from the REPORT's prose, not its code).
import sys, math

def check_block(m, legs):
    """legs: list of label lists [x1,x2,...] (centre is 0). Definition check."""
    N = sum(len(l) for l in legs)
    labels = [x for l in legs for x in l]
    if sorted(labels) != list(range(m+1, m+N+1)): return "labels"
    lens = []
    for l in legs:
        prev = 0; pl = None
        for x in l:
            d = abs(x-prev)
            if pl is not None and not d < pl: return "decreasing"
            pl = d; lens.append(d); prev = x
    if sorted(lens) != list(range(m+1, m+N+1)): return "lengths"
    return None

# ---------- Lemma S: permutation with distinct sums in [s-, s+]
def cp1_even(h):
    """n = 2h, sums [h+1,3h+1] minus {2h+1}; tables of topblock3/REPORT.md (s=1)."""
    n = 2*h; sig = {}
    if h % 2 == 0:
        p = h//2
        for i in range(1, p+1): sig[i] = i+2*p
        sig[p+1] = p
        for i in range(p+2, 2*p+2): sig[i] = i+2*p-1
        for i in range(2*p+2, 3*p+1): sig[i] = i-2*p-1
        for i in range(3*p+1, 4*p+1): sig[i] = i-2*p
    else:
        p = (h-1)//2
        for i in range(1, p+1): sig[i] = i+2*p+1
        sig[p+1] = p+1
        for i in range(p+2, 2*p+3): sig[i] = i+2*p
        for i in range(2*p+3, 3*p+3): sig[i] = i-2*p-2
        for i in range(3*p+3, 4*p+3): sig[i] = i-2*p-1
    return [sig[i] for i in range(1, n+1)]

def pi_perm(n):
    if n % 2:
        h = (n-1)//2
        return [i+h+1 if i <= h else i-h for i in range(1, n+1)]
    return cp1_even(n//2)

def lemmaS_ok(n):
    pi = pi_perm(n)
    if sorted(pi) != list(range(1, n+1)): return False
    s = [i+pi[i-1] for i in range(1, n+1)]
    if len(set(s)) != n: return False
    sm = (n+3)//2 if n % 2 else n//2+1
    sp = (3*n)//2+1
    if not (min(s) >= sm and max(s) <= sp): return False
    if n % 2 == 0:
        h = n//2
        if set(s) != set(range(h+1, 3*h+2)) - {2*h+1}: return False
    else:
        h = (n-1)//2
        if set(s) != set(range(h+2, 3*h+3)): return False
    return True

def d(x, p):
    r = (2*x) % p
    return r if r else p

def rot3(m, n):
    assert 7*n >= 6*m+3 and n <= m
    p = 4*n-2*m-1; q = 2*m+1-2*n; mu = 4*n-3*m-1
    pi = pi_perm(n)
    v = {i: i+pi[i-1]+mu-n-1 for i in range(1, n+1)}
    assert all(1 <= x <= p for x in v.values())
    assert len(set(v.values())) == n
    rho = {}
    for x in range(1, p+1): rho[x] = 5*n-p+d(x, p)
    for x in range(p+1, 2*n+1): rho[x] = 3*n+d(x-p, q)
    valley = set(v.values())
    legs = []
    for i in range(1, n+1):
        legs.append([m+rho[v[i]], m+v[i], m+2*n+i])
    for x in range(1, 2*n+1):
        if x not in valley: legs.append([m+rho[x], m+x])
    return legs

def cm(m):
    # least k with 4k >= (2+sqrt2)(2m+1), exact: X=4k-4m-2 >= sqrt2*Y, Y=2m+1
    Y = 2*m+1
    k = m+1
    while True:
        X = 4*k-4*m-2
        if X >= 0 and X*X >= 2*Y*Y: return k
        k += 1

def coin_ok(m, E, O):
    N = 2*E+3*O; k = E+O
    return 2*m*(N-k) <= (k-1)*(N-k)+E*O

# ---------- lift in rank form
def to_rank(m, legs): return [[x-m for x in l] for l in legs]

def frame_data(m, legs):
    """return (E,O,R,k, sigma dict, valleys dict v->tip) in rank form; assert frame Phi."""
    rl = to_rank(m, legs)
    k = len(rl); O = sum(1 for l in rl if len(l) == 3); E = k-O
    R = E+2*O
    first = sorted(l[0] for l in rl)
    assert first == list(range(R+1, R+k+1)), "first labels not top"
    tips3 = sorted(l[2] for l in rl if len(l) == 3)
    assert tips3 == list(range(k+1, R+1)), "tips3"
    sig = {}; tip = {}
    for l in rl:
        assert all(len(l) in (2, 3) for l in rl)
        sig[l[1]] = l[0]
        if len(l) == 3: tip[l[1]] = l[2]
    assert set(sig) == set(range(1, k+1)), "sources not [1,k]"
    assert all(v <= k-m for v in tip), "valley bound"
    return E, O, R, k, sig, tip

def lift(m1, legs1):
    E1, O1, R1, k1, sig1, tip1 = frame_data(m1, legs1)
    p = 2*R1-1; c = R1+m1
    m = 2*R1+m1-1; k = k1+p+c; O = O1+c; R = k+O
    sh = R-R1
    sig = {}; tip = {}
    for x in range(1, k1+1): sig[x] = sig1[x]+sh
    for v, t in tip1.items(): tip[v] = t+sh
    for y in range(1, p+1): sig[k1+y] = R+k-p+d(y, p)
    for j in range(1, c+1): sig[k1+p+j] = R+k1+c+1-j
    a = k1-m1
    for i in range(1, c+1):
        assert (a+i) not in tip
        tip[a+i] = k+c+1-i
    legs = []
    for x in range(1, k+1):
        l = [sig[x], x] + ([tip[x]] if x in tip else [])
        legs.append([m+y for y in l])
    return m, legs

def check_frame(m, legs):
    frame_data(m, legs)

BASES = {
 'A': (0, [[3, 1, 2]]),
 'B': (1, [[6, 2], [8, 3, 5], [7, 4]]),
 'C': (2, [[9, 3], [12, 4], [10, 5, 8], [13, 6], [11, 7]]),
 'D': (3, [[12, 4, 11], [15, 5, 10], [17, 6], [16, 7], [14, 8], [13, 9]]),
}

if __name__ == '__main__':
    MM = int(sys.argv[1]) if len(sys.argv) > 1 else 150
    LIFTMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 200000
    # Lemma S
    bad = [n for n in range(1, 1501) if not lemmaS_ok(n)]
    print("Lemma S (my tables) fails at n:", bad, " checked n=1..1500")
    # Rot3
    cnt = 0; fails = []; eq = []; maxgap = -1; nmax_viol = 0
    for m in range(1, MM+1):
        ns = [n for n in range(1, m+1) if 7*n >= 6*m+3]
        # also confirm coin bound fails exactly for the others (n<=m)
        for n in range(1, m+1):
            assert coin_ok(m, n, n) == (7*n >= 6*m+3), (m, n)
        for n in ns:
            legs = rot3(m, n); r = check_block(m, legs); cnt += 1
            if r: fails.append((m, n, r))
            assert sum(1 for l in legs if len(l) == 2) == n
        if ns:
            k = 2*ns[0]; g = k-cm(m); maxgap = max(maxgap, g)
            if g == 0: eq.append(m)
            # coin bound consistency: legs>=2 need k>=c(m)
            assert g >= 0
        else:
            assert m < 3
    print("Rot3: blocks", cnt, "failures", fails, " m<=", MM)
    print("min-k Rot3 equals c(m) at", len(eq), "offsets; max over k-c(m):", maxgap, "; largest:", max(eq))
    # compress eq into runs
    runs = []; 
    for m in eq:
        if runs and runs[-1][1] == m-1: runs[-1][1] = m
        else: runs.append([m, m])
    print("runs", runs[:8], "...")
    # n>m impossibility of formula check: q<0
    # Lifts
    for name, (m0, legs0) in BASES.items():
        assert check_block(m0, legs0) is None
        check_frame(m0, legs0)
        m, legs = m0, legs0; seq = []
        while True:
            m, legs = lift(m, legs)
            if m > LIFTMAX: break
            r = check_block(m, legs); check_frame(m, legs)
            k = len(legs); O = sum(1 for l in legs if len(l) == 3); E = k-O
            seq.append((m, E, O, k == cm(m), E-m))
            assert r is None, (name, m, r)
        print(name, "lifted ok:", [(s[0], s[1], s[2]) for s in seq][:5], "...", "count", len(seq),
              "all k==c(m):", all(s[3] for s in seq), "E-m:", {s[4] for s in seq}, "last m", seq[-1][0])
