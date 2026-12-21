"""Independent exhaustive check (no code shared with csearch.cpp): does T(a,b,L) have a build chain (single and
two-leaf gap inserts from one edge, graceful at every step) whose final line has B on an end slot?
Breadth-first over all reachable lines by size; the leaves of A (and of B) are interchangeable, so they are stored
as 'x' ('y').  Prints the number of reachable lines per size and the answer.
Usage: python3 endcheck.py a b L"""
import sys
def run(a, b, L):
    par = {'A': 'w', 'B': 'w', 'p1': 'w'}
    for i in range(2, L + 1): par['p%d' % i] = 'p%d' % (i - 1)
    n = 3 + L + a + b
    cnt = {'x': a, 'y': b}; hub = {'x': 'A', 'y': 'B'}
    def parent(v): return hub[v] if v in hub else par.get(v)
    names = ['A', 'B', 'w'] + ['p%d' % i for i in range(1, L + 1)]
    def graceful(line):
        pos = {}
        for i, v in enumerate(line):
            if v not in hub: pos[v] = i
        seen = set()
        for i, v in enumerate(line):
            p = parent(v)
            if p is None or p not in pos: continue
            dlen = abs(pos[p] - i)
            if dlen in seen: return False
            seen.add(dlen)
        return len(seen) == len(line) - 1
    def placeable(line):
        s = set(line); out = []
        for v in names:
            if v not in s and parent(v) in s: out.append(v)
        for c in 'xy':
            if line.count(c) < cnt[c] and hub[c] in s: out.append(c)
        return out
    level = set()
    for v in names:                                   # starting edges (each edge both ways)
        p = parent(v)
        if p: level.add((v, p)); level.add((p, v))
    if a: level.add(('A', 'x')); level.add(('x', 'A'))
    if b: level.add(('B', 'y')); level.add(('y', 'B'))
    level = {l for l in level if graceful(l)}
    sizes = {}
    while level:
        m = len(next(iter(level))); sizes[m] = len(level)
        if m == n:
            return sizes, any(l[0] == 'B' or l[-1] == 'B' for l in level)
        nxt = {}
        for line in level:
            cand = placeable(line)
            for v in cand:                            # single inserts
                for g in range(m + 1):
                    nl = line[:g] + (v,) + line[g:]
                    if graceful(nl): nxt.setdefault(m + 1, set()).add(nl)
            for i in range(len(cand)):                # two-leaf inserts (both on old vertices)
                for j in range(i, len(cand)):
                    u, v = cand[i], cand[j]
                    if u == v and (u not in hub or line.count(u) + 2 > cnt[u]): continue
                    for g1 in range(m + 2):
                        for g2 in range(m + 2):
                            if g1 == g2: continue
                            nl = list(line)
                            for z, g in sorted([(u, g1), (v, g2)], key=lambda t: t[1]): nl.insert(g, z)
                            nl = tuple(nl)
                            if graceful(nl): nxt.setdefault(m + 2, set()).add(nl)
        # process sizes in order: merge the m+1 set into the next round, keep m+2 for later
        for k, v in nxt.items(): carry.setdefault(k, set()).update(v)
        level = carry.pop(min(carry), set()) if carry else set()
    return sizes, False
carry = {}
if __name__ == "__main__":
    a, b, L = map(int, sys.argv[1:4])
    sizes, ok = run(a, b, L)
    print("T(%d,%d,%d): reachable lines by size %s; chain ending with B on an end: %s" % (a, b, L, sizes, ok))
