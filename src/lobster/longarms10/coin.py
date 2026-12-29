# coin.py: two branches of the SAME length whose leaves differ (so their holes fall in different places), joined,
# again and again.  lost/(end stretches * lowest w) and lost share.
from pos import *
from add import leaves
L = 10**15 * 2*2*3*3*5*7
def even(n, total, ws, h):                       # balanced tree with n equal end stretches, total end length `total`
    if n == 1: return Leaf(total//n)
    a = n//2; N = J(even(a, total*a//n, ws, h), even(n-a, total*(n-a)//n, ws, h), 0); N.w = ws[N.h]; N.size = N.kids[0].size + N.kids[1].size + N.w; return N
def report(N, ws, mirror):
    a = pos(N, ws[-1]//20+1 if False else mu, mu, {}, mirror); g = gaps(a, N.size)
    lost = sum(r-l for l, r in g)
    return 'gaps %d share %.4f per-end %.2f' % (len(g), lost/N.size, lost/(leaves(N)*ws[1]))
for r in (0.002, 0.01):
  for mirror in (False, True):
    for q in (1/3,):
        ws = [0] + [int(r*L*q**(h-1)) for h in range(1, 10)]; mu = ws[9]//20 + 1
        for na, nb in ((4, 3), (4, 5), (5, 7), (8, 6), (7, 9)):
            total = L*max(na, nb)
            X = even(na, total, ws, na.bit_length()); Y = even(nb, total, ws, nb.bit_length())
            Y = J(X, Y, ws[1]) if False else Y
            h = max(X.h, Y.h)+1
            # re-level: lowest junctions get the longest stretch
            Z = J(X, Y, ws[h])
            print(q, r, mirror, na, nb, '| X', report(X, ws, mirror), '| Y', report(Y, ws, mirror), '| Z', report(Z, ws, mirror))
