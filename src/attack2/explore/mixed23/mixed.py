#!/usr/bin/env python3
"""Explicit mixed top blocks (a legs of length 2, b legs of length 3) at offset m.

  frame_M(m, phi3, psi)   : the displacement frame (REPORT.md, Lemma D).  a + b = 2m+1.
  block_odd(m, a, b)      : Theorem M, every a + b = 2m+1, from the comb and a CP(m, s) solution, s = min(a, b).
  O_demoted(m, t)         : family O with its top leg T2 cut to length 2: a = 1, b = 2m+2t (Theorem A1).

Usage: mixed.py MMAX TMAX   checks every block from the definition (sat23.is_block)."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "../cpsum"); sys.path.insert(0, "../top3b")
from sat23 import is_block


def disp(phi):
    return sorted(phi[v] - v for v in range(len(phi)))


def comb_perm(s):
    """reversal of [0, s-1]: displacements {s-1-2v} = comb C_s."""
    return [s - 1 - v for v in range(s)]


def cp_perm(m, s):
    """permutation of [0, n-1], n = 2m+1-s, with displacements [-m, m] minus C_s, from CP(m, s)."""
    n = 2 * m + 1 - s
    if m == 0: return [0] * n          # n = 1 (s = 0) or n = 0 (s = 1)
    from cpsum import solve
    sig = solve(m, s)
    return [n - sig[v + 1] for v in range(n)]


def frame_M(m, phi3, psi):
    b, a = len(phi3), len(psi)
    assert a + b == 2 * m + 1
    legs = [(5*m + 3 + phi3[v], 2*m + 1 + phi3[v] - v, 3*m + 2 + phi3[v]) for v in range(b)]
    legs += [(3*m + 2 + b + psi[v], 2*m + 1 + psi[v] - v) for v in range(a)]
    return legs


def block_odd(m, a, b):
    assert a + b == 2 * m + 1
    if b <= a: return frame_M(m, comb_perm(b), cp_perm(m, b))
    return frame_M(m, cp_perm(m, a), comb_perm(a))


def O(m, t):
    from families3b import O as O3
    return O3(m, t)


def O_demoted(m, t):
    L = [list(l) for l in O(m, t)]
    top = max(L, key=lambda l: l[0])          # T2 = (7m+6t+3, 2m+t+1, 5m+5t+2)
    assert top[0] - top[1] == top[2]          # second length = third label
    L.remove(top); L.append([top[2], top[1]])
    return L


def bottom_promote(mu, legs, j):
    """Bottom move, applied j times: at offset nu, the leg of length 2 ending at label 2*nu gets the new label nu
    (new edge length nu); the block moves to offset nu-1.  Returns the block at offset mu-j."""
    L = [list(l) for l in legs]
    for i in range(j):
        nu = mu - i
        hit = [l for l in L if len(l) == 2 and l[1] == 2 * nu]
        assert len(hit) == 1
        hit[0].append(nu)
    return L


def block_B(m, j, a, b):
    """Theorem B: k = a+b = 2m+1+2j, 1 <= j <= m+1, a >= j, and (b = j, or b >= j+1 with a = j mod 2)."""
    mu, a0, b0 = m + j, a + j, b - j
    assert a + b == 2*m + 1 + 2*j and 1 <= j <= m + 1 and a >= j and b >= j
    if b0 == 0: B0 = frame_M(mu, [], cp_perm(mu, 0))
    else:
        assert b0 % 2 == 1
        if b0 <= mu + 1: B0 = frame_M(mu, comb_perm(b0), cp_perm(mu, b0))
        else: B0 = frame_M(mu, cp_perm(mu, a0), comb_perm(a0))
    return bottom_promote(mu, B0, j)


def ladder(m):
    """README B2: k = 2m+2 legs of length 2 at offset m."""
    L = [[3*m + 2 + 2*j, m + j] for j in range(1, m + 2)]
    L += [[3*m + 3 + 2*j, 2*m + 2 + j] for j in range(1, m + 1)]
    L.append([2*m + 2, 3*m + 3])
    return L


def ladder_B(m, j):
    """Ladder at offset m+j with j bottom moves: a = 2m+2+j, b = j at offset m, 1 <= j <= m+1."""
    return bottom_promote(m + j, ladder(m + j), j)


def counts(legs):
    return sum(len(l) == 2 for l in legs), sum(len(l) == 3 for l in legs)


if __name__ == "__main__":
    MM = int(sys.argv[1]); TT = int(sys.argv[2])
    n1 = 0
    for m in range(0, MM + 1):
        for b in range(0, 2 * m + 2):
            a = 2 * m + 1 - b
            L = block_odd(m, a, b)
            assert is_block(m, L) and counts(L) == (a, b), (m, a, b); n1 += 1
    print(f"Theorem M: every m <= {MM}, a + b = 2m+1: {n1} blocks checked from the definition")
    n2 = 0
    for m in range(0, MM + 1):
        L = block_odd(m, 1, 2 * m); assert is_block(m, L) and counts(L) == (1, 2 * m); n2 += 1
        for t in range(1, TT + 1):
            L = O_demoted(m, t); assert is_block(m, L) and counts(L) == (1, 2 * m + 2 * t); n2 += 1
    print(f"a = 1, b = 2m+2t (t >= 0): every m <= {MM}, t <= {TT}: {n2} blocks checked from the definition")
    n3 = 0
    for m in range(0, MM + 1):
        for j in range(1, m + 2):
            k = 2*m + 1 + 2*j
            for b in range(j, k - j + 1):
                a = k - b
                if b > j and (a - j) % 2: continue
                L = block_B(m, j, a, b); assert is_block(m, L) and counts(L) == (a, b), (m, j, a, b); n3 += 1
            L = ladder_B(m, j); assert is_block(m, L) and counts(L) == (2*m + 2 + j, j); n3 += 1
    print(f"Theorem B and the ladder line: every m <= {MM}, 1 <= j <= m+1: {n3} blocks checked from the definition")
