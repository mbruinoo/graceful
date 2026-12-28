#!/usr/bin/env python3
# bare.py N: the rule "two more bare leaves at a spine node that already has c" by c, on all words with at most N nodes (1 to 3 spine nodes).
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'scan.py')).read().split("if __name__")[0])
import collections
cs = [c for c in cases if c[0] == 'add2x0' and c[1] >= 2]
solve([word(c[2]) for c in cs]); solve([word(c[4]) for c in cs])
T = collections.defaultdict(lambda: collections.Counter())
for name, c, W, i, V in cs:
    A, B, one, r = met[word(W)]; A2, B2, o2, r2 = met[word(V)]
    if '1' not in r: continue
    dA, dB = A2 - A, B2 - B; bad = collections.Counter()
    for p in range(A):
        for q in range(B):
            if r[p * B + q] != '1': continue
            for k, P, Q in (('same', [p], [q]), ('two', [p, p + dA], [q, q + dB]), ('window', range(p, p + dA + 1), range(q, q + dB + 1))):
                if not any(r2[x * (1 if one else B2) + (0 if one else y)] == '1' for x in P for y in ([0] if one else Q)): bad[k] += 1
    t = T[c]; t['cases'] += 1
    for k in bad: t[k] += 1
    if '1' not in r2: t['noalpha'] += 1
print('already cases lose_same lose_two lose_window larger_has_no_alpha')
for c in sorted(T):
    t = T[c]; print(c, t['cases'], t['same'], t['two'], t['window'], t['noalpha'])
