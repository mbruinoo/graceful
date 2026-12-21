#!/usr/bin/env python3
"""qcheck.py CLASS RULE LEGS..: independent exhaustive check (no code shared with chain.cpp / op.cpp) that a spider S(LEGS) has, or has not, a chain of
graceful lines, one or two leaves at a time, on which RULE holds from 2 dots up to the whole tree.   CLASS T (single inserts), A (also two leaves at once, on dots
already there), P (also two at once where the second hangs on the first: not part of class A in the README).
RULE Q: on every line a dot with the most dots still missing below it stands on an end.   Qq: Q, or its turned-over twin (common gap, and such a dot on the length-1 bracket).
RULE none: no condition (small trees only).      python3 qcheck.py A Q 4 12 12
Everything is done on tuples: a line is a tuple of dots; a new line is accepted if its bracket lengths are exactly 1..m-1.
A line is stored as (leg, distance from the centre), up to exchanging equal legs and up to reflection."""
import sys, itertools
cls, rule, legs = sys.argv[1], sys.argv[2], sorted(map(int, sys.argv[3:])); k = len(legs)
C = (-1, 0); N = sum(legs) + 1
def nb(v): return [(i, 1) for i in range(k)] if v == C else [C if v[1] == 1 else (v[0], v[1] - 1)] + ([(v[0], v[1] + 1)] if v[1] < legs[v[0]] else [])
NB = {v: nb(v) for v in [C] + [(i, d) for i in range(k) for d in range(1, legs[i] + 1)]}
def below(y, p): return 1 + sum(below(z, y) for z in NB[y] if z != p)
W = {(y, v): below(y, v) for v in NB for y in NB[v]}
def graceful(L):
    pos = {v: i for i, v in enumerate(L)}; seen = [0] * len(L)
    for v in L:
        for y in NB[v]:
            if y in pos and pos[v] < pos[y]:
                d = pos[y] - pos[v]
                if seen[d]: return False
                seen[d] = 1
    return True
def holds(L):
    if rule == 'none': return True
    S = set(L); dem = [sum(W[y, v] for y in NB[v] if y not in S) for v in L]; m = max(dem)
    if dem[0] == m or dem[-1] == m: return True
    if rule == 'Q': return False
    pos = {v: i for i, v in enumerate(L)}; br = [(min(pos[v], pos[y]), max(pos[v], pos[y])) for v in L for y in NB[v] if y in S]
    return max(a for a, b in br) < min(b for a, b in br) and any(b - a == 1 and m in (dem[a], dem[b]) for a, b in br)
eq = [p for p in itertools.permutations(range(k)) if all(legs[p[i]] == legs[i] for i in range(k))]
def canon(L): return min(min(M, M[::-1]) for p in eq for M in [tuple(C if v == C else (p[v[0]], v[1]) for v in L)])
def nexts(L):
    S = set(L); fr = [y for v in L for y in NB[v] if y not in S]
    for y in fr:
        for g in range(len(L) + 1):
            M = L[:g] + (y,) + L[g:]
            if graceful(M): yield M
    if cls in 'AP':
        for y in fr:
            for z in [z for z in fr if z > y] + ([z for z in NB[y] if z not in S] if cls == 'P' else []):
                for g in range(len(L) + 1):
                    M = L[:g] + (y,) + L[g:]
                    for h in range(len(M) + 1):
                        P = M[:h] + (z,) + M[h:]
                        if graceful(P): yield P
lev = {2: {canon((a, b)) for a in NB for b in NB[a] if holds((a, b))}}; out = []
for m in range(2, N):
    for L in lev.get(m, ()):
        for M in nexts(L):
            if holds(M): lev.setdefault(len(M), set()).add(canon(M))
    out.append(len(lev.get(m, ()))); lev.pop(m, None)
print(cls, rule, 'S(%s)' % ','.join(map(str, legs)), N, 'dots: lines per size', out, '->', len(lev.get(N, ())), 'full lines', 'CHAIN' if lev.get(N) else 'NONE')
