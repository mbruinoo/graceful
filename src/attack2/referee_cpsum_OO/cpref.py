"""Independent implementation of the three CP(h,s) rules from cpsum/REPORT.md.
Pieces are (lo, hi, d): sigma(i) = i + d for lo <= i <= hi (empty if lo > hi)."""
import numpy as np

def params(h, s):
    n = 2*h + 1 - s
    q = h + 1 - s
    Q, e = divmod(q, 2)
    return n, q, Q, e

_tcache = {}
def target(h, s):
    """count array of required sums, straight from the definition."""
    key = (h, s)
    n = 2*h + 1 - s
    c = n + 1
    cnt = np.zeros(2*n + 3, dtype=np.int64)
    cnt[c-h:c+h+1] = 1
    for j in range(s):
        x = c - s + 1 + 2*j
        assert c-h <= x <= c+h and cnt[x] == 1
        cnt[x] = 0
    return cnt

def is_cp(sig, h, s):
    """sig: sequence sigma(1..n). Checks permutation + exact sum set from the definition."""
    n = 2*h + 1 - s
    sig = np.asarray(sig, dtype=np.int64)
    if len(sig) != n:
        return False
    if n == 0:
        return True
    if sig.min() < 1 or sig.max() > n:
        return False
    if not (np.bincount(sig, minlength=n+1)[1:] == 1).all():
        return False
    sums = np.arange(1, n+1) + sig
    got = np.bincount(sums, minlength=2*n + 3)
    return got.shape == (2*n+3,) and (got == target(h, s)).all()

def assemble(pieces, n):
    """Return sigma(1..n) or None if the domains do not tile [1,n] exactly."""
    sig = np.zeros(n + 1, dtype=np.int64)
    cov = np.zeros(n + 2, dtype=np.int64)
    for lo, hi, d in pieces:
        if lo > hi:
            continue
        if lo < 1 or hi > n:
            return None
        sig[lo:hi+1] = np.arange(lo, hi+1) + d
        cov[lo:hi+1] += 1
    if not (cov[1:n+1] == 1).all():
        return None
    return sig[1:]

# ---------------- identity ----------------
def identity_sigma(n):
    return np.arange(1, n+1)

# ---------------- R7 ----------------
def r7_pieces(n, Q, e, L):
    return [
        (1, n-2*Q-2*L, 2*Q+2*L),
        (n-2*Q-2*L+1, Q, 2*L),
        (Q+1, n+1-2*e-2*Q-L, 2*e-1),
        (n+2-2*e-2*Q-L, 2*n+1-2*e-5*Q-2*L, 6*Q+2*L-2*n-2+4*e),
        (2*n+2-2*e-5*Q-2*L, 2*n+1-2*e-4*Q-2*L, 6*Q+4*L-2*n-1+2*e),
        (2*n+2-2*e-4*Q-2*L, n-L, 4*Q+2*L-2*n-1+2*e),
        (n-L+1, n, -2*Q),
    ]

def r7_lengths(n, Q, e, L):
    return [hi-lo+1 for lo, hi, d in r7_pieces(n, Q, e, L)]

def r7_admissible(n, Q, e, L):
    return all(x >= 0 for x in r7_lengths(n, Q, e, L))

def r7_default_L(n, Q):
    return -((-(n-3*Q))//2)   # ceil((n-3Q)/2)

# ---------------- slide ----------------
def F_patch(Q, e, u):
    r = 2*Q-1+2*e; p = 3*Q-1+2*e
    return p+u, [(1, u, r), (u+1, Q+u, 2*r), (Q+u+1, 2*Q, 2*e-1), (2*Q+1, p+u, -2*Q)]

def G_patch(Q, e):
    r = 2*Q-1+2*e; p = 3*Q-1+2*e
    J1 = p + 2*Q - 1 + 2*e
    if e == 0:
        pcs = [(1, Q, r), (Q+1, 2*Q-1, 0), (2*Q, 3*Q-1, 2*r), (3*Q, 4*Q-2, 0), (4*Q-1, 5*Q-2, -2*r)]
    else:
        pcs = [(1, Q+1, 2*Q), (Q+2, 2*Q+1, -1), (2*Q+2, 3*Q+1, 2*r), (3*Q+2, 4*Q+2, 0), (4*Q+3, 5*Q+2, -2*r)]
    return J1, pcs

def T_patch(Q, e, t):
    r = 2*Q-1+2*e
    return r+1+t, [(1, Q-1-t, r+2+2*t), (Q-t, r, 2+2*t), (r+1, r+1+t, -r)]

def patch_low(Q, e, which):
    """which: ('F',u) or ('G',)"""
    if which[0] == 'F':
        return F_patch(Q, e, which[1])
    return G_patch(Q, e)

def slide_pieces(Q, e, which, t, m):
    r = 2*Q-1+2*e; p = 3*Q-1+2*e
    J1, low = patch_low(Q, e, which)
    J2, top = T_patch(Q, e, t)
    n = J1 + J2 + m*p
    pcs = list(low)
    for k in range(m):
        a = J1 + k*p
        pcs.append((a+1, a+Q, 2*r))
        pcs.append((a+Q+1, a+p, -2*Q))
    for lo, hi, d in top:      # reflected: i = n+1-x, sigma(i) = i - d
        pcs.append((n+1-hi, n+1-lo, -d))
    return n, pcs

def low_options(Q, e):
    return [('F', u) for u in range(0, Q+1)] + [('G',)]

_scache = {}
def slide_choices(Q, e):
    """residue mod p -> sorted list of (J1+J2, which, t) (rule selection: smallest J1+J2)."""
    key = (Q, e)
    if key in _scache:
        return _scache[key]
    p = 3*Q-1+2*e
    d = {}
    for w in low_options(Q, e):
        J1 = patch_low(Q, e, w)[0]
        for t in range(-1, Q):
            J2 = T_patch(Q, e, t)[0]
            d.setdefault((J1+J2) % p, []).append((J1+J2, w, t))
    for v in d.values():
        v.sort(key=lambda x: (x[0], x[1] != ('G',), x[1], x[2]))
    _scache[key] = d
    return d

def select_and_solve(h, s):
    """Rule-selection from the report. Returns (rule_name, sigma or None)."""
    n, q, Q, e = params(h, s)
    if q <= 1:
        return 'I', identity_sigma(n)
    if (e == 0 and 3*s <= h+1) or (e == 1 and 3*s <= h+4):
        L = r7_default_L(n, Q)
        sg = assemble(r7_pieces(n, Q, e, L), n)
        return 'R', sg
    p = 3*Q-1+2*e; r = 2*Q-1+2*e
    if n < p + r:
        return 'S-uncovered', None
    ch = slide_choices(Q, e).get(n % p, [])
    for tot, w, t in ch:
        if tot <= n and (n - tot) % p == 0:
            nn, pcs = slide_pieces(Q, e, w, t, (n-tot)//p)
            assert nn == n
            return 'S', assemble(pcs, n)
    return 'S-uncovered', None
