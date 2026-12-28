#!/usr/bin/env python3
# one.py N J: one spine node (diameter at most 4), branches of 0..J leaves, at most N nodes: which have an alpha-labelling.
import sys, subprocess, os, collections
N = int(sys.argv[1]); J = int(sys.argv[2])
W = []
def rec(L, s, n):
    if L: W.append(L)
    for j in range(s, J + 1):
        if n + j + 1 <= N: rec(L + str(j), j, n + j + 1)
rec('', 0, 1)
out = subprocess.run([os.path.join(os.path.dirname(os.path.abspath(__file__)), 'met'), '3000000'], input='\n'.join(W) + '\n', capture_output=True, text=True).stdout
T = collections.defaultdict(lambda: [0, 0, 0, []])
for l in out.splitlines():
    w, n, A, B, one, r = l.split(); k = sum(c != '0' for c in w); t = T[k]
    if '1' in r: t[0] += 1; t[3].append(w)
    elif '?' in r: t[2] += 1
    else: t[1] += 1
for k in sorted(T):
    t = T[k]; print('non-bare branches %d: alpha %d, no alpha %d, undecided %d' % (k, t[0], t[1], t[2]), ' e.g. with alpha: ' + ' '.join(sorted(t[3], key=len)[-6:]) if t[3] else '')
