#!/usr/bin/env python3
"""The hand arguments of section 7 (five trees), checked by listing.  For each tree: all ways to give places to the inner
nodes (and to the leaves that end a leg) that satisfy the count; how many also have different sums; and how many of these
can still make the sums 0 to 3 and the four largest, when the fork leaves may take any free places."""
from itertools import permutations
T = {'0PL': ('sth', 3, 'ucl', 5, 'su tu hu sc hl', 't'), '0CL': ('sth', 3, 'uc', 6, 'su tu hu sc', 'th'), 'LCL': ('sth', 3, 'u', 7, 'su tu hu', 'sth'),
     '00CL': ('cuht', 4, 'vw', 6, 'cv uv uw hw tw', 'ht'), '0PCL': ('cluht', 5, 'vpw', 7, 'cv uv up lp uw hw tw', 'ht')}
for name, (A, a, B, b, E, F) in T.items():
    E = E.split(); deg = {x: sum(x in e for e in E) + 2 * (x in F) for x in A + B}; n = a + b; res = []
    for pa in permutations(range(a), len(A)):
        for pb in permutations(range(b), len(B)):
            f = {**dict(zip(A, pa)), **dict(zip(B, pb))}
            if sum((deg[x] - 1) * f[x] for x in f) == (a - 1) * (b - 1): res.append((f, pb))
    diff = [(f, pb, s) for f, pb in res for s in [[f[x] + f[y] for x, y in E]] if len(set(s)) == len(s)]
    def possible(f, pb, s):
        for m in (0, 1, 2, 3, n - 5, n - 4, n - 3, n - 2):
            if m not in s and not any(0 <= m - f[x] < b and m - f[x] not in pb for x in F): return False
        # the leaves of the forks, all of them
        free = [y for y in range(b) if y not in pb]
        def rec(i, used, free):
            if i == 2 * len(F): return True
            return any(rec(i + 1, used | {f[F[i // 2]] + y}, [z for z in free if z != y]) for y in free if f[F[i // 2]] + y not in used)
        return rec(0, set(s), free)
    print(f'{name}: {n} nodes, {len(res)} placements satisfy the count, {len(diff)} with different sums, {sum(possible(*d) for d in diff)} can be completed')
    assert not any(possible(*d) for d in diff)
