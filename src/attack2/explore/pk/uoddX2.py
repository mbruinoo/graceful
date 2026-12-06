import sys, uoddX
for k in map(int, sys.argv[2:]):
    r = uoddX.solve(k, float(sys.argv[1]))
    P = r[1]
    ex = [(i, j, i+j) for i, j in P if i - j != -1]
    print('k=%d' % k, 'diag i=j-1 except:', ex, flush=True)
