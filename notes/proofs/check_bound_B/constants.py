"""Every numerical inequality of sections 4 to 6, at the smallest m the theorem allows (k <= 10^5 and powers of ten to 10^30)."""
import math, sys
def bad(k, C=5e4, C2=144, c=None):
    """list of failed conditions; w = n/k, q/k = w/18"""
    L = math.log(32*k*k); c = c or k-1; w = C*L; B = []
    def ok(n, x): (x or B.append(n))
    D = math.sqrt(2.2*w*L); ok('5 flat', 2.2*w*L/(2*(w+D/3)) >= L); ok('5 s', w/18-D-1 >= 0); ok('5 supply', 4*D+6 <= w/36)
    w2 = max(w, C2*c*math.log(8*k*k)); ok('5 patterns', math.log(k)-w2/18/(8*c) <= math.log(1/(8*k))+1e-9)
    D = math.sqrt(3*w*L); ok('6 flat', 3*w*L/(2*(4*w/3+2*D/3)) >= L); ok('6 s', w/18-D-7 >= 0)
    ok('6 supply 1', w/144 >= 13); ok('6 supply 0', 3.5*D+17.5 <= .9*(.75*w/18-1/k))
    ok('6 patterns', math.log(k)+max(-w/72/8, -(.75*w/18-1/k)/200)+math.log(2) <= math.log(1/(8*k)))
    return B
ks = list(range(2, 100001))+[10**j for j in range(6, 31)]; f = [k for k in ks if bad(k)]; good = not f
print('all conditions hold for', len(ks), 'values of k' if good else f'; FAILS at {f[:5]}')
for a in ((3e4, 144), (5e4, 100)): f = [k for k in ks if bad(k, *a)]; good &= bool(f); print('control', a, 'fails at', len(f), 'values of k, for example', f[-1], bad(f[-1], *a))
for k in (2, 8, 9, 11, 100, 1000): L = math.log(32*k*k); print('   k = %d: %.2g edges, and %.2g with k - 1 leaves at a node' % (k, 5e4*k*L, max(5e4*k*L, 144*(k-1)*k*math.log(8*k*k))))
sys.exit(not good)
