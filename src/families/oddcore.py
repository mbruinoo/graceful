"""Section 6 dead end (exploration only): for b = a+1, start from B, zigzag(A, w, p1..pL), y0
(B on slot 0 hung on w, y0 on the top hung on B), then look for a two-leaf steps (x_t on A, y_t on B) at any slots.
Extra y's could then follow by end inserts on the top.  Prints the number of slot sequences that work.
Usage: python3 oddcore.py A L1,L2,...   (e.g. python3 oddcore.py 1 1,4,7,10,13,16,19,25)"""
import sys
def grace(line, edges):
    pos = {v: i for i, v in enumerate(line)}
    Ls = sorted(abs(pos[u] - pos[v]) for u, v in edges if u in pos and v in pos)
    return Ls == list(range(1, len(line)))
def zz(Q):
    M = len(Q); line = [None] * M
    for i, q in enumerate(Q): line[i // 2 if i % 2 == 0 else M - 1 - i // 2] = q
    return line
def run(a, L):
    Q = ['A', 'w'] + ['p%d' % i for i in range(1, L + 1)]
    edges = [('A', 'w'), ('B', 'w'), ('w', 'p1')] + [('p%d' % i, 'p%d' % (i + 1)) for i in range(1, L)] + [('B', 'y0')]
    line = ['B'] + zz(Q) + ['y0']; assert grace(line, edges)
    res = []
    def dfs(line, t, hist):
        if t > a: res.append(hist); return
        x, y = 'x%d' % t, 'y%d' % t
        e2 = edges + [('A', 'x%d' % s) for s in range(1, t + 1)] + [('B', 'y%d' % s) for s in range(1, t + 1)]
        m = len(line)
        for s1 in range(m + 2):
            for s2 in range(m + 2):
                if s1 == s2: continue
                nl = list(line)
                for v, s in sorted([(x, s1), (y, s2)], key=lambda z: z[1]): nl.insert(s, v)
                if grace(nl, e2): dfs(nl, t + 1, hist + [(s1, s2)])
    dfs(line, 1, [])
    return res
if __name__ == "__main__":
    for L in [int(z) for z in sys.argv[2].split(',')]:
        r = run(int(sys.argv[1]), L); print("L", L, len(r), r[:4])
