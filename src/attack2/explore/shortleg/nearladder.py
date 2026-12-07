#!/usr/bin/env python3
"""Check Lemma NL on every block (tbl -p) at m=1, k=3, legs >= 2, N in range: every leg is a zigzag, and the coin word
(ranks 1..N) is the ladder 4^H 3^E 1^O 0^(H+E) or differs from it by exactly one of the swaps alpha (4,3)->(3,4) at ranks
H,H+1 or beta (1,0)->(0,1) at ranks H+E+O, H+E+O+1."""
import sys, subprocess, re
sys.dont_write_bytecode = True
def parts(n, k, lo):
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(lo, n // k + 1):
        for r in parts(n - a, k - 1, a): yield (a,) + r
N0, N1 = int(sys.argv[1]), int(sys.argv[2]); m = 1; cnt = {'ladder': 0, 'alpha': 0, 'beta': 0}; bad = 0
for N in range(N0, N1 + 1):
    for ls in parts(N, 3, 2):
        out = subprocess.run(['./tbl', '1'] + list(map(str, ls)) + ['-p'], capture_output=True, text=True).stdout
        for line in out.splitlines():
            legs = [tuple(map(int, g.split(','))) for g in re.findall(r'\(([\d,]+)\)', line)]
            if not legs: continue
            w = {}
            for leg in legs:
                for j, x in enumerate(leg):
                    if j == 0: w[x] = 0 if leg[1] < x else 2
                    elif j == len(leg) - 1: w[x] = 3 if leg[j-1] > x else 1
                    else:
                        a, b = leg[j-1], leg[j+1]
                        w[x] = 4 if (a > x and b > x) else (0 if (a < x and b < x) else 2)
            word = [w[v] for v in range(m + 1, m + N + 1)]
            E = sum(len(l) % 2 == 0 for l in legs); O = 3 - E; H = (N - 3 - E) // 2
            lad = [4] * H + [3] * E + [1] * O + [0] * (H + E)
            al = lad[:]; al[H-1], al[H] = 3, 4
            be = lad[:]; be[H+2], be[H+3] = 0, 1
            if word == lad: cnt['ladder'] += 1
            elif word == al and E > 0 and O > 0: cnt['alpha'] += 1
            elif word == be and E > 0 and O > 0: cnt['beta'] += 1
            else: bad += 1; print('BAD', line.strip(), word)
print('N', N0, '..', N1, cnt, 'violations', bad)
