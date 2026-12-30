"""Every numerical inequality of the proof, at the smallest q each theorem allows. Uses logarithms, so k can be huge."""
import math, sys
def run(k, c, log):
    """returns the list of failed conditions, and some margins"""
    L = math.log(16*k); m = c*k*k*(L if log else 1); n = m; q = n/18; r = 2*k-2; bad = []
    def ok(name, x):
        if not x: bad.append(name)
    gam = math.exp(-.5)*q/(2*k); s = 10/gam; T0 = 3.3*r+30; r1 = 1/(4*5**.5)
    if log:
        D = math.sqrt(2*n)*(1+math.sqrt(L))+math.sqrt(2*k)
        ok('patterns 2', math.log(k*k)-q/(8*k*k) < math.log(1/(8*k)))
        ok('patterns 1', math.log(4*k)-q/(16*k) < math.log(1/(8*k)))
    else:
        D = math.sqrt(1.1*(2*n+4*k))+math.sqrt(2*k)
        ok('rows', math.log(2*k*k)+k*math.log(2)-.08*q/(90*k) < math.log(.05))
        ok('patterns 1', math.log(4*k*k)-q/(16*k) < math.log(.05))
    ok('tilt', D < gam*r1/2)
    rho2 = 1/(40*math.pi**2)
    ok('ball in cell', 2*math.sqrt(rho2) <= 1/math.sqrt(10))
    ok('sT0', s*T0 <= 9/64); ok('EF', (3*s*r)**.25 <= .5)
    M1 = 1-(s*r+3*s*r+math.exp(r/2*math.log(3)-T0/3))-s*r/4-.4*3*s*r
    M2 = math.exp(1/6-1/(8*math.sqrt(s)))+T0/6*math.exp(-1/(16*math.sqrt(s)))
    M3 = math.exp(r/2*math.log(3)-T0/6)
    e = (k-1)*math.log(880*math.pi**2)-q*rho2/(88*k); out = math.exp(min(e, 700))
    ok('total', M1-M2-M3-out > .9)
    return bad, D/(gam*r1/2), M1, M2, M3, e
ks = list(range(2, 5001))+[10**j for j in range(4, 31)]; good = True
for name, c, log in (('Theorem 1, 10^7 k^2 ln(16k)', 1e7, 1), ('Theorem 3, 10^7 k^2', 1e7, 0)):
    R = {k: run(k, c, log) for k in ks}; f = [k for k in ks if R[k][0]]; good &= not f
    print(name, ': all conditions hold for', len(ks), 'values of k' if not f else f'FAILS {f[:5]}')
    print('   largest tilt ratio %.3f, least M1 %.5f, largest M2 %.1e, M3 %.4f, largest log(outside)/k %.2f' % (max(R[k][1] for k in ks),
          min(R[k][2] for k in ks), max(R[k][3] for k in ks), max(R[k][4] for k in ks), max(R[k][5]/k for k in ks)))
    for k in (2, 8, 9, 11): print('   k=%d: tilt %.3f, M1 %.5f, M2 %.1e, M3 %.4f, log outside %.0f' % (k, *R[k][1:]))
for name, c, log in (('10^5 k^2 ln(16k)', 1e5, 1), ('10^6 k^2', 1e6, 0)):
    f = [k for k in ks if run(k, c, log)[0]]; good &= bool(f); print('control', name, 'fails at', len(f), 'values of k, by', run(ks[0], c, log)[0], run(1000, c, log)[0])
f = [k for k in ks if run(k, 1e7/k, 1)[0]]; good &= bool(f); print('control 10^7 k ln(16k) (one power of k less) fails from k =', f[0])
sys.exit(not good)
