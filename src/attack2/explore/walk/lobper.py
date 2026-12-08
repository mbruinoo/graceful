# Periodic leafy lobsters: does a one-run lazy walk build them (any X among first 3 spine vertices, r, Ds, prio)?
import sys
from walk import build, PRIOS
def lobster(S, p, lS, lP, end=True):
    adj = {}; nxt = [0]
    def new():
        v = nxt[0]; nxt[0] += 1; adj[v] = []; return v
    def link(a, b): adj[a].append(b); adj[b].append(a)
    spine = [new() for _ in range(S)]
    for i in range(S - 1): link(spine[i], spine[i + 1])
    for v in spine:
        for _ in range(lS): link(v, new())
        for _ in range(p):
            q = new(); link(v, q)
            for _ in range(lP): link(q, new())
    return adj, spine
def anyb(adj, Xs):
    for X in Xs:
        for r in range(2, (len(adj[X]) + 1) // 2 + 1):
            for Ds in range(2 * r - 1, len(adj[X]) + 1):
                for pr in PRIOS:
                    if build(adj, X, Ds, r, pr, verify=False)[0] == 'ok':
                        assert build(adj, X, Ds, r, pr)[0] == 'ok'; return (X, r, Ds, pr)
    return None
if __name__ == '__main__':
  for p in (1, 2):
      for S in (4, 8, 16):
        rows = []
        for lS in range(1, 9):
            row = ''
            for lP in range(1, 9):
                adj, sp = lobster(S, p, lS, lP)
                row += 'Y' if anyb(adj, sp[:3]) else '.'
            rows.append(row)
        print(f'p={p} spine={S}: rows lS=1..8, columns lP=1..8'); print('   ' + '\n   '.join(rows))
