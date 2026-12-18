# zerograce.py < instances : does T have ANY graceful labelling with label 0 on r? (backtracking on lengths, small n)
import sys
def has(n, adj, r):
    m = n - 1; lab = {r: 0}; used = {0}; usedL = set()
    order = []; seen = {r}; q = [r]
    while q:
        u = q.pop(0)
        for y in adj[u]:
            if y not in seen: seen.add(y); order.append((y, u)); q.append(y)
    def go(i):
        if i == len(order): return True
        y, p = order[i]
        for z in range(m + 1):
            if z in used: continue
            L = abs(z - lab[p])
            if L == 0 or L in usedL: continue
            lab[y] = z; used.add(z); usedL.add(L)
            if go(i + 1): return True
            used.discard(z); usedL.discard(L); del lab[y]
        return False
    return go(0)
for line in sys.stdin:
    p = line.split(); tag, r = p[0], int(p[1]); ed = list(map(int, p[2:])); n = max(ed) + 1
    adj = {i: [] for i in range(n)}
    for i in range(0, len(ed), 2): adj[ed[i]].append(ed[i+1]); adj[ed[i+1]].append(ed[i])
    print(tag, r, 'zero-graceful' if has(n, adj, r) else 'NO-graceful-with-0', ' '.join(p[2:]))
