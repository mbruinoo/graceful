#!/usr/bin/env python3
"""Every comparison we could find in the live version of C. D. Long, hexagon 2612.09063v4,
rewritten by us and evaluated in base-10 logarithms.  Independent program; no code of his.
D = log10 H, H the working order, n/2 <= H <= n.  Each row asks LHS <= RHS.
Usage: python3 table.py [log10 n]   (default 550000)."""
import math, sys
from math import log10 as lg

def add(*v):                     # log10 of a sum of numbers given by their logs
    m = max(v); return m + lg(sum(10**(x - m) for x in v if x - m > -30))

# ---- live parameters (Part A section 6; P sections 3, 4 for what A keeps) ----
eta, E, tau, q, p1, p, xi = -1501, -1510, -1540, -1650, -1750, -3500, -3600
rho, delta, zeta, z, k0, wf, U = -9250, -9450, -9550, -19400, 18500, -13881, 600
sig, kap = -12, -13
Lc, Gc = 4, 10
Ll, Gl = lg(2) + 30 - p, 35
Fc = 35 + Gc + Lc - p1
F = 35 + Gl + Ll - p1
C = 120 + F - E
B = -100 + E - F
als = {'copies': -40 + delta - C, 'seven': -50 + delta}
Li = {'copies': Lc, 'seven': Ll}
Gi = {'copies': Gc, 'seven': Gl}
Fi = {'copies': Fc, 'seven': F}
oms = {k: -25 + als[k] + p1 - Li[k] for k in als}
alf = -160 + delta + E - Fc
p0 = -1800
Estar = E - F
cstar = -2100 + Estar
Sseed = 3500 - Estar
Z = 22000

ROWS = []   # (id, part that last set the value, flag, claim, fn(D) -> (lhs, rhs))
def row(i, part, flag, claim, fn):
    ROWS.append((i, part, flag, claim, fn))
def c(i, part, flag, claim, l, r):          # order-free row
    row(i, part, flag, claim, lambda D, l=l, r=r: (l, r))

def m(D):  return -13850 + D
def T(D):  return 4216 + m(D)
def s0(D): return -5300 + m(D) - lg(2)      # dyadic rounding costs up to 2
def xiT(D): return xi + T(D)
def R(D):  return wf + D

# ---- A section 2: forest reserve ----
c('A2.1', 'A', '', '1e100 F Fc delta < E', 100 + F + Fc + delta, E)
c('A2.2', 'A', '', 'F <= k0', F, k0)
row('A2.3', 'A', '', 'F <= xi T', lambda D: (F, xiT(D)))
row('A2.4', 'A', '', '1000 xi T < alpha_f H', lambda D: (3 + xiT(D), alf + D))
row('A2.5', 'A', '', '1000 s0 < alpha_f H / F', lambda D: (3 + s0(D) + lg(2), alf + D - F))
row('A2.6', 'A', '', '40 s0 < xi T', lambda D: (lg(40) + s0(D) + lg(2), xiT(D)))
row('A2.7', 'A', '', '1e10(Sseed+H^.276+n/k0) < 1e-90 En/(F Fc)',
    lambda D: (10 + add(Sseed, .276*D, D + lg(2) - k0), -90 + E + D - F - Fc))
row('A2.8', 'A', '', '200 xi T Fc/(1e-73 E n) < 1e-85 delta (omitted pieces)',
    lambda D: (lg(200) + xiT(D) + Fc + 73 - E - D, -85 + delta))
c('A2.9', 'A', '', 'Fc*1e-80 delta n < 1e-70 En/(4F) (lost candidates)', Fc - 80 + delta, -70 + E - lg(4) - F)
row('A2.10', 'A', '', '9(100 xi T+2) < 1e-80 delta n', lambda D: (lg(900) + xiT(D), -80 + delta + D))
row('A2.11', 'A', '', '200*1e2 xi T Q/(1e-70 En) < 1e-84 delta, Q<=2Fc+2',
    lambda D: (lg(2e4) + xiT(D) + lg(2) + Fc + 70 - E - D, -84 + delta))
c('A2.12', 'A', '', 'three shapes: 321*15^21 leaves per component < 1e28', lg(321) + 21*lg(15), 28)
c('A2.13', 'A', '', 'dyadic classes of leaf counts below F are < 1e5', lg(F/lg(2)), 5)
c('A2.14', 'A', '', 'small shapes: 128*3e-50 < 1e-47', lg(128*3) - 50, -47)

# ---- A section 3: noise ----
row('A3.1', 'A', '', 'R = omega_f H <= 1e-30 m', lambda D: (R(D), -30 + m(D)))
row('A3.2', 'A', '', '1e9(delta T + R) <= xi T', lambda D: (9 + add(delta + T(D), R(D)), xiT(D)))
row('P2.0', 'P, replaced by A3', 'superseded; false at live values', 'omega_f H < xi m/100',
    lambda D: (R(D), xi + m(D) - 2))

# ---- A section 4: rotations ----
for nm, a, nu, part in (('paths', q - lg(2), 5.007, 'A'), ('leaves', q - 84*lg(2), 3.004, 'A')):
    Kp = lambda D: -20 + D
    row('A4.1-'+nm, part, '', 'K a^nu >= 1e130 log H', lambda D, a=a, nu=nu: (130 + lg(D*math.log(10)), -20 + D + nu*a))
    row('A4.2-'+nm, part, '', '1e-130 K a^nu > 1e-8420 H', lambda D, a=a, nu=nu: (-8420 + D, -130 - 20 + D + nu*a))
    row('A4.3-'+nm, part, '', 'requests 1e320 rho H < 1e-8420 H', lambda D: (320 + rho + D, -8420 + D))
c('A4.4', 'A', 'depends on Folz 4.5: five designations, not six', '1e-100-5*1718 >= deviations z, 10x', z + 1, -100 - 5*1718)
c('A4.5', 'A', 'same', 'exclusions 1e6*1e320 rho < 1e-8700 (five designations)', 6 + 320 + rho, -8700)
c('A4.5b', 'A', 'what six designations would give', 'exclusions 1e326 rho < 1e-100-6*1718', 6 + 320 + rho, -100 - 6*1718)
c('A4.12', 'A', 'central list: five fresh packets, counted in notes (Five or six)', 'exclusions 1e6*1e320 rho < 1e-100 (4^-84 q)^5', 6 + 320 + rho, -100 + 5*(q - 84*lg(4)))
c('A4.6', 'A', '', '1e16 rho (M/K)^13/0.09 < 1e282 rho', 16 + 264 - lg(.09), 282)
c('A4.7', 'A', '', '25*1e282 < 1e320 (positions touched)', lg(25) + 282, 320)
c('A4.8', 'A', '', '2(.944^13+.077^13) < .95', lg(2*(.944**13 + .077**13)), lg(.95))
c('A4.9', 'A', '', 'b+3c+bc < 5.007', lg((lambda b, cc: b + 3*cc + b*cc)(1000/999, 1.001)), lg(5.007))
c('A4.10', 'A', '', '16(4e6+1)^7 < 1e48', lg(16) + 7*lg(4e6 + 1), 48)
c('A4.11', 'A', '', '1e17 delta < rho', 17 + delta, rho)

# ---- A section 6.1: sites, moments, grid ----
for k, w in oms.items():
    c('A6.grid-'+k, 'A/P3', '', '1e10 G/k0 < omega_s', 10 + Gi[k] - k0, w)
    c('A6.gap-'+k, 'P3', '', '1e4 G alpha_s/F < 1e-5 omega_s', 4 + Gi[k] + als[k] - Fi[k], -5 + w)
    row('A6.alloc-'+k, 'A', '', 'alpha_s n > 1e6 F', lambda D, k=k: (6 + Fi[k], als[k] + D))
    c('S1.shift-'+k, 'S1/P3', '', '1000 G*7 alpha_s/F < omega_s/200', 3 + Gi[k] + lg(7) + als[k] - Fi[k], w - lg(200))
    c('A6.fresh-'+k, 'A', '', '1e6(omega_s+alpha_s) < 1e-30 delta', 6 + add(w, als[k]), -30 + delta)
    c('S1.grid2-'+k, 'A', '', 'n/H-1 < 1e-9400 (alpha_s)', als[k], -9400)
row('A6.fresh-forest', 'A', '', '1e6(omega_f+alpha_f+T/H) < 1e-30 delta',
    lambda D: (6 + add(wf, alf, T(D) - D), -30 + delta))
c('A6.grid-forest', 'A', '', '1e10 G/k0 < omega_f', 10 + 35 - k0, wf)
c('P3.gap7', 'P3', '', '7 Gl... gap: h/L>720 at h>=F/7', lg(720*7) + Ll, F)
c('P3.gapc', 'P3/S1', '', 'copies: G >= 1e5 L', 5 + Lc, Gc)
row('A6.H1', 'A', '', '2Z+1000G(H^.132+Sseed+2) < H^.133', lambda D: (add(lg(2)+Z, 38 + add(.132*D, Sseed)), .133*D))
row('A6.H2', 'A', '', '2Z+1000G(H^.305(b+1)+Sseed+2) < H^.478',
    lambda D: (add(lg(2)+Z, 38 + add((.305+.171)*D, Sseed)), .478*D))
row('A6.H3', 'A', '', '1e10 F H^.825 < B n', lambda D: (10 + F + .825*D, B + D))
row('A6.H4', 'A', '', 'H^.042 > 1e12 L', lambda D: (12 + Ll, .042*D))
row('A6.H5', 'A', '', '1e10 H^.478 < omega H (smallest omega)', lambda D: (10 + .478*D, min(oms.values()) + D))
row('A6.H6', 'A', '', 'H^.522-scale: heavy shift H^.478 <= H^.52/(6e5 L)', lambda D: (.478*D, .52*D - lg(6e5) - Ll))
row('A6.Z', 'A', '', '10 Z^2 < s0/3', lambda D: (1 + 2*Z + lg(3), s0(D)))

# moments, formula (7)
def M(j): return lambda D: 15 + D + k0*(j - 1)
for j in (2, 3, 4):
    row('A7.%d' % j, 'A', '', 'M%d <= 1e15 H k0^%d <= H^{1+.034(%d)}' % (j, j-1, j-1),
        lambda D, j=j: (M(j)(D), (1 + .034*(j - 1))*D))
row('A6.supply', 'A', '', '144 M2/B^2 < 1/2, B=1e-1520 H', lambda D: (lg(144) + M(2)(D) - 2*(-1520 + D), lg(.5)))
c('A6.inv1', 'A', '', 'F s0/H <= 2e-13800', F - 5300 - 13850, lg(2) - 13800)
row('A6.s0', 'A', '', 'z H/s0 < 1e-249', lambda D: (z + D - s0(D), -249))
row('A6.mean', 'P3/A', '', 'zeta T + 100 z H < xi T', lambda D: (add(zeta + T(D), 2 + z + D), xiT(D)))
row('A2.4arms', 'A2.4', '', '1e8 F^2 xi T/(sigma s0) < z H', lambda D: (8 + 2*F + xiT(D) - sig - s0(D), z + D))
row('A2.4mom', 'A2.4', '', '11 xi T 27 <= 1e3 H (main star moments)', lambda D: (lg(297) + xiT(D), 3 + D))

# ---- A section 6.2: screening (exponents of H; H-dependent) ----
b = lambda D: .171*D
Delta = lambda D: 200 + add(b(D), 0)
A_ = lambda D: .036*D
pstar = lambda D: -.218*D
row('A5.A1', 'A', '', '1e30/omega <= A=H^.036 (smallest omega)', lambda D: (30 - min(oms.values()), A_(D)))
row('A5.A2', 'A', '', '1e6 H/(sigma s0) < A', lambda D: (6 + D - sig - s0(D), A_(D)))
row('A6.D', 'A', '', 'Delta = 1e200(b+1) < H^.172', lambda D: (Delta(D), .172*D))
row('A6.p0', 'A', 'stated exponent', '1e1800 < H^.0033', lambda D: (-p0, .0033*D))
Klog = 9700
row('A6.K', 'A', 'stated exponent', 'K=1e9700 < H^.018', lambda D: (Klog, .018*D))
row('A6.RK', 'A', 'stated exponent', 'K/p0 < H^.0213', lambda D: (Klog - p0, .0213*D))
d_ = lambda D: -.124*D
s_ = lambda D: -.465*D
mu = lambda D: 190 + 3436 - .132*D
row('A6.mu', 'A', '', 'mu = 1e3626 H^-.132 < H^-.125', lambda D: (mu(D), -.125*D))
row('P2.mu', 'P thm', '', 'mu <= d/4', lambda D: (mu(D), d_(D) - lg(4)))
row('P2.q0', 'P thm', '', 'q0 mu <= 1, q0=200', lambda D: (lg(200) + mu(D), 0))
row('P2.Kd', 'P thm', '', 'K d <= 1', lambda D: (Klog + d_(D), 0))
c('A6.acc', 'A', '', '4a+1/K <= zeta (a=1/K)', lg(5) - Klog, zeta)
row('A6.screen1', 'A', '', 'rows with 2 head contacts: M4^1/4 (5H^.132)^3/4 < H^.4',
    lambda D: (M(4)(D)/4 + .75*(lg(5) + .132*D), .4*D))
row('A6.screen2', 'A', '', 'block crossing: 100(H/b+1)(1+H^.133)M1/H < zH/100/4',
    lambda D: (2 + add(D - b(D), 0) + add(.133*D, 0) + 6, z + D - 2 - lg(4)))
row('A6.screen3', 'A', '', 'rare tokens: M4^1/4 (1e8 H^1.132 p*)^3/4 < zH/100/4',
    lambda D: (M(4)(D)/4 + .75*(8 + 1.132*D + pstar(D)), z + D - 2 - lg(4)))
def conv(D, D0): return M(4)(D)/3 + 2*D0/3
row('A6.screen4', 'A', '', 'related marked pairs: M4^1/3 (1e190 H^.868)^2/3 < zH/100/4',
    lambda D: (conv(D, 190 + .868*D), z + D - 2 - lg(4)))
row('A6.screen5', 'A', '', 'related unmarked pairs < zH/100/4',
    lambda D: (conv(D, 8 + 1.132*D + Delta(D) + 2*A_(D) + M(2)(D) - 2*D), z + D - 2 - lg(4)))
row('A6.rep', 'A', '', '1e25 M3/(H (omega tau)^4) < zH/100',
    lambda D: (25 + M(3)(D) - D - 4*(min(oms.values()) + tau), z + D - 2))

# ---- A section 5 / P theorem 2: the three sums and the failure bound ----
def C_(D, L): return max(0, L - pstar(D) - 2*(L - p0))
def lam(D):   return Delta(D) + 3*(Klog - p0) + A_(D) - D
def I0(D):    return C_(D, 0) + Delta(D) + 2*(0 - p0) + A_(D) - D + 2*M(2)(D)
def J0(D):
    R1 = -p0
    return C_(D, 0) + Delta(D) + add(5*R1 + 2*(A_(D) - D) + 2*M(2)(D), lg(2) + 2*R1 + A_(D) - D + M(2)(D))
def Jterms(D):
    RK = Klog - p0; AH = A_(D) - D
    pref = C_(D, Klog) - Klog
    M52 = (M(2)(D) + M(3)(D))/2; M72 = (M(3)(D) + M(4)(D))/2
    return (pref + 5*RK + 2*AH + M(3)(D) + M52 - Klog, pref + 5*RK + 2*AH + M(4)(D)*11/8,
            pref + lg(2) + 2*RK + AH + M72)
def Js(D): return add(*Jterms(D))
def nu(D):
    t = lg(Klog*math.log(10))
    return add(lam(D), t + add(Klog + d_(D), s_(D)))
def Vv(D): return 4/3*s_(D) + add(lg(1000) + D, M(4)(D))/3
def sq(D): return .5*(lg(2) + M(3)(D) + J0(D) + add(lg(20) + 2*Klog, lg(40) - 2*d_(D)))
def W(D):  return add(nu(D) + M(3)(D), sq(D), Js(D) - s_(D))
def b0(D): return z + D - 2
for name, fn, ex, part in (('I0', I0, 1.495, 'A6'), ('J0', J0, .541, 'A6'), ('J*', Js, .456, 'A6')):
    row('A6.'+name, part, 'stated exponent', '%s < H^%s' % (name, ex), lambda D, fn=fn, ex=ex: (fn(D), ex*D))
row('A6.lam', 'A', 'stated exponent', 'lambda < H^-.728', lambda D: (lam(D), -.728*D))
row('A6.V', 'A', 'stated exponent', 'V < H^-.252', lambda D: (Vv(D), -.252*D))
row('A6.nuM3', 'A', 'stated exponent', 'nu M3 < H^.963', lambda D: (nu(D) + M(3)(D), .963*D))
row('A6.Js', 'A', 'stated exponent', 'J*/s < H^.921', lambda D: (Js(D) - s_(D), .921*D))
row('A6.sq', 'A', 'stated exponent', 'square root in W < H^.930', lambda D: (sq(D), .930*D))
row('A6.W', 'A', 'stated exponent', 'W < H^.9635', lambda D: (W(D), .9635*D))
row('A6.b0', 'A', 'stated exponent', 'H^.964 < b0', lambda D: (.964*D, b0(D)))
# terms of the failure bound, each < 1e-3
def ell2(D): return 2*lg(1 + math.ceil(D*math.log2(10) + 10))
row('T1.mom', 'A/P thm', '', 'N0 (4q0/a)^q0 (q0 mu)^(q0/2) < 1e-3',
    lambda D: (8 + 1.132*D + 200*(lg(800) + Klog) + 100*(lg(200) + mu(D)), -3))
def expo(D, lhs_log, pref_log):     # prefactor*exp(-10^lhs) < 1e-3
    v = 1e308 if lhs_log > 300 else 10**lhs_log
    ln = pref_log*math.log(10) - v
    return (ln/math.log(10) if lhs_log <= 300 else -1e308, -3)
tlog = lambda: lg(Klog*math.log(10))
row('T1.exp1', 'A/P thm', '', 'N exp(-a^2/(4t*(2Kd+s+V))) < 1e-3',
    lambda D: expo(D, -2*Klog - lg(4) - tlog() - add(lg(2) + Klog + d_(D), s_(D), Vv(D)), 3 + D))
row('T1.exp2', 'A/P thm', '', 'N^2 exp(-d^2/(8t*V)) < 1e-3',
    lambda D: expo(D, 2*d_(D) - lg(8) - tlog() - Vv(D), 6 + 2*D))
row('T1.W', 'A/P thm', '', 'W/b0 < 1e-3', lambda D: (W(D) - b0(D), -3))
row('T1.I', 'A/P thm', '', '(I0+3t*M4) l^2 families/b0^2 < 1e-3',
    lambda D: (add(I0(D), lg(3) + tlog() + M(4)(D)) + ell2(D) + 4 - 2*b0(D), -3))
row('A6.conc', 'A', '', 'list counts: z^2 H^{2j}/(1e6 H (1e100(b+1)^2 H^{j-1})^2) > H^.24',
    lambda D: (.24*D, 2*z + D - 6 - 200 - 4*b(D)))
row('A6.heads', 'A', '', '103 H^.132 < 1e-100 H (free leaf line)', lambda D: (lg(103) + .132*D, -100 + D))

# ---- A section 6.4: repairs ----
for k in als:
    pr = lambda D, k=k: p1 + als[k] + D - lg(2e4) - Li[k]
    row('A64.zr-'+k, 'A', '', 'z H < 1e-10 p r*', lambda D, pr=pr: (z + D, -10 + pr(D)))
    c('A64.om-'+k, 'A', 'equality by construction', 'omega_s H/(p r*) <= 2e-21', oms[k] - (p1 + als[k] - lg(2e4) - Li[k]), lg(2) - 21)
row('A64.zm', 'A', '', 'z H < 1e-10 p m', lambda D: (z + D, -10 + p + m(D)))
row('A64.zh', 'A', '', 'zH/h < 1e-248 for h >= s0/3', lambda D: (z + D - s0(D) + lg(3), -248))
c('A64.zh2', 'A', '', 'zH/h < 1e-5548 for h >= m/10', z + 13850 + 1, -5548)
c('A64.early', 'A', '', '4e10 xi h + ... < p h/10 (m/10<=h<=T)', add(lg(4) + 10 + xi, 2 + z + 13850 + 1), p - 1 - lg(2))
c('A64.s0m', 'A', '', '4 kappa s0 < p m/200', lg(4) + kap - 5300, p - lg(200))
row('A64.xiT', 'A', '', 'omega_f H/T < 1e-4245', lambda D: (wf + D - T(D), -4245))
c('A64.long', 'A', '', '1e15(delta+xi+1/L) < p/10 (seven)', 15 + add(delta, xi, -Ll), p - 1)
c('A64.long2', 'A', '', '1e15 omega_f H/T < p/10', 15 + wf - (4216 - 13850), p - 1)
c('A64.list2', 'A/P3', '', '1e17 delta < 1e-5170', 17 + delta, -5170)
c('A64.z2', 'A/P3', '', 'z < 1e-5180', z, -5180)
c('P3.joint2', 'P3', '', 'p <= 1e-2*1718', p, -2*1718)
c('P3.joint1', 'P3', '', 'p1 <= 1e-1718', p1, -1718)
c('S7.four', 'S7/P', '', '1e-6900 <= 1e-4*1718', -6900, -4*1718)
c('A64.greedy', 'A', '', '1e15 delta < 1e-6900', 15 + delta, -6900)
c('S63.win', 'S6.3', '', '1e12 delta < 1e-1710/100 (pending windows)', 12 + delta, -1710 - 2)
c('S63.mu', 'S2/V5', '', 'anchors 1e6 q <= tau (fit in the windows)', 6 + q, tau)

# ---- P section 2 boundary and section 2.4 individual scales ----
row('P2.a', 'P2', '', 'm >= 1e14 U', lambda D: (14 + U, m(D)))
row('P2.b', 'P2', '', '1e16 s0 < m', lambda D: (16 + s0(D) + lg(2), m(D)))
row('P2.c', 'P2', '', 'T < 1e-10 H', lambda D: (T(D), -10 + D))
c('P2.d', 'P2', '', 'delta <= xi <= 1e-10', delta, xi)
c('P2.T', 'P2/A', '', '1e16 xi^-7/6 <= 1e4216', 16 - xi*7/6, 4216)
c('P2.V', 'P2.3', 'tight: 0.57 orders', '(1e13 m/T)^6/7 < xi/100', (13 - 4216)*6/7, xi - 2)
c('P2.cut', 'P2.3', 'tight: 1.4 orders', '(2e14 m/T)^6/7 < xi', (lg(2) + 14 - 4216)*6/7, xi)
c('P2.floor', 'P2.3', '', '1e28/(sigma^2 U) < 1e-9', 28 - 2*sig - U, -9)
c('P2.mass', 'P2.3', '', '321*10*1e13/(sigma^2 U) < 1e-12', lg(3210) + 13 - 2*sig - U, -12)
c('P2.labels', 'P2.3', '', '.999965+1e-5 <= .99998', lg(.999965 + 1e-5), lg(.99998))
c('P2.em', 'P2.3', '', '1.004017*.99562+1e-6+1e-4 < .9999', lg(1.004017*.99562 + 1e-6 + 1e-4), lg(.9999))
row('P2.flat', 'P2.3', '', '5e13 s0 < m/10', lambda D: (lg(5) + 13 + s0(D) + lg(2), m(D) - 1))
c('A3.err', 'A3/V5', '', '16e-7+1.2e5e-12+4e-22 < 1e-5', lg(16e-7 + 1.2e5*1e-12 + 4e-22), -5)
c('P24.col', 'P2.4', '', '321*1e15*1e-35 < .001 kappa', lg(321) - 20, -3 + kap)
c('P24.var1', 'P2.4', '', '1e6 a^2 b^3 s^-.35 < s^-.05 at s=U', 6 + 70 + 54, .30*U)
c('P24.var2', 'P2.4', '', '1e6 a b s^-.20 < s^-.05', 6 + 35 + 18, .15*U)
c('P24.pair', 'P2.4', '', '1e16k s^-(k-1)/2 < A_k/4, k=2', 32 - .5*U, -.35*U - lg(4))
c('P24.pair644', 'P2.4', '', 'same, k=644', 16*644 - 321.5*U, -(.35 + .2*642)*U - lg(4))
c('P24.tok', 'P2.4', '', '644+644^2 <= 1e6 and 645*321 < 1e6', lg(max(644 + 644**2, 645*321)), 6)
c('P24.rep', 'P2.4', '', '2*644^2*321/sigma < 1e22', lg(2*644**2*321) - sig, 22)
c('P24.sep-as-written', 'P2.4', 'as written: total still < kappa', '321(U+1)/s < kappa/10 at s=1e30 U/1.2e14',
  lg(321) + U - (30 + U - lg(1.2e14)), kap - 1)
c('P24.sep-true', 'P2.4/L2.1', 'repair: labels start at h*-U ~ 1e31 U', '321(U+1)/s < kappa/10 at s=(h*-U)/2e13',
  lg(321) + U - (31 + U - lg(2e13)), kap - 1)
c('P24.total', 'P2.4', '', 'per-scale errors .3+.001+.4 < 1 (of kappa s)', lg(.3 + .001 + .40), 0)
c('P24.G', 'P2.4', '', '321*1e15/1e35 < kappa/30', lg(321) + 15 - 35, kap - lg(30))
c('L14.s', 'L1.4', '', 'U >= max(1e600, kappa^-40)', -40*kap, U)
c('A62.indiv', 'A6.2', '', '642e-30 < 1e-26', lg(642) - 30, -26)

# ---- forest seed: P 4.1 values in the O section 4 construction ----
c('O4.1', 'P4.1', '', 'c* n > 1e2600 (here: 1e2600/c* < 1e549999)', 2600 - cstar, 549999)
c('O4.2', 'P4.1', '', 'log2(1/c*) < 1e6', lg(-cstar*math.log2(10)), 6)
c('O4.3', 'P4.1', '', '4 Sseed^2 < Z/(3G)', lg(4) + 2*Sseed, Z - lg(3) - 35)
c('O4.4', 'P4.1', '', 'Sseed < 1e10361', Sseed, 10361)
c('O4.5', 'P4.1', '', '10 Z < n', 1 + Z, 549999)
pk = 50 + cstar                     # packing size p = 1e50 c* n, per n
c('O4.6', 'O4', 'needs E* only through c*', 'packing: (J+2)p+2h^{J/2}(c*n+h(J+2)p) < E* n/(3h), J=1006, h=1e4',
  add(lg(1008) + pk, lg(2) + 503*4 + add(cstar, 4 + lg(1008) + pk)), Estar - lg(3) - 4)
c('O4.7', 'O4', '', '500*floor(.9*2) > 94*2+92', lg(94*2 + 92 + 1), lg(500))
c('O4.8', 'O4', '', '500*90 > 250*100+93*100+92', lg(250*100 + 93*100 + 92 + 1), lg(45000))
c('O4.9', 'O4', '', '250*101+93*100+1 < 450*100-500/U', lg(250*101 + 93*100 + 1), lg(44999))
c('O4.10', 'O4', '', '502*301 < 9999*100/4 (star scan)', lg(502*301), lg(9999*25))

# ---- S section 2 as kept (leaf law, grouping of head contacts) ----
c('S2.trade', 'S2/A', '', '1600 tau/1e-1520 < 1e-15 (trade density)', lg(1600) + tau + 1520, -15)
c('S2.group', 'A6.1', 'needs precision: compared as slacks', '1e-1620+delta+5000 tau+1e-1515 < E/20',
  add(-1620, delta, lg(5000) + tau, -1515), E - lg(20))
c('S2.marks', 'S2', '', 'mark probability 1e6 q+q < 1e-1640', add(6 + q, q), -1640)
row('S2.k0', 'A', '', 'component order k0 << thinning group 1e-1520 H', lambda D: (k0 + 2, -1520 + D))
c('V68.early', 'V6.8/P', '', '2(1e-12+6e-13) h < 1e-10 h', lg(2*(1e-12 + 6e-13)), -10)

# ---- V5 section 1: long stretches (h >= 1e945, N >= 1e1900, N/m >= 1e1320) ----
g, K_, E_, B0, L_, th, xv, nv, J_, dj = 209, 73, 287, 363, 14, -98, -205, -211, 106, -46
Q_ = lg(3) + 2*L_; h = 945
V = lambda i, claim, l, r, flag='': c('V5.'+i, 'V5.1', flag, claim, l, r)
V('h0', '(h0^2+h0 B0 m)/N <= 1e-10+1e-12 < gamma', add(2*h - 1900, h + B0 - 1320), -7)
V('grid1', '1e3 g(Q+L+1)+2 < B0^2/(2LQ)', 3 + g + add(Q_, L_), 2*B0 - lg(2) - L_ - Q_)
V('grid2', '1e4 g(K+Q+1) < E', 4 + g + add(K_, Q_), E_)
V('B', 'B0 > gamma K', -7 + K_, B0)
V('h1', '1e12 B0 < h/100', 12 + B0, h - 2)
V('d0', '40 B0/h < 1', lg(40) + B0, h)
V('start', '1e30(E/B0^2+1/h) < xi', 30 + add(E_ - 2*B0, -h), xv)
V('band', 'K E/B0 <= 1e-3', K_ + E_ - B0, -3)
V('f11', '1e27 J/B0 < xi/10', 27 + J_ - B0, xv - 1)
V('f12', '1e100(1/B0+1/h) < nu', 100 + add(-B0, -h), nv)
V('dens', '40/g + small < xi/10', add(lg(40) - g, lg(2) - 940), xv - 1)
V('J', 'J > 300 J0, J0=1e100', lg(300) + 100, J_)
V('Jnu', '200 J0 nu < theta/100', lg(200) + 100 + nv, th - 2)
V('gap', '(1+2/h)KE/B0+E/(B0 h)+(J+40)/h < c*', add(K_ + E_ - B0, E_ - B0 - h, J_ - h), -2)
V('starts', '1e60 B0(1+log h) < h', 60 + B0 + lg(1 + h*math.log(10)), h)
V('tight', '1e10 B0^2/h < xi', 10 + 2*B0 - h, xv, 'fixes h')
V('layer', '200 xi+200/w+theta^4 < theta^2/100', add(lg(200) + xv, lg(200) - 940, 4*th), 2*th - 2)
V('omit', '1e3 sqrt(40 theta) < 1e-44', 3 + (lg(40) + th)/2, -44)
V('tr', '4 delta_join < 1e-44', lg(4) + dj, -44)
V('Kpass', '(M\'+3)H\'+2M\'D/delta_join < K', add(16 + lg(2) + 11, lg(2) + 16 + 10 - dj), K_)
V('passes', '4H\'h/(2M\')+100/delta_join < h/20', add(lg(4) - 5 + h, 2 - dj), h - lg(20))
V('supply', 'losses 1e11 eps*100 < 1e-29 (interval lemma)', 11 - 44 + 2, -29)

# ---- sentences in text that the live proof still uses, written for other values ----
row('S2.T', 'S2, replaced by A6.1', 'superseded; false at live values', 'T/H < 1e-71000', lambda D: (T(D) - D, -71000))
c('S2.nH', 'S2, replaced by A6.1', 'superseded; false at live values', 'n/H-1 < 1e-30000 (seven-node start)', als['seven'], -30000)
c('S2.exc', 'S2/V5.4', '', 'exceptional mobile edges 4e1520 tau + 10*1e-1518 < 1e-12', add(lg(4) + 1520 + tau, 1 - 1518), -12)

def run(logn):
    lo, hi = logn - lg(2), logn
    out = []
    for i, part, flag, claim, fn in ROWS:
        res = []
        for D in (lo, hi):
            l, r = fn(D); res.append((l <= r + 1e-9, r - l))
        ok = res[0][0] and res[1][0]
        out.append((i, part, flag, claim, ok, min(res[0][1], res[1][1])))
    return out

def least(fn):
    """least log10 H (to 1) at which the row holds, None if it holds at 2000, 'never' if not by 1e7"""
    ok = lambda D: (lambda v: v[0] <= v[1] + 1e-9)(fn(D))
    if not ok(1e7): return 'never'
    a, bb = 2e4, 1e7
    if ok(a): return None
    while bb - a > 1:
        mid = (a + bb)/2
        a, bb = (a, mid) if ok(mid) else (mid, bb)
    return math.ceil(bb)

if __name__ == '__main__':
    logn = float(sys.argv[1]) if len(sys.argv) > 1 else 550000
    res = run(logn)
    print('| row | set by | comparison (our words) | at n=1e%d | margin, power of ten | least log10 H | note |' % logn)
    print('|---|---|---|---|---|---|---|')
    for (i, part, flag, claim, ok, mg), rr in zip(res, ROWS):
        lv = least(rr[4])
        if not flag and not part.startswith(('A', 'V5.1')): flag = 'text from an earlier Part, put at A values'
        mgs = 'huge' if abs(mg) > 1e12 else ('%.3g' % mg)
        print('| %s | %s | %s | %s | %s | %s | %s |' % (i, part, claim.replace('|', '/'), 'holds' if ok else '**fails**', mgs,
              'any' if lv is None else lv, flag))
    print()
    print('rows', len(res), 'fail:', [r[0] for r in res if not r[4]])
    dep = [(least(f), i) for i, part, flag, claim, f in ROWS if i not in ('A4.5b', 'P2.0', 'S2.T', 'S2.nH')]
    own = [least(f) for i, part, flag, claim, f in ROWS if flag != 'stated exponent' and not i.startswith('A7') and i not in ('A4.5b','P2.0','S2.T','S2.nH','P24.sep-as-written')]
    print('without his rounded exponents:', max(v for v in own if isinstance(v, int)))
    print('never (order-free):', [i for v, i in dep if v == 'never'])
    need = sorted([(v, i) for v, i in dep if isinstance(v, int)], reverse=True)
    print('largest least-log10-H:', need[:12])
