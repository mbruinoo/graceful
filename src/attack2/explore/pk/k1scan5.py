import sys, k1tmpl
for k in map(int, sys.argv[1:]):
    c0 = (3*k+1)//4; res = []
    for T in range(k-24, k-3):
        for E in range(c0+4, k+1, 4):
            P = k1tmpl.template(k, T, E); lo = k1tmpl.leftover(k, P)
            if lo is None or len(lo[0]) > 14: continue
            s = k1tmpl.dfs(*lo, cap=400000)
            if s is not None: res.append((T-k, E-k, sorted(s)))
    print(k, k % 16, len(res))
    for T, E, s in res[:4]: print('   T=k%+d E=k%+d hook' % (T, E), [(i-k, j-k) for i, j in s])
    sys.stdout.flush()
