"""Exchange / monotonicity tests on the board, from a dump of ./prefix n n-2 dumpfile.
For reachable used-sets S, S' at the same depth with S' = S - {c} + {c'}, c' = c moved one
cell toward its nearer end (outward), compare
  T(S)  = trees built so far by plays reaching S        (prefix trees)
  F(S)  = final trees of complete plays through S
Usage: python3 exchange.py dumpfile n"""
import sys
from collections import defaultdict
fn, n = sys.argv[1], int(sys.argv[2]); m = n - 1
T = {}; F = {}; live = {}; canon = {}
for line in open(fn):
    p = line.split()
    if p[0] == 'T': canon[int(p[1])] = p[2]
    elif p[0] == 'J':
        S = int(p[2]); T[S] = set(map(int, p[4:])); live[S] = int(p[3])
    elif p[0] == 'F':
        F[int(p[1])] = set(map(int, p[2:]))
def depth(c): return min(c, m - c)
def cells(S): return [c for c in range(m + 1) if S >> c & 1]
stats = defaultdict(lambda: [0, 0, 0, 0, 0, 0, 0])  # pairs, T sub, T sup, T eq, F sub, F sup, |T|<=|T'|
examples = {}
for S in T:
    j = bin(S).count('1') - 2
    for c in cells(S):
        if c in (0, m): continue
        d = depth(c)
        c2 = c - 1 if c <= m - c else c + 1     # one step toward the nearer end
        if c == m - c: continue                  # middle cell: ambiguous direction
        if S >> c2 & 1: continue
        S2 = S & ~(1 << c) | (1 << c2)
        if S2 not in T: continue
        st = stats[j]; st[0] += 1
        a, b = T[S], T[S2]
        if a <= b: st[1] += 1
        elif ('Tsub', j) not in examples: examples[('Tsub', j)] = (S, S2, len(a), len(b), len(a - b))
        if a >= b: st[2] += 1
        if a == b: st[3] += 1
        fa, fb = F.get(S, set()), F.get(S2, set())
        if fa <= fb: st[4] += 1
        elif ('Fsub', j) not in examples: examples[('Fsub', j)] = (S, S2, len(fa), len(fb), len(fa - fb))
        if fa >= fb: st[5] += 1
        if len(a) <= len(b): st[6] += 1
def pic(S): return ''.join('#' if S >> c & 1 else '.' for c in range(m + 1))
print("n=%d  pairs S -> S' (one used cell moved one step outward), same depth j" % n)
print(" j  pairs  T(S)<=T(S')  T(S)>=T(S')  equal  F(S)<=F(S')  F(S)>=F(S')  |T(S)|<=|T(S')|")
for j in sorted(stats):
    s = stats[j]; print("%2d %6d %11d %12d %6d %12d %12d %14d" % (j, *s))
for k in sorted(examples, key=lambda x: (x[1], x[0])):
    S, S2, la, lb, ex = examples[k]
    print("first failure of %s at j=%d: S=%s S'=%s |.|=%d,%d, %d not contained" % (k[0], k[1], pic(S), pic(S2), la, lb, ex))
