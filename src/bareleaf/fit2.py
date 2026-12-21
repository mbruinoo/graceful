# fit2.py FILE [STEP]: like fit.py for a stem of any length: star or hook with one leaf on A; prints par-universal lines whose named dots move affinely with b, and whether A's leaf peels alone
import sys, re, collections
def adjc(E):
    A = {}
    for p, q in E: A.setdefault(p, []).append(q); A.setdefault(q, []).append(p)
    return A
def cutok(E, y):
    f = lambda s: s - (s > y); R = [abs(f(p) - f(q)) for p, q in E if y not in (p, q)]; return sorted(R) == list(range(1, len(R) + 1))
if __name__ == '__main__':
    Pos = collections.defaultdict(set)
    for l in open(sys.argv[1]):
        if ' orb ' in l: t = l.split()[0]; b = max(len(x) // 2 for x in re.findall(r'(?:\(\))+', t)); continue
        E = [tuple(map(int, e.split('-'))) for e in l.split()]; A = adjc(E); lf = lambda x: len(A[x]) == 1; path = [0]; c = next(x for x in A[0] if not lf(x)); path.append(c)
        while sum(not lf(x) for x in A[path[-1]]) == 2: path.append(next(x for x in A[path[-1]] if not lf(x) and x != path[-2]))
        c = path[-1]; r = [x for x in A[c] if x != path[-2]]; a = next(x for x in r if len(A[x]) == 2); o = next(x for x in r if x != a); x = next(q for q in A[a] if q != c); hook = 'hook' in sys.argv
        if hook: e = next(q for q in A[o] if lf(q)); B = next(q for q in A[o] if q not in (c, e)); ex = [o, e, B]
        else: ex = [o]
        Pos[b].add((cutok(E, x),) + tuple(path[1:]) + (a, x, *ex) + tuple(sorted(q for q in A[0] if lf(q))))
    bs = sorted(Pos); print([(b, len(Pos[b])) for b in bs]); out = []; st = 2
    for b in bs:
        for p in Pos[b]:
            for q in Pos.get(b + st, ()):
                D = tuple(int(y) - int(x) for x, y in zip(p, q)); k = 1; nx = lambda r: (r[0],) + tuple(x + y for x, y in zip(r[1:], D[1:])); r = q
                if D[0] or any(z < 0 or z > st for z in D): continue
                while nx(r) in Pos.get(b + (k + 1) * st, ()): k += 1; r = nx(r)
                if k >= 2: out.append((k, p[0], b, p[1:], D[1:]))
    for o in sorted(out, reverse=True)[:8]: print(o)
