"""7. Arithmetic of the constants, at n = 10^24 k^4 (worst case) and k = 2..5000 and powers of 10 to 10^30."""
import math, sys
def bad(k, C, slack=False):
    n = C*k**4; q = n/40; out = []
    def need(name, c):
        if not c: out.append(name)
    # section 5: failures of (i), (ii) against 1/k
    need("typical", 2*k*k*math.exp(-min(q/(8*k**3), 700)) + 1/(8*k) < 1/k and 2*k <= n)
    r1 = 160*k**1.5/math.sqrt(q); need("tilt radius", math.sqrt(5)*r1 <= .1); need("tilt sphere", 160 > 5*math.sqrt(960))
    rho = math.sqrt(3630/q)*k
    need("ball in cell", 2*rho <= 1/(2*math.sqrt(5)))
    need("b", 2*math.pi*2*math.sqrt(5)*rho <= .5)
    need("Rem", .27*2*math.pi*2*math.sqrt(5)*rho*4*math.pi**2*4.9*q*rho**2/k <= .1)
    need("half", rho**2 >= 2*(2*k)*k/(4*math.pi**2*.4*q))
    need("tail", math.log(1/.45)-rho**2*q/(330*k)+(k-1)*math.log(330*9.8*math.pi**2) < 0)
    return out
ks = list(range(2, 5001))+[10**j for j in range(4, 31)]
f = [k for k in ks if bad(k, 1e24)]
g = [k for k in ks if bad(k, 1e21)]
h = [k for k in ks if not bad(k, 1e19)]
fix = [math.exp(-.2)/2 >= .4, 4*math.exp(.2) <= 4.9, 4*math.exp(-.4)/2/220 >= 1/165, 5*(1+4*math.pi**2)+math.pi**2 <= 220, math.exp(-.1)*math.cos(.1) >= .9]
print(("pass  " if not f and all(fix) else "FAIL  ")+"every inequality holds at 10^24 k^4")
print(("pass  " if not g else "FAIL  ")+"and already at 10^21 k^4")
print(("pass  " if not h else "FAIL  ")+f"control: at 10^19 k^4 it must fail, by {bad(2, 1e19)}")
sys.exit(bool(f or g or h) or not all(fix))
