#!/usr/bin/env python3
"""Theorem BP (band product): build and check from the definition.

A *skeleton* is a set of legs hung at 0 whose label set equals its length set (lengths decreasing outward).
If its labels are pairwise at least b = 2h+1 apart, replace every label P by the band P + [-h, h] and every leg
(P_1, ..., P_L) by the b legs  (P_1 + u, P_2 + tau(u), P_3 + tau^2(u), ...),  u in [-h, h],
where tau is the rotation of [-h, h] with u - tau(u) running over [-h, h]. The result again has label set =
length set (= S + [-h, h]); with leaves on the gaps it is a top block at offset (min S) - h - 1.

Skeletons used (c = m+1+h, so the lowest band starts at m+1; c >= b iff b <= 2m+1):
  two   : (2c, c)                        -> b legs of length 2, m-h leaves
  three : (3c, c, 2c)                    -> b legs of length 3, 2m+1-b leaves
  four  : (3c+b, c, 2c+b, c+b)           -> b legs of length 4, 2m+1-b leaves
  five  : (4c'+2b, c'+b, 3c'+b, 2c', c'), c' = max(c, 2b)  -> b legs of length 5, 4c'+2b+h-m-5b leaves (3m+1-h if m >= 3h+1)
  seven : (4c+3b, c, 3c+3b, c+b, 2c+3b, c+2b, 2c+2b)       -> b legs of length 7, 3m-3h leaves
  eight : (4c+4b, c, 3c+4b, c+b, 2c+4b, c+2b, 2c+3b, c+3b) -> b legs of length 8, 3m-3h leaves
  path L: c*(L, 1, L-1, 2, ...)          -> b legs of length L, (L-1)(m-h) leaves
  deal  : c*(any valid deal of a spider) -> b copies of every leg, (m-h)(N-1) leaves
Usage: bp.py MMAX LPATH"""
import sys, subprocess
sys.dont_write_bytecode = True
from common import check_block


def tau(h):
    b = 2 * h + 1
    # on [0, 2h]: sigma(i) = 2h - ((i + h) mod b) has i - sigma(i) = i + ((i+h) mod b) - 2h running over [-h, h]
    return {i - h: (2 * h - ((i + h) % b)) - h for i in range(b)}


def fatten(skel, h):
    t = tau(h)
    assert sorted(u - t[u] for u in t) == list(range(-h, h + 1))
    out = []
    for leg in skel:
        for u in range(-h, h + 1):
            cur, labs = u, []
            for P in leg:
                labs.append(P + cur); cur = t[cur]
            out.append(tuple(labs))
    return out


def to_block(m, legs):
    """add leaves on every free label of [m+1, top]"""
    used = {x for l in legs for x in l}
    top = max(used)
    assert min(used) >= m + 1
    return legs + [(x,) for x in range(m + 1, top + 1) if x not in used]


def skeleton_ok(skel, b):
    labs = sorted(x for l in skel for x in l)
    lens = []
    for l in skel:
        prev, pl = 0, None
        for x in l:
            d = abs(x - prev)
            if pl is not None and d >= pl:
                return False
            lens.append(d); prev, pl = x, d
    return sorted(lens) == labs and all(labs[i + 1] - labs[i] >= b for i in range(len(labs) - 1))


def path_skel(L):
    hi, lo, out = L, 1, []
    for j in range(L):
        if j % 2 == 0:
            out.append(hi); hi -= 1
        else:
            out.append(lo); lo += 1
    return out


def run(MMAX, LPATH, deals):
    tot = 0
    for m in range(0, MMAX + 1):
        for h in range(0, m + 1):
            b = 2 * h + 1; c = m + 1 + h
            fams = {
                'two': ([(2 * c, c)], m - h),
                'three': ([(3 * c, c, 2 * c)], 2 * m + 1 - b),
                'four': ([(3 * c + b, c, 2 * c + b, c + b)], 2 * m + 1 - b),
                'seven': ([(4 * c + 3 * b, c, 3 * c + 3 * b, c + b, 2 * c + 3 * b, c + 2 * b, 2 * c + 2 * b)], 3 * m - 3 * h),
                'eight': ([(4 * c + 4 * b, c, 3 * c + 4 * b, c + b, 2 * c + 4 * b, c + 2 * b, 2 * c + 3 * b, c + 3 * b)], 3 * m - 3 * h),
            }
            c5 = max(c, 2 * b)  # five needs c >= 2b; below c5 - h the free labels are leaves too
            fams['five'] = ([(4 * c5 + 2 * b, c5 + b, 3 * c5 + b, 2 * c5, c5)], 4 * c5 + 2 * b + h - m - 5 * b)
            for L in range(1, LPATH + 1):
                fams[f'path{L}'] = ([tuple(c * x for x in path_skel(L))], (L - 1) * (m - h))
            for name, d in deals.items():
                Nd = sum(len(l) for l in d)
                fams[name] = ([tuple(c * x for x in l) for l in d], (m - h) * (Nd - 1))
            for name, (skel, want_leaves) in fams.items():
                assert skeleton_ok(skel, b), (name, m, h)
                blk = to_block(m, fatten(skel, h))
                err = check_block(m, blk)
                assert err is None, (name, m, h, err)
                nleaves = sum(1 for l in blk if len(l) == 1) - sum(1 for l in skel if len(l) == 1) * b
                assert nleaves == want_leaves, (name, m, h, nleaves, want_leaves)
                tot += 1
    return tot


if __name__ == '__main__':
    MMAX, LPATH = int(sys.argv[1]), int(sys.argv[2])
    # deals of a few spiders (offset-0 blocks) found by the exhaustive search dfs.cpp
    deals = {}
    for spec in [('deal(4,3,2)', [0, 1, 1, 1]), ('deal(5,2,2,2)', [0, 3, 0, 0, 1]), ('deal(6,4,3)', [0, 0, 1, 1, 0, 1])]:
        out = subprocess.run(['./dfs', '0'] + [str(x) for x in spec[1]], capture_output=True, text=True).stdout.split('\n')[0]
        legs = [tuple(int(x) for x in g.split(',')) for g in out[4:].replace('(', '').split(')') if g.strip()]
        assert check_block(0, legs) is None
        deals[spec[0]] = legs
    print('deals used:', deals)
    print('blocks checked from the definition:', run(MMAX, LPATH, deals))
    m, h = 3, 1
    b, c = 3, 5
    print('example four, m=3, b=3:', to_block(m, fatten([(3 * c + b, c, 2 * c + b, c + b)], h)))
