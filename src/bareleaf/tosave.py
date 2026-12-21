# tosave.py steps|fails|chains|kills: JSON rows for tools/scratch from the files in out/
import json, sys
from chkB import par_u
P = lambda **k: print(json.dumps(k, separators=(',', ':')))
if sys.argv[1] == 'steps':
    for l in open(sys.argv[2]):
        a = [x.strip() for x in l.split('|')]; n, t, j, c, k = a[0].split(); w, y, s = map(int, a[4].split()); g, h = map(int, a[5].split())
        P(kind='step', tree=t, n=int(n), data=dict(case=c, move=k, spares=int(j), smaller=a[1], larger=None if a[2] == '-' else a[2], universal=a[3] == '1', v=0, u=int(n) - 1, w=w, y=y, spare=s, over_y=g, over_spare=h, length=int(a[6]), lost_single_peels=int(a[7]), **{'class': 'A'}))
if sys.argv[1] == 'fails':
    for l in open('out/step15.txt'):
        m, t, j, c, f, nu = l.split()
        if int(f) % 8 == 0: P(kind='step', tree=t, n=int(m), data=dict(case=c, move='any', spares=int(j), larger=None, universal=False, why='no universal line of T - y, T - y - spare or T - y - other leaf gives a universal line of T', universal_lines_of_T=int(nu), **{'class': 'A'}))
if sys.argv[1] == 'chains':
    for k in ('random', 'lobster', 'spider'):
        T = [l.split() for l in open('out/B_%s.txt' % k)]
        for l in open('out/C_%s.txt' % k):
            i, c = l.split(); t = T[int(i)]; v, y0 = int(t[0]), int(t[1]); E = [tuple(map(int, e.split('-'))) for e in t[2:]]; Ls = [[int(x) for x in q.split(',') if x] for q in c.split(';') if q]; mv = []
            for a, b in [([], Ls[0])] + list(zip(Ls, Ls[1:])):
                new = [x for x in b if x not in a]; pos = {x: q for q, x in enumerate(b)}; assert [x for x in b if x in a] == a and len(new) <= 2 and b[0] == v and sorted(abs(pos[p] - pos[q]) for p, q in E if p in pos and q in pos) == list(range(1, len(b)))
                mv.append([[x, pos[x], next((q if p == x else p for p, q in E if x in (p, q) and (q if p == x else p) in pos), None)] for x in new])
            o = Ls[-1]; assert par_u(o, E, v) and par_u([x for x in o if x != y0], [e for e in E if y0 not in e], v)
            P(kind='chain', tree=' '.join(t[2:]), n=len(E) + 1, data=dict(family=k, rule='v on slot 0 throughout; the last line L and L - y are both par-universal (static peels)', v=v, y=y0, moves=mv, line=o, **{'class': 'A'}))
if sys.argv[1] == 'kills':
    for l in open('kills.txt'):
        if l.strip() and l[0] != '#': r, c, n, k = [x.strip() for x in l.split('|')]; P(kind='kill', tree=c, n=int(n), data=dict(rule=r, counterexample=c, checked_to=int(k), **{'class': 'A'}))
