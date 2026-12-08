# Uniform spiders: centre (beta leaves), k legs of h inner vertices, every leg vertex s leaves.
# Does the lazy builder (walk.py) with a star seed at the centre build it in one run, for some r, Ds, prio?
import sys
from walk import build, PRIOS
def spider(beta, k, h, s):
    adj = {0: []}; nxt = 1
    def add(a):
        nonlocal nxt
        b = nxt; nxt += 1; adj[b] = []; adj[a].append(b); adj[b].append(a); return b
    for _ in range(beta): add(0)
    for _ in range(k):
        p = 0
        for _ in range(h):
            p = add(p)
            for _ in range(s): add(p)
    return adj
def any_build(adj, X=0, prios=PRIOS):
    for r in range(2, (len(adj[X]) + 1) // 2 + 1):
        for Ds in range(2 * r - 1, len(adj[X]) + 1):
            for p in prios:
                res, _ = build(adj, X, Ds, r, p, verify=False)
                if res == 'ok':
                    assert build(adj, X, Ds, r, p)[0] == 'ok'
                    return (r, Ds, p)
    return None
if __name__ == '__main__':
    for k in [3, 4, 5, 6, 7]:
        for h in [1, 2, 3, 5]:
            for s in [1, 2, 3]:
                row = []
                for beta in [1, 2, 4, 8, 16, 32]:
                    f = any_build(spider(beta, k, h, s))
                    row.append('Y' if f else '.')
                print(f'k={k} h={h} s={s}  beta 1,2,4,8,16,32: {"".join(row)}')
