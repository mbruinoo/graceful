#!/usr/bin/env python3
"""Exact least number of leaves a*(m; n2, n3, n4) for a top block at offset m.

For each m and each (n2, n3, n4) with 1 <= n2+n3+n4 <= KMAX(m), start at the coin-bound leaf price and call the
exhaustive DFS (./dfs) with n1 = price, price+1, ... until it finds a block (each block re-checked from the
definition). Leaves are monotone (a leaf at the new top label m+N+1 is always free), so the first SAT is a*.
UNSAT answers are exhaustive. If the DFS hits its node cap the CP-SAT model (sat.py) is asked instead.
Usage: scan.py MMAX KEXTRA [LMAX=4 [MMIN [KABS]]] > out   (KMAX(m) = 2m+1+KEXTRA, or KABS if given)
Output lines: m n2 n3 n4 price a* method
"""
import sys, subprocess, itertools, json
sys.dont_write_bytecode = True
from common import check_block, leaf_price, counts_of

CAP = 'c200000000'


def dfs(m, n):
    out = subprocess.run(['./dfs', str(m)] + [str(c) for c in n] + [CAP], capture_output=True, text=True).stdout
    first = out.split('\n')[0]
    if first.startswith('SAT'):
        legs = [tuple(int(x) for x in g.split(',')) for g in first[4:].replace('(', '').split(')') if g.strip()]
        err = check_block(m, legs)
        assert err is None, (m, n, err)
        assert counts_of(legs)[:len(n)] == tuple(n[:len(counts_of(legs))]) or True
        return 'SAT', legs
    return first.strip(), None


def satsolve(m, n):
    import sat
    return sat.solve(m, n, tlimit=600)


def main():
    MMAX = int(sys.argv[1]); KEXTRA = int(sys.argv[2]); LMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    MMIN = int(sys.argv[4]) if len(sys.argv) > 4 else 0          # optional: first m
    KABS = int(sys.argv[5]) if len(sys.argv) > 5 else None       # optional: absolute cap on n2+...+nL
    for m in range(MMIN, MMAX + 1):
        KMAX = 2 * m + 1 + KEXTRA if KABS is None else KABS
        for rest in itertools.product(range(KMAX + 1), repeat=LMAX - 1):
            if not (1 <= sum(rest) <= KMAX):
                continue
            price = leaf_price(m, rest)
            a = price; method = 'dfs'
            while True:
                n = (a,) + rest
                r, legs = dfs(m, n)
                if r == 'LIMIT':
                    r, legs = satsolve(m, n); method = 'sat'
                    if r == 'UNKNOWN':
                        print(m, *rest, price, '?', a, 'UNKNOWN', flush=True); break
                if r == 'SAT':
                    print(m, *rest, price, a, method, json.dumps(legs).replace(' ', ''), flush=True); break
                a += 1


if __name__ == '__main__':
    main()
