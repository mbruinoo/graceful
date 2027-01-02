#!/usr/bin/env python3
"""F6 with no pile in W: does the last sub-case (push nothing, a child of a top node is the tuner) exist?
Enumerates the way only: x0=v,...,x_{m-1}=z, x_m=q; ch[i] = number of off-way children (0,1,2 at tops; 0 or 1 at lows, F1/F3)."""
import itertools
found = 0; total = 0
for m in range(1, 16, 1):
    top = [(m-i) % 2 == 1 for i in range(m)]
    z = m-1
    for ch in itertools.product(*[([0] if i == z else [0, 1, 2]) if top[i] else [0, 1] for i in range(m)]):
        if ch[0] == 0: continue
        W = [(ch[i] % 2 == 1 if i == 0 else ch[i] % 2 == 0) and i != z for i in range(m)]
        c = lambda k: sum(W[j] for j in range(k, m, 2)) % 2          # x_k, x_{k+2}, ...
        # i of a low node = its place on the way plus the odd top nodes between it and q (pushed in the F rows)
        bad = False; lows = [x for x in range(m) if not top[x] and ch[x]]
        for x in lows:
            j = (m-x)//2; i = j+sum(1 for t in range(x+1, m) if top[t] and ch[t] % 2)
            if i % 2: bad = True                                      # would be F3
            elif c(x+1) != 1: print('i = 1+c fails', m, ch, x); raise SystemExit
        if bad or not lows: continue
        total += 1
        N = (sum(W)+1) % 2
        S = sum((i//2 if i % 2 == 0 else N-i//2) for i in range(m) if W[i]) % 2
        tops = [x for x in range(m) if top[x] and ch[x]]
        for y in lows:                                                # y = the parent of the deep child
            if S ^ c(y+1) == 0: continue
            if any(c(x+1) for x in range(m) if ch[x] and x != y): continue
            if S == 0 and tops: found += 1; print('last sub-case: m', m, 'children from v', ch, 'parent of y at', y)
            elif S: print('falls through', m, ch, y)
        if found > 3: raise SystemExit
print('ways looked at', total, 'last sub-case found', found)
