"""Families A-E transcribed by the referee directly from the tables in
src/attack2/explore/confF/REPORT.md (no code reused from the helper).

Each family is a function of (s, q) where s = k (p = 2k+1, families A, B)
or s = h (p = 2h, families C, D, E).  It returns (p, n, blocks); a block is
  (name, mark, src_lo, src_hi, tgt_lo, tgt_hi, direction, parity, |v|_lo, |v|_hi)
direction is 'rev' (reversed) or 'tr' (translated; 'fixed' = translated onto itself).
Everything works for ints and for sympy symbols.
"""

def famA(k, q):
    p = 2*k + 1; n = p + q
    return p, n, [
        ("A0", "A", 1, k+1, 2*q, 2*q+k, "tr", "even", p+1, 2*p),
        ("A1", "D", k+2, 2*q, 1, 2*q-k-1, "rev", "odd", p+2-2*q, 2*q-1),
        ("A2", "D", 2*q+1, 2*q+k, 2*q-k, 2*q-1, "rev", "even", 2, p-1),
        ("A3", "A", 2*q+k+1, n, 2*q+k+1, n, "tr", "odd", 1, p-2*q),
    ]

def famB(k, q):
    p = 2*k + 1; n = p + q; r = k - 2*q + 2
    return p, n, [
        ("B0", "A", 1, 2*q-1, p-2*q+3, p+1, "tr", "even", p+1, p+4*q-3),
        ("B1", "A", 2*q, k+1, 1, r, "tr", "even", p+4*q-1, 2*p),
        ("B2", "D", k+2, k+2, r+1, r+1, "rev", "odd", 2*q-1, 2*q-1),
        ("B3", "D", k+3, k+2*q, r+2, k+1, "rev", "even", 2, 4*q-4),
        ("B4", "A", k+2*q+1, p+1, k+2, p-2*q+2, "tr", "even", 4*q-2, p-1),
        ("B5", "A", p+2, n, p+2, n, "tr", "odd", 1, 2*q-3),
    ]

def famC(h, q):
    p = 2*h; n = p + q
    return p, n, [
        ("C0", "D", 1, 2*q-1, p-2*q+3, p+1, "rev", "even", p-4*q+4, p),
        ("C1", "A", 2*q, h+2*q-1, 1, h, "tr", "even", p+2, 2*p),
        ("C2", "D", h+2*q, h+2*q, h+1, h+1, "rev", "odd", 2*q-1, 2*q-1),
        ("C3", "D", h+2*q+1, h+4*q-2, h+2, h+2*q-1, "rev", "even", 2, 4*q-4),
        ("C4", "A", h+4*q-1, p+1, h+2*q, p-2*q+2, "tr", "even", 4*q-2, p-4*q+2),
        ("C5", "A", p+2, n, p+2, n, "tr", "odd", 1, 2*q-3),
    ]

def famD(h, q):
    p = 2*h; n = p + q
    return p, n, [
        ("D0", "A", 1, h, 2*q, h+2*q-1, "tr", "even", p+2, 2*p),
        ("D1", "D", h+1, 4*q-3, 1, 4*q-h-3, "rev", "even", p-4*q+4, 4*q-4),
        ("D2", "D", 4*q-2, 8*q-h-5, h+2*q, 6*q-3, "rev", "odd", p-6*q+5, 2*q-1),
        ("D3", "D", 8*q-h-4, 6*q-4, 6*q-2, h+4*q-2, "rev", "even", 2, p-4*q+2),
        ("D4", "D", 6*q-3, h+4*q-2, 4*q-h-2, 2*q-1, "rev", "even", 4*q-2, p),
        ("D5", "A", h+4*q-1, n, h+4*q-1, n, "tr", "odd", 1, p-6*q+3),
    ]

def famE(h, q):
    p = 2*h; n = p + q
    return p, n, [
        ("E0", "A", 1, 4*q-3*h-3, 2*q, 6*q-3*h-4, "tr", "even", 5*p-8*q+8, 2*p),
        ("E1", "D", 4*q-3*h-2, 2*q-h-1, 6*q-3*h-3, 4*q-h-2, "rev", "even", 4*q-2-p, p),
        ("E2", "D", 2*q-h, 4*q-p-3, 1, 2*q-h-2, "rev", "even", 2, 4*q-4-p),
        ("E3", "A", 4*q-p-2, p, 6*q-2*p-3, 2*q-1, "tr", "even", p+2, 5*p-8*q+6),
        ("E4", "D", p+1, 4*q-h-2, 2*q-h-1, 6*q-2*p-4, "rev", "odd", 3*p-6*q+5, 2*q-1),
        ("E5", "A", 4*q-h-1, n, 4*q-h-1, n, "tr", "odd", 1, 3*p-6*q+3),
    ]

# Stated ranges, as predicates on (s, q) with s = k or h, q >= 1.
def stA(k, q): return q - 1 <= k <= 2*q - 1 and k >= 0
def stB(k, q): return k - 2*q + 2 >= 0
def stC(h, q): return h - 4*q + 3 >= 0
def stD(h, q): return 6*q - 2 <= 2*h <= 8*q - 8
def stE(h, q): return 2*q <= 2*h and 3*(2*h) <= 8*q - 8

FAMS = {"A": (famA, stA, "odd"), "B": (famB, stB, "odd"), "C": (famC, stC, "even"),
        "D": (famD, stD, "even"), "E": (famE, stE, "even")}

def build(blocks, n):
    """Referee's own Folding-Lemma construction: tau from the blocks, then rho on [1,2n]."""
    tau = [0]*(n+1); mark = [""]*(n+1)
    for (_, mk, sl, sh, tl, th, d, *_r) in blocks:
        L = sh - sl + 1
        assert L == th - tl + 1 and L >= 0
        for t in range(L):
            x = sl + t
            assert 1 <= x <= n and tau[x] == 0
            tau[x] = (th - t) if d == "rev" else (tl + t)
            mark[x] = mk
    assert sorted(tau[1:]) == list(range(1, n+1)), "tau not a permutation"
    N = 2*n; rho = [0]*(N+1)
    for x in range(1, n+1):
        rho[x] = tau[x] if mark[x] == "D" else N + 1 - tau[x]
        rho[N+1-x] = N + 1 - rho[x]
    return tau, mark, rho

def Fmultiset(p, q):
    return sorted([s*2*i for i in range(1, p+1) for s in (1, -1)] +
                  [s*(2*i-1) for i in range(1, q+1) for s in (1, -1)])
