import sys
def lam(a, i, s, k, p):
    t, x = a[0], int(a[1:])
    return i - x if t == 'B' else s * k + x - p - i
for line in sys.stdin:
    h, w = line.split(':'); f = dict(x.split('=') for x in h.split())
    s, k, p = int(f['s']), int(f['k']), int(f['p'])
    A = w.split()
    print(h, '|', ' '.join(f'{a}:{lam(a, i+1, s, k, p)}' for i, a in enumerate(A)))
