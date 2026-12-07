"""Explicit solution of CP(h,s) for every h >= 1, 0 <= s <= h+1.

(n,q) form: n = 2h+1-s, q = h+1-s = 2Q+e (e in {0,1}), target
  T = {2y : Q+1 <= y <= n-Q}  u  W  u  (2n+2-W),   W = {2Q+1+2e, 2Q+3+2e, ..., 4Q-1+2e}.

  q <= 1 (s >= h):              identity.
  q >= 2, n <= 5Q-1+4e:         R7, seven translation pieces with free parameter L (here L = ceil((n-3Q)/2)).
  q >= 2, n >= 5Q-2+4e:         slide construction (slide.py).
"""
import sys
from slide import params, find as slide_find

def r7_pieces(n, q, L=None):
    Q, e, r, p = params(q)
    if L is None: L = -(-(n - 3*Q) // 2)
    return [  # (first, last, shift)
        (1, n-2*Q-2*L, 2*Q+2*L),
        (n-2*Q-2*L+1, Q, 2*L),
        (Q+1, n+1-2*e-2*Q-L, 2*e-1),
        (n+2-2*e-2*Q-L, 2*n+1-2*e-5*Q-2*L, 6*Q+2*L-2*n-2+4*e),
        (2*n+2-2*e-5*Q-2*L, 2*n+1-2*e-4*Q-2*L, 6*Q+4*L-2*n-1+2*e),
        (2*n+2-2*e-4*Q-2*L, n-L, 4*Q+2*L-2*n-1+2*e),
        (n-L+1, n, -2*Q)]

def r7_lengths_ok(n, q, L):
    return all(b - a + 1 >= 0 for a, b, d in r7_pieces(n, q, L))

def r7(n, q, L=None):
    sig = {}
    for a, b, d in r7_pieces(n, q, L):
        for i in range(a, b+1): sig[i] = i + d
    return sig

def solve(h, s):
    n, q = 2*h+1-s, h+1-s
    if q <= 1: return {i: i for i in range(1, n+1)}
    Q, e, r, p = params(q)
    if n <= 5*Q-1+4*e: return r7(n, q)
    return slide_find(n, q)[1]

if __name__ == "__main__":
    sys.path.insert(0, "../topblock3")
    from frame import is_cp
    H = int(sys.argv[1])
    bad = 0; cnt = 0
    for h in range(1, H+1):
        for s in range(0, h+2):
            sig = solve(h, s); cnt += 1
            if sig is None or not is_cp(h, s, sig): bad += 1; print("FAIL", h, s)
    print(f"CP(h,s) solved and checked for all h <= {H}, 0 <= s <= h+1: {cnt} instances, {bad} failures")
    # R7 over its whole claimed range, every admissible L
    from template import ok
    tot = bad7 = 0
    for q in range(2, 2*min(H, 150)):
        Q, e, r, p = params(q)
        for n in range(max(2*q-1, 1), 5*Q+4*e):
            Ls = [L for L in range(0, n+1) if r7_lengths_ok(n, q, L)]
            assert -(-(n-3*Q)//2) in Ls, (n, q)
            for L in Ls:
                tot += 1
                if not ok(r7(n, q, L), n, q): bad7 += 1; print("R7 FAIL", n, q, L)
    print(f"R7: every admissible L on 2q-1 <= n <= 5Q-1+4e, q < {2*min(H,150)}: {tot} instances, {bad7} failures")
