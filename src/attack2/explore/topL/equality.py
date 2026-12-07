#!/usr/bin/env python3
"""Equality case k = 2m+1, k legs of length L.  Reads every block printed by `./tbl m -eq L k -p`
and checks from the definition:
  (a) each block is valid (independent checker);
  (b) every leg is a zigzag  x1 > x2 < x3 > ... ;
  (c) the rank structure forced by the weight argument: interior valleys are the H smallest labels,
      the last labels are the next k, everything else (peaks, x1) above;
  (d) counts the band blocks (position j fills one band of width k) and compares with #CP(m,0)^(L-1).
Usage: equality.py m L
"""
import sys, subprocess, itertools
sys.dont_write_bytecode = True
from sat import check_block


def ncp(m):
    """#CP(m,0): permutations s of 1..n (n=2m+1) with i+s(i) exactly [n+1-m, n+1+m]."""
    n = 2 * m + 1
    c = n + 1
    want = set(range(c - m, c + m + 1))
    return sum(1 for s in itertools.permutations(range(1, n + 1))
               if {i + 1 + s[i] for i in range(n)} == want)


def main():
    m, L = int(sys.argv[1]), int(sys.argv[2])
    k = 2 * m + 1
    out = subprocess.run(['./tbl', str(m), '-eq', str(L), str(k), '-p'], capture_output=True, text=True).stdout
    blocks = []
    for line in out.splitlines():
        if line.startswith('COUNT'):
            total = int(line.split()[1])
            continue
        legs = [tuple(map(int, t.strip('()').split(','))) for t in line.split()]
        blocks.append(legs)
    assert len(blocks) == total
    H = k * ((L + 1) // 2 - 1)
    band = 0
    for legs in blocks:
        assert check_block(m, legs) is None
        for leg in legs:
            for j in range(1, L):
                assert (leg[j] < leg[j - 1]) == (j % 2 == 1), ("not zigzag", leg)
        valleys = sorted(leg[j] for leg in legs for j in range(1, L - 1, 2))
        lasts = sorted(leg[-1] for leg in legs)
        assert valleys == list(range(m + 1, m + 1 + H)), "valleys"
        assert lasts == list(range(m + 1 + H, m + 1 + H + k)), "lasts"
        isband = True
        for j in range(L):
            col = sorted(leg[j] for leg in legs)
            if col[-1] - col[0] != k - 1:
                isband = False
        band += isband
    c = ncp(m)
    print(f"m={m} L={L} k={k}: blocks={total}, all zigzag with forced ranks; band blocks={band}; "
          f"#CP(m,0)={c}, #CP^(L-1)={c ** (L - 1)}")


if __name__ == '__main__':
    main()
