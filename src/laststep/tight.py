# tight.py BMAX: explicit universal lines of F(2; 1, b) (v with two spares, v - c, c - A with one leaf, c - B with b leaves): graceful; which of the
# leaves come off alone or in pairs; and a chain down to one edge found by peeling (single leaves, else pairs), v on slot 0 throughout.
import sys, itertools
sys.setrecursionlimit(10000)
def line(b):
    n = b + 7
    if n % 2: c, B, A, x, sp = n - 1, n - 3, 2, (n - 1) // 2, (n - 2, n - 5)
    else: c, B, A, x, sp = n - 2, n - 3, 1, (n - 2) // 2, (n - 1, n - 4)
    used = {0, c, B, A, x, *sp}
    if len(used) < 7: return None
    E = [(0, c), (c, B), (c, A), (A, x), (0, sp[0]), (0, sp[1])] + [(B, s) for s in range(n) if s not in used]
    return n, E, x, B, sp
def ok(n, E): return sorted(abs(a - b) for a, b in E) == list(range(1, n))
def cut(n, E, S):
    f = lambda s: s - sum(q < s for q in S); return n - len(S), [(f(a), f(b)) for a, b in E if a not in S and b not in S]
def leaves(n, E):
    d = [0] * n
    for a, b in E: d[a] += 1; d[b] += 1
    return [s for s in range(1, n) if d[s] == 1]
def down(n, E, memo):
    if n == 2: return []
    k = tuple(sorted(map(tuple, map(sorted, E))))
    if k in memo: return None
    memo.add(k); lf = leaves(n, E)
    for r in (1, 2):
        for S in itertools.combinations(lf, r):
            c = cut(n, E, S)
            if ok(*c):
                d = down(*c, memo)
                if d is not None: return [S] + d
    return None
def main():
    good = 0; first = None
    for b in range(1, int(sys.argv[1]) + 1):
        L = line(b)
        if not L: print('b', b, 'pattern does not fit'); continue
        n, E, x, B, sp = L
        if not ok(n, E): print('b', b, 'NOT graceful'); continue
        lf = [s for s in leaves(n, E)]; bl = [s for s in lf if (s, ) and any({s, B} == set(e) for e in E)]
        al = [y for y in lf if ok(*cut(n, E, (y,)))]; pr = [(y, z) for y, z in itertools.combinations(lf, 2) if y not in al and z not in al and ok(*cut(n, E, (y, z)))]
        cov = {x: 0, 'B': 0}
        for S in [(y,) for y in al] + pr:
            if down(*cut(n, E, S), set()) is None: continue
            for y in S:
                if y == x: cov[x] = 1
                if y in bl: cov['B'] = 1
        u = all(cov.values()); good += u
        if b <= 12 or not u: print('b', b, 'n', n, 'alone', al, 'pairs', pr, 'UNIVERSAL' if u else 'not universal')
    print('universal and buildable:', good, 'of', sys.argv[1])
if __name__ == "__main__": main()
