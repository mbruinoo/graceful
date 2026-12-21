# chkB.py TREES RESULTS: separate check of bigB's lines: L graceful, v on slot 0, tree right; L and L - y both graceful and par-universal (static peels)
import sys
def graceful(o, E): p = {x: i for i, x in enumerate(o)}; return sorted(abs(p[a] - p[b]) for a, b in E) == list(range(1, len(o)))
def par_u(o, E, v):
    if not graceful(o, E): return False
    A = {}; [(A.setdefault(a, []).append(b), A.setdefault(b, []).append(a)) for a, b in E]; lv = [y for y in A if len(A[y]) == 1 and y != v]
    cut = lambda S: graceful([x for x in o if x not in S], [e for e in E if not S & set(e)])
    return all(any(cut({y}) or any(cut({y, z}) for z in lv if z != y) for y in lv if A[y][0] == w) for w in {A[y][0] for y in lv} - {v})
if __name__ == '__main__':
    T = [l.split() for l in open(sys.argv[1])]; ok = bad = n = 0
    for l in open(sys.argv[2]):
        n += 1; f = l.split()
        if 'UNIVERSAL' not in f: continue
        t = T[int(f[0])]; v, y = int(t[0]), int(t[1]); E = [tuple(map(int, e.split('-'))) for e in t[2:]]; o = [int(x) for x in f[-1].strip(',').split(',')]
        g = o[0] == v and sorted(o) == list(range(len(E) + 1)) and par_u(o, E, v) and par_u([x for x in o if x != y], [e for e in E if y not in e], v); ok += g; bad += not g
    print(sys.argv[2], 'trees', n, 'found and re-checked', ok, 'bad', bad)
