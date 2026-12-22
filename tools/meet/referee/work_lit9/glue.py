# glue two alpha lines with v on slot 0 at v (Huang, Kotzig, Rosa 1982, as Theorem 2.33 of arXiv:1403.1564) and test the result from the definition
# usage: glue.py PAIRZERO_BINARY armwords1 armwords2   (arm words comma separated)
import subprocess, sys
def tree(ws):
    E = []; n = 1
    for w in ws:
        p = 0
        for c in w:
            E.append((p, n)); p = n; n += 1
            for _ in range(int(c)): E.append((p, n)); n += 1
    return n, E
def alpha(ws):
    out = subprocess.run([sys.argv[1], '58'] + ws, capture_output=True, text=True).stdout
    if not out.startswith('YES'): raise SystemExit('no line found: ' + out)
    f = list(map(int, out.split(':')[1].split())); n, E = tree(ws)
    k = max(min(f[a], f[b]) for a, b in E)
    assert f[0] == 0 and all(min(f[a], f[b]) <= k < max(f[a], f[b]) for a, b in E)
    return f, k, E
A, B = sys.argv[2].split(','), sys.argv[3].split(',')
f1, k, E1 = alpha(A); f2, _, E2 = alpha(B)
n1, n2 = len(E1), len(E2)
g1 = [k - x if x <= k else n1 + k + 1 - x for x in f1]      # inverse line: v goes to slot k
h = [x if x <= k else x + n2 for x in g1] + [k + x for x in f2[1:]]
E = E1 + [(a if a == 0 else a + n1, b + n1) for a, b in E2]
N = len(E)
ok = sorted(h) == list(range(N + 1)) and sorted(abs(h[a] - h[b]) for a, b in E) == list(range(1, N + 1))
print(N + 1, 'nodes, graceful:', ok, ', v on slot', h[0])
print(' '.join(f'{min(h[a], h[b])}-{max(h[a], h[b])}' for a, b in E))
