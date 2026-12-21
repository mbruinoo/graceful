# mine.py ROWS: summary of the bare-dot attempts written by rowgen
import sys, collections, pandas as pd
R = []
for l in open(sys.argv[1]):
    a = [x.strip() for x in l.split('|')]; n, t, j, c, k = a[0].split(); w, y, s = map(int, a[4].split()); g0, g1 = map(int, a[5].split())
    R.append((int(n), t, int(j), c, k, a[1], a[2], a[3] == '1', w, y, s, g0, g1, int(a[6]), int(a[7])))
D = pd.DataFrame(R, columns='n T j case kind z L U w y s ky ks len lost'.split()); D['ok'] = D.L != '-'
print('attempts (z, w) and results'); g = D.groupby(['case', 'kind', 'n']); print(pd.DataFrame(dict(zw=g.apply(lambda q: q[['z', 'w']].drop_duplicates().shape[0]), taken=g.apply(lambda q: q[q.ok][['z', 'w']].drop_duplicates().shape[0]), lines=g.ok.sum(), U=g.U.sum())).unstack('n').loc[:, (slice(None), [9, 10, 11, 12])].to_string())
s = D[D.ok & (D.kind == 'single')]; print('\nsingle inserts: P(U) by number of single peels lost'); print(s.groupby(['case', 'lost']).U.agg(['size', 'mean']).round(3).unstack('case').head(6).to_string())
for name, f in {'k over y': s.ky, 'y beside w': (s.w - s.y).abs() == 1, 'y on the v side of w': s.y < s.w, 'length, 1 or 2 or more': s.len.clip(upper=4), 'w at slot 2y (half way)': s.w == 2 * s.y, 'w slot from far end': (s.n - 1 - s.w).clip(upper=4)}.items():
    print('\n' + name); print(s.groupby(['case', f]).U.agg(['size', 'mean']).round(3).unstack('case').head(12).to_string())
p = D[D.ok & (D.kind == 'spare')]; print('\npairs with a spare'); 
for name, f in {'y beside w': (p.w - p.y).abs() == 1, 'spare beside y': (p.s - p.y).abs() == 1, 'counts equal': p.ky - p.ks, 'spare half of w': p.w == 2 * p.s, 'y + spare = w': p.y + p.s == p.w}.items(): print(name); print(p.groupby(['case', f]).U.agg(['size', 'mean']).round(3).unstack('case').head(9).to_string())
print('\nshare of (T, y) at the largest n with a universal step under a restriction, single'); M = D[D.n == D.n.max()]
for c in 'AB':
    q = M[(M.case == c)]; tot = q['T'].nunique(); f = lambda e: round(e['T'].nunique() / tot, 3); u = q[q.U]; a = u[u.kind == 'single']; b = u[u.kind == 'spare']
    print(c, tot, dict(single=f(a), lost0=f(a[a.lost == 0]), beside_w=f(a[(a.w - a.y).abs() == 1]), vside=f(a[a.y < a.w]), farside=f(a[a.y > a.w]), half=f(a[a.w == 2 * a.y]), k0to2=f(a[a.ky <= 2]), k1=f(a[a.ky == 1]), k2=f(a[a.ky == 2]), wfar=f(a[a.w >= a.n - 3]), wnear=f(a[a.w <= 2]), spare_=f(b), both=f(u)))
