#!/usr/bin/env python3
"""Explicit top blocks of legs of length 3 (top3b).  Legs are (x1, x2, x3) outward from the centre 0.

  O(m, t)  : k = 2m+1+2t legs, every m >= 0, t >= 1   (all odd k >= 2m+3)
  L4(m)    : k = 2m+4,  L6(m): k = 2m+6,  L8(m): k = 2m+8   (every m >= 0)
  fattening (fatten.py): block (mu, G) -> block (w*mu+h, w*G), w = 2h+1.

Usage: families3b.py [MMAX] [TMAX]   checks everything from the definition (check.py)."""
import sys
sys.dont_write_bytecode = True
from check import is_block
from fatten import fatten, BASE0


def O(m, t):
    """k = 2m+1+2t.  P1, P2: zigzag translation pieces; Q: down-down piece; T1, T2."""
    L = []
    for i in range(1, m + 1):                       # P1
        L.append((6*m + 3 + 5*t - i, m + t + i, 4*m + 2 + 3*t - i))
    for i in range(1, m + t):                       # P2, i = 1..m+t-1
        L.append((7*m + 2 + 6*t - i, 2*m + 2 + 2*t + i, 5*m + 1 + 4*t - i))
    for j in range(1, t + 1):                       # Q
        L.append((5*m + 4*t + 1 + j, 2*m + 2*t + 2 - j, m + j))
    L.append((7*m + 6*t + 2, 2*m + 2*t + 2, 5*m + 4*t + 1))   # T1
    L.append((7*m + 6*t + 3, 2*m + t + 1, 5*m + 5*t + 2))     # T2
    return L


def L4(m):
    L = []
    for i in range(1, m + 1):
        L.append((5*m + 9 + 2*i, m + 2 + i, 4*m + 7 - i))
        L.append((5*m + 8 + 2*i, 2*m + 4 + i, 5*m + 8 - i))
    L += [(7*m + 11, 4*m + 7, 3*m + 6), (5*m + 9, m + 2, 5*m + 8), (7*m + 10, 3*m + 5, 2*m + 3), (7*m + 12, 2*m + 4, m + 1)]
    return L


def L6(m):
    L = []
    for i in range(1, m + 1):
        L.append((5*m + 14 + 2*i, m + 2 + i, 4*m + 8 - i))
    for i in range(1, m + 2):
        L.append((5*m + 13 + 2*i, 2*m + 4 + i, 5*m + 13 - i))
    L += [(4*m + 11, 3*m + 6, 2*m + 3), (7*m + 16, 4*m + 10, 5*m + 14), (5*m + 13, m + 1, 4*m + 9),
          (7*m + 17, 4*m + 8, 3*m + 7), (7*m + 18, 2*m + 4, m + 2)]
    return L


def L8(m):
    L = []
    for i in range(1, m + 1):
        L.append((5*m + 19 + 2*i, 2*m + 6 + i, 5*m + 15 - i))
    for i in range(1, m + 3):
        L.append((5*m + 16 + 2*i, m + 2 + i, 4*m + 10 - i))
    L += [(7*m + 22, 4*m + 12, 5*m + 19), (7*m + 23, 4*m + 11, 5*m + 16), (5*m + 17, 2*m + 6, 3*m + 7),
          (7*m + 21, 4*m + 13, 5*m + 15), (4*m + 14, m + 1, 4*m + 10), (7*m + 24, 2*m + 5, m + 2)]
    return L


def F1(m):
    """README section 15 / top3: k = 2m+1."""
    K = 2 * m + 1
    d = lambda x: -x - m if x <= 0 else m + 1 - x
    return [(4*m + 2 + x + K, 2*m + 1 + d(x), 4*m + 2 + x) for x in range(-m, m + 1)]


def F2(m):
    """top3 family F2: k = 2m+2, m >= 1."""
    L = [(6*m + 8 - i, m + i, 3*m + 3 + 2*i) for i in range(1, m + 1)]
    L += [(5*m + 7, 2*m + 1, 5*m + 6), (3*m + 4, 2*m + 2, 3*m + 3), (5*m + 5, 3*m + 2, 5*m + 4)]
    L += [(7*m + 7 - j, 2*m + 2 + j, 3*m + 4 + 2*j) for j in range(1, m)]
    return L


def explicit(m, k):
    """An explicit block at offset m with k legs from the line families (no fattening), or None."""
    if k < 2 * m + 1: return None
    if k == 2 * m + 1: return F1(m)
    if (k - 2 * m - 1) % 2 == 0: return O(m, (k - 2 * m - 1) // 2)
    if k == 2 * m + 2 and m >= 1: return F2(m)
    if k == 2 * m + 4: return L4(m)
    if k == 2 * m + 6: return L6(m)
    if k == 2 * m + 8: return L8(m)
    return None


if __name__ == "__main__":
    MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    TMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    bad = cnt = 0
    for m in range(0, MMAX + 1):
        for t in range(1, TMAX + 1):
            cnt += 1
            if not is_block(m, 2*m + 1 + 2*t, O(m, t)): bad += 1; print("O fails", m, t)
    print(f"O(m,t): every 0 <= m <= {MMAX}, 1 <= t <= {TMAX}: {cnt} blocks, {bad} failures")
    for nm, F, c in (("L4", L4, 4), ("L6", L6, 6), ("L8", L8, 8), ("F1", F1, 1)):
        b = [m for m in range(0, 1001) if not is_block(m, 2*m + c, F(m))]
        print(f"{nm}: k = 2m+{c}, every 0 <= m <= 1000: failures {b[:5]}")
    b = [m for m in range(1, 1001) if not is_block(m, 2*m + 2, F2(m))]
    print(f"F2: k = 2m+2, every 1 <= m <= 1000: failures {b[:5]}")
    # O covers every odd k in the window 2m+3 .. 16m+7 for every m <= MMAX (subset of the above for t <= 7m+3)
    # fattening of explicit even blocks at composite offsets, spot check
    bad = cnt = 0
    for mu in range(0, 12):
        for c in (2, 4, 6, 8):
            if mu == 0 and c == 2: continue
            base = explicit(mu, 2*mu + c)
            for h in range(1, 12):
                w = 2*h + 1; M = w*mu + h
                cnt += 1
                if not is_block(M, w*(2*mu + c), fatten(base, h)): bad += 1; print("fatten fails", mu, c, h)
    print(f"fattened even lines (mu < 12, h < 12): {cnt} blocks, {bad} failures")
