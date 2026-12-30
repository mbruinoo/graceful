"""Every numerical condition of sections 5 and 6 at the smallest W = n/k the theorem allows, for k elements and g cyclic factors (2^g <= k)."""
import math, sys
def bad(lk, g, C=5e4, C2=144, C3=576, c=None):
    """lk = ln k. Leaves: c = k - 1."""
    L = math.log(32)+2*lk; B = []; k = math.exp(lk) if lk < 600 else math.inf
    def ok(n, x): (x or B.append(n))
    W = C*L; D = math.sqrt(2.2*W*L); ok('5 flat', 2.2*W*L/(2*(W+D/3)) >= L); ok('5 supply', 4*D+6 <= W/36)
    ok('5 patterns', C2*(math.log(8)+2*lk)/(18*8) >= math.log(8)+2*lk-1e-9)
    W = max(C*L, C3*g*(math.log(16*g)+2*lk)); D = math.sqrt(3*W*L)
    ok('6 flat', 3*W*L/(2*(4*W/3+2*D/3)) >= L); ok('6 s', W/18-D-1-6*g > 0); ok('6 supply i', W/(144*g) >= 13); ok('6 supply 0', 3.5*D+5.5+12*g <= .9*(.75*W/18-g/k))
    ok('6 patterns i', W/(576*g) >= math.log(16*g)+2*lk-1e-9); ok('6 patterns 0', (.75*W/18-g/k)/200 >= math.log(16)+2*lk+math.log(1)); return B
def cases():
    for k in list(range(2, 3001))+[2**j for j in range(12, 3000, 7)]:
        lk = math.log(k); G = int(math.log2(k)+1e-9)
        for g in {1, 2, 3, G//2, G}:
            if 1 <= g <= G: yield k, lk, g
S = list(cases()); f = [(k, g) for k, lk, g in S if bad(lk, g)]; good = not f; print('all conditions hold in', len(S), 'cases (k, g)' if good else f'FAILS {f[:4]}')
x = min(g for g in range(1, 2000) if 576*g*(math.log(16*g)+2*g*math.log(2)) > 5e4*(math.log(32)+2*g*math.log(2))); print('the third term first matters at g =', x, 'factors, so for at least 2^%d elements' % x)
for a in ((3e4, 144, 576), (5e4, 100, 576), (5e4, 144, 0)): f = [(k, g) for k, lk, g in S if bad(lk, g, *a)]; good &= bool(f); print('control', a, 'fails in', len(f), 'cases')
sys.exit(not good)
