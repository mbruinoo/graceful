#!/usr/bin/env python3
"""s = 2 band-frame gadgets (k = 2m+3) as identities in m, and the resulting blocks checked from the definition.

A gadget found by ./gadget at one m (default 20) is rewritten symbolically: each label is B_b.p with p in the
leftover columns P (affine in m), so every label and every length is an affine function alpha*m + beta.
Symbolic proof for all m >= 3: (i) the labels are exactly {B_b.p}; (ii) every length along a gadget leg is an
affine function with a fixed sign for m >= 3, and the multiset of non-first lengths equals
{c + jk : c in {m+1, m+2, k}, j = 0..L-2} as affine functions; (iii) lengths decrease along each leg for all
m >= 3 (affine inequality true at m = 3 with non-negative slope difference).
Then the full block (core = punctured window of Theorem PW, columns [a0, a0+2m] minus {a0+m}) is built and
checked from the definition for every 3 <= m <= MMAX.
Usage: gadget_sym.py L a0 MMAX [m_find]"""
import sys, os, subprocess
sys.dont_write_bytecode = True
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'hairs45'))
from pwfam import sigma as pw_sigma
from common import check_block
from frame_s1 import band_path

L, a0, MMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
mf = int(sys.argv[4]) if len(sys.argv) > 4 else 20
s = 2


def cols(m):  # leftover columns P, in increasing order, as numbers
    k = 2 * m + 1 + s
    R = set(range(a0, a0 + 2 * m + 1)) - {a0 + m}
    return [r for r in range(1, k + 1) if r not in R]


def cols_aff():  # the same columns as affine (alpha, beta)
    out = [(0, r) for r in range(1, a0)] + [(1, a0)] + [(2, 3 + j) for j in range(0, s + 1 - a0 + 0) if True]
    # columns a0+2m+1 .. k = 2m+3: there are s+2-a0 - 1 = 3 - a0 of them
    out = [(0, r) for r in range(1, a0)] + [(1, a0)] + [(2, a0 + 1 + j) for j in range(0, 3 - a0)]
    return out


out = subprocess.run(['./gadget', str(L), str(mf), str(s), str(a0)], capture_output=True, text=True).stdout.split('\n')[0]
assert out.startswith('FOUND'), out
legs = [tuple(int(x) for x in g.split(',')) for g in out[6:].replace('(', '').split(')') if g.strip()]
k = 2 * mf + 1 + s
P = cols(mf); PA = cols_aff()
assert [a * mf + b for a, b in PA] == P
sym = []  # each label as (band, column index)
for leg in legs:
    row = []
    for x in leg:
        b = (x - mf - 1) // k + 1; r = x - mf - (b - 1) * k
        row.append((b, P.index(r)))
    sym.append(row)


def lab(bc):  # affine label of (band, column index): m + (b-1)(2m+3) + p
    b, ci = bc; a, c = PA[ci]
    return (1 + 2 * (b - 1) + a, 3 * (b - 1) + c)


# (i) labels
assert sorted(sum(sym, [])) == sorted((b, ci) for b in range(1, L + 1) for ci in range(len(PA)))
# (ii), (iii)
target = sorted([(1, 1 + 0) for _ in []] + [(1 + 2 * j, 1 + 3 * j) for j in range(L - 1)] + [(1 + 2 * j, 2 + 3 * j) for j in range(L - 1)] + [(2 + 2 * j, 3 + 3 * j) for j in range(L - 1)])
got = []
for row in sym:
    prev = (0, 0); pl = None
    for j, bc in enumerate(row):
        x = lab(bc); d = (x[0] - prev[0], x[1] - prev[1])
        if d[0] < 0 or (d[0] == 0 and d[1] < 0):
            d = (-d[0], -d[1])
        assert d[0] * 3 + d[1] > 0  # positive at m = 3, and slope >= 0 (so for all m >= 3)
        if pl is not None:
            diff = (pl[0] - d[0], pl[1] - d[1])
            assert diff[0] >= 0 and diff[0] * 3 + diff[1] > 0, (row, j)
            got.append(d)
        prev, pl = x, d
assert sorted(got) == target, (sorted(got), target)
print(f'L={L} a0={a0}: gadget (band, column) =', sym)
print('  symbolic check passed: labels, non-first lengths as affine identities, decreasing for all m >= 3')
cnt = 0
for m in range(3, MMAX + 1):
    k = 2 * m + 1 + s
    B = lambda b, r: m + (b - 1) * k + r
    sg = pw_sigma(m); Pm = cols(m)
    blk = []
    for r0 in sorted(sg):
        r = r0 + a0 - 1; t = sg[r0] + a0 - 1
        blk.append(tuple(B(bb, r if j % 2 == 0 else t) for j, bb in enumerate(band_path(L))))
    for row in sym:
        blk.append(tuple(B(b, Pm[ci]) for b, ci in row))
    assert len(blk) == 2 * m + 3
    err = check_block(m, blk); assert err is None, (m, err)
    if m == 3:
        example = blk
    cnt += 1
print(f'  k = 2m+3 block checked from the definition for every 3 <= m <= {MMAX} ({cnt} blocks)')
print('  example m = 3:', example)
