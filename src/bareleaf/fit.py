# fit.py FILE: universal lines of H(2; 1; 1, b) printed by fam: positions of the named dots, and patterns that are affine in b (same residue class) through three or more sizes
import sys, collections, itertools
Pos = collections.defaultdict(set)
for l in open(sys.argv[1]):
    if ' orb ' in l: t = l.split()[0]; b = max(len(x) // 2 for x in __import__('re').findall(r'(?:\(\))+', t)); continue
    E = [tuple(map(int, e.split('-'))) for e in l.split()]; A = {}
    for p, q in E: A.setdefault(p, []).append(q); A.setdefault(q, []).append(p)
    lf = lambda x: len(A[x]) == 1
    c = next(x for x in A[0] if not lf(x)); sp = sorted(x for x in A[0] if lf(x)); r = [x for x in A[c] if x]
    d = next(x for x in r if len(A[x]) == 3); a = next(x for x in r if x != d); x = next(q for q in A[a] if q != c); e = next(q for q in A[d] if lf(q)); B = next(q for q in A[d] if q != c and q != e)
    Pos[b].add((c, a, x, d, e, B, *sp))
bs = sorted(Pos); print('b', bs, [len(Pos[b]) for b in bs]); step = int(sys.argv[2]) if len(sys.argv) > 2 else 2; out = []
for b in bs:
    for p in Pos[b]:
        for q in Pos.get(b + step, ()):
            D = tuple(y - x for x, y in zip(p, q)); k = 1; r = q
            if any(z < 0 or z > step for z in D): continue
            while tuple(x + y for x, y in zip(r, D)) in Pos.get(b + (k + 1) * step, ()): k += 1; r = tuple(x + y for x, y in zip(r, D))
            if k >= 3: out.append((k, b, p, D))
print('c A x d e B s1 s2 at the first b, change per step'); [print(o) for o in sorted(out, reverse=True)[:12]]
