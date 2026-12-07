#!/usr/bin/env python3
"""Theorem FR (band frame, one gadget pair, every leg length L): build and check from the definition.

k = 2m+2 legs of length L at offset m. Bands B_b.r = m + (b-1)k + r (b = 1..L, r = 1..k).
 * Core: R = [1, 2m+1] minus {m+1}, sigma = the punctured-window permutation of Theorem PW (hairs45/pwfam.py,
   m >= 3), jumps r - sigma(r) = [-m, m] minus {0}. For r in R the k-step leg visits the bands L, 1, L-1, 2, ...
   in columns r, sigma(r), r, sigma(r), ...
 * Gadget: a deal (A, B) of the two-leg spider (L, L) with first labels 2L and 2L-1 (twoleg.py), carried to the
   columns m+1 and k by  2b-1 -> B_b.(m+1),  2b -> B_b.k.
Usage: frame_s1.py MMIN MMAX L1 L2 ...   (each L must have a two-leg deal; m = 0 is the gadget alone)"""
import sys, os
sys.dont_write_bytecode = True
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'hairs45'))
from pwfam import sigma as pw_sigma
from common import check_block
from twoleg import find as twoleg


def band_path(L):
    """band of position j = 1..L along a k-step leg: L, 1, L-1, 2, ..."""
    out, hi, lo = [], L, 1
    for j in range(L):
        if j % 2 == 0:
            out.append(hi); hi -= 1
        else:
            out.append(lo); lo += 1
    return out


def block(L, m, deal):
    k = 2 * m + 2
    B = lambda b, r: m + (b - 1) * k + r
    legs = []
    if m > 0:
        sg = pw_sigma(m)
        assert sg is not None
        for r in sorted(sg):
            cols = [r if j % 2 == 0 else sg[r] for j in range(L)]
            legs.append(tuple(B(b, c) for b, c in zip(band_path(L), cols)))
    for leg in deal:
        legs.append(tuple(B((x + 1) // 2, m + 1 if x % 2 == 1 else k) for x in leg))
    return legs


if __name__ == '__main__':
    m0, m1 = int(sys.argv[1]), int(sys.argv[2])
    for L in [int(a) for a in sys.argv[3:]]:
        deal = twoleg(L)
        assert deal is not None, f'no two-leg deal for L={L}'
        cnt = 0
        for m in [0] + list(range(max(3, m0), m1 + 1)):
            legs = block(L, m, deal)
            assert len(legs) == 2 * m + 2 and all(len(l) == L for l in legs)
            err = check_block(m, legs)
            assert err is None, (L, m, err)
            cnt += 1
        print(f'L={L}: k=2m+2 block checked from the definition for m=0 and every 3<=m<={m1} ({cnt} blocks)', flush=True)
    if len(sys.argv) > 3:
        print('example L=11, m=3:', block(11, 3, twoleg(11)))
