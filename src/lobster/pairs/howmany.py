#!/usr/bin/env python3
# howmany.py N K: over lobsters with K spine nodes and at most N nodes, the most non-bare branches some spine node has, among those with an alpha-labelling.
import sys, subprocess, os, itertools, collections
N = int(sys.argv[1]); K = int(sys.argv[2])
Ls = []
def rec(L, s, n):
    Ls.append(L)
    for j in range(s, N):
        if n + j + 1 <= N - (K - 1): rec(L + str(j), j, n + j + 1)
rec('', 0, 1)
size = lambda L: 1 + sum(int(c) + 1 for c in L)
W = []
def words(pre, n):
    if len(pre) == K:
        if pre <= pre[::-1]: W.append(pre)
        return
    for L in Ls:
        if n + size(L) + (K - len(pre) - 1) <= N: words(pre + [L], n + size(L))
words([], 0)
out = subprocess.run([os.path.join(os.path.dirname(os.path.abspath(__file__)), 'met'), '3000000'], input='\n'.join('|'.join(L or '-' for L in w) for w in W) + '\n', capture_output=True, text=True).stdout
T = collections.defaultdict(lambda: [0, 0, 0, []])
for l in out.splitlines():
    w = l.split()[0]; r = l.split()[-1]
    prof = tuple(sum(c not in '0-' for c in L) for L in w.split('|'))
    t = T[tuple(sorted([prof, prof[::-1]])[1])]
    if '1' in r: t[0] += 1; t[3].append(w)
    elif '?' in r: t[2] += 1
    else: t[1] += 1
print('words', len(W))
print('non-bare branches at each spine node : with alpha, without, undecided, a largest example')
for k in sorted(T):
    t = T[k]; print(k, t[0], t[1], t[2], max(t[3], key=len) if t[3] else '')
