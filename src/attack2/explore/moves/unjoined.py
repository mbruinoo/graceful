# Two families of exchange neighbours that no jump joins at n <= 9; test them at larger n.
#  (i)  spider with legs 2,2,1,...,1  <->  spider with legs 3,1,...,1   (move the end leaf of one 2-leg onto the other)
#  (ii) double stars: centres of degree (a, b) <-> (a+1, b-1)
import sys, itertools
from collections import defaultdict
def cls(pos, n):
    m = n - 1; adj = defaultdict(list)
    for d in range(1, m + 1): a = pos[d - 1]; adj[a].append(a + d); adj[a + d].append(a)
    if len(adj) < n: return None
    seen = {0}; st = [0]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    if len(seen) < n: return None
    deg = sorted((len(adj[v]) for v in adj), reverse=True); inner = [v for v in adj if len(adj[v]) > 1]
    if len(inner) == 2: return ('ds', deg[0], deg[1])
    if len(inner) == 3 and deg[1] == 2 and deg[2] == 2 and deg[0] >= 3:
        two = [v for v in inner if len(adj[v]) == 2]
        return ('sp3',) if two[1] in adj[two[0]] else ('sp22',)
    return ('other',)
for n in range(6, int(sys.argv[1]) + 1):
    m = n - 1; fib = defaultdict(list)
    for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
        c = cls(pos, n)
        if c and c[0] != 'other': fib[c].append(pos)
    def joined(A, B):
        S = set(fib[B]); k = 0
        for p in fib[A]:
            for d in range(m):
                for q in range(n - d - 1):
                    if q != p[d] and p[:d] + (q,) + p[d + 1:] in S: k += 1
        return k
    out = [f"spider 2,2,1.. ({len(fib[('sp22',)])} placements) <-> spider 3,1.. ({len(fib[('sp3',)])}): {joined(('sp22',), ('sp3',))} jumps"]
    for a in range(n - 2, n // 2 - 1, -1):
        b = n - a
        if b - 1 >= 2 and a + 1 >= b - 1 and ('ds', a, b) in fib: out.append(f"double star ({a+1},{b-1}) [{len(fib[('ds', a+1, b-1)])}] <-> ({a},{b}) [{len(fib[('ds', a, b)])}]: {joined(('ds', a, b), ('ds', a + 1, b - 1))} jumps")
    print(f"n={n}: " + "; ".join(out), flush=True)
