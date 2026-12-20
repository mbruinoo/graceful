#!/usr/bin/env python3
"""Explicit shift-closed realisations of k^M (kM even) and k^a (k-1)^(M-a) (Lemma R in POLY.md).

Regular: circulant C_M(S): S = {1..floor(k/2)}, plus M/2 if k odd.  t_d = M-d for d in S or M-d in S (d != M/2),
t_{M/2} = M/2.
Near-regular k^a (k-1)^(M-a), 0 < a < M (a is even by parity): circulant (k-1)-regular on a set S avoiding a/2,
plus the rod t_{a/2} = a/2 (a perfect matching on vertices 0..a-1).  If no such S exists, use the
complement-reversal symmetry (GRAPHICAL.md 2c).
python3 nearreg.py Mmax    -- builds and checks every case for M <= Mmax
"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from gsat import degs, eg


def circ(M, k, avoid=None):
    """t for a k-regular circulant on 0..M-1 using differences that avoid `avoid`; None if impossible."""
    t = [0] * M
    half = [d for d in range(1, (M + 1) // 2) if 2 * d != M and d != avoid and M - d != avoid]
    need = k // 2
    if k % 2:
        if M % 2 or avoid == M // 2: return None
        t[M // 2] = M // 2
    if need > len(half): return None
    for d in half[:need]:
        t[d] = M - d; t[M - d] = d
    return t


def nearreg(M, k, a):
    if a in (0, M): return circ(M, k if a == M else k - 1)
    t = circ(M, k - 1, avoid=a // 2)
    if t is None: return None
    t[a // 2] = a // 2
    return t


def realise(b):
    M = len(b); k = b[0]; a = b.count(k)
    t = nearreg(M, k, a)
    if t is not None: return t
    # complement-reversal: b'_j = M-1-b_{M-1-j}; t_d -> M-d-t_d
    bp = [M - 1 - b[M - 1 - j] for j in range(M)]
    tp = nearreg(M, bp[0], bp.count(bp[0]))
    if tp is None: return None
    return [0] + [M - d - tp[d] for d in range(1, M)]


if __name__ == '__main__':
    N = int(sys.argv[1]); cnt = fail = 0
    for M in range(2, N + 1):
        for k in range(0, M):
            for a in range(1, M + 1):
                b = [k] * a + [k - 1] * (M - a)
                if b[-1] < 0 or not eg(b): continue
                cnt += 1
                t = realise(b)
                if t is None or degs(t, M) != b:
                    fail += 1; print('FAIL', b, t)
    print(f'M <= {N}: {cnt} graphical sequences k^a (k-1)^(M-a); explicit construction fails on {fail}')
