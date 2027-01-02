# Reader B, Theorem N: every comparison between constants used in theoremN_B.md, in exact fractions.
# Tree quantities stand at their worst case. Only what differs from Theorem L, and what L's Lemmas I, 2, C ask of H, D0, D, K, E, J, B0, h0.
from fractions import Fraction as F
T = lambda a: F(10)**a
n = 0; room = []
def less(a, b, what):
    global n
    a, b = F(a), F(b); assert a <= b, what; n += 1
    r = b/a if a > 0 else T(300); room.append((float(r) if r < T(300) else 1e300, what))
eps, dl, th = T(-93), T(-94), T(-191); xi = th**4; nu = xi/10; L, g = T(9), T(767)
gam, H, D0, D, K, E, J, B0, h0, A = T(-30), T(22), T(25), T(33), T(163), T(933), T(206), T(1810), T(4400), T(8831)
Hp = 20*D; M = Hp; h = h0
q = F(99, 100)*B0                       # u/m_O is at least this
LamMin = q**2
# general
less(2*h0*(h0+B0)/gam, A, "2 A"); less(4*K*gam/B0, F(1, 2), "2 long stretches hold half of the edges")
less(T(1801), F(7, 10)*T(6)*q, "2 all widths at least 10^1801"); less(1000*H, D0, "5.3 of L: long paths in a direct step")
# regime I: u <= 10^14 h, u >= 2*B0*... ; r = ceil(u/m_O), m_O >= 2
u_h = T(14)                             # u/h at most
less(2*T(7)*F(51, 100)*u_h, H, "I: t/w up to T"); less(F(3, 1)*T(6)*u_h*4, H, "I: inner squares and t/w")
less((15*T(6)+4*T(4))*u_h, H/2, "I: number of layers up to T"); less(7*T(12)*F(103, 100)/4, T(-3)*F(1, 2)*1/(F(103, 100)*T(-16)), "I: start B fits (7f^2 <= N/2000)")
cs = F(1, 200)                          # k >= u/200
less(cs**2*F(11, 10), 6*T(12)/(9*T(16)), "I: S from u or an arm, m_O <= 3e8"); less(cs**2*F(11, 10), F(99, 100)*T(-4), "I: S from the spans, m_O > 3e8")
less(F(103, 100)*(T(13)/2+2+13), 6*T(12), "I: S from above"); less(6*T(12), (F(5, 2)*T(6))**2, "I: k <= 2.5e6 u")
less(T(13)*6*F(3, 1)*T(6)*F(11, 10), B0*F(99, 100), "I: 10^13 candidates for k stay within Lambda m_O"); less(2*g+1, 6*cs*2*B0*F(9, 10), "I: one conflict spoils one candidate")
less(2*T(12)+22*L+10, T(13), "I: fewer conflicts than candidates"); less(T(13)+3, 6*2*T(12), "I: no conflict for m_O >= 2e12")
less((2*K*E/B0+(J+T(9))/h)/cs, 1, "I: (F-T)/w at most h"); less(20*J/(cs**2*B0), th**2/10, "I: width from T on")
less(4*(3*E)/(cs**2*B0**2)+20/(cs*B0), th**2/10, "I: inner start, |l/k-1|"); less(4*(3*T(12)+8*T(12))*F(103, 100)*T(-16)+4*2*K*E*gam/B0+8*J*gam/h, F(1, 4), "I: n1+n2 <= N/4")
less(T(5)+1, 1/(F(102, 100)*16*F(5, 2)*T(6)*gam)/F(2), "I: passes"); less(F(103, 100)/(gam*cs), D, "N <= D k h")
# regime II: u > 10^14 h, so u <= 1.01 B0 m
rr = F(401, 100)*T(10)*F(101, 100)*B0   # sqrt(Lambda) at most
Lam = rr**2
less(T(14)*h/B0/F(102, 100), h**2, "II: m is huge"); mII = T(14)*h/(F(102, 100)*B0); less(T(13)*100, mII, "II: m >= 1e15")
less(7*T(12)*Lam, h/2, "II: 7f^2 <= h/2"); less(15*F(103, 100)*T(16), F(99, 100)*F(102, 100)*T(-4)*F(16, 10)*T(21), "II: S >= 15 N")
less(F(32, 10)*F(161, 100)*T(21)*F(103, 100), (T(11))**2, "II: k <= 1e11 u"); less((3*T(8))**2, F(9, 10)*F(16, 10)*T(17), "II: k >= 3e8 u")
less(24*T(14)*Lam, xi*D0*h, "II: resting steps up to T"); less(6*F(103, 100)/gam, xi*D0*h*T(16), "II: resting steps after T")
less(4*T(3)*rr*T(5), h/10, "II: direct steps before T (ln at most 1e5 at h0, and ln h grows slower)")
less(2*T(7)*rr, H*h, "II: t/w up to T"); less(F(103, 100)/(gam*3*T(8)), H*h/h, "II: t/w after T, per h")
less(1/h, xi*3*T(8)*F(9, 10), "II: P(F) <= xi k'"); less(34*Lam/F(1), T(-6)*h/(gam*F(102, 100)), "II: T <= N/10^6 (with u>=m)")
less(210/th*T(11)*F(102, 100), J/2, "last gap holds J0 layers, both regimes")
sig = F(1, 9)/gam                       # sigma >= this * u
less(2*g*(F(2, 5)/E), F(1, 100), "II 5.2: room, bands"); less(2*g*40/(B0*sig), F(1, 100), "II 5.2: room, steps")
less(7*(F(2, 10)/gam+2*J)/(B0*9*T(16)), th**2/100, "II: cost of straddling edges against k^2")
less(F(26, 1)*F(1, 100), F(14, 50), "II: V_in <= k^2/50, as k^2 >= 14N"); less(T(11)*F(102, 100)*B0/h, F(1, 4), "II: d0 <= m")
less(8*g, 3*T(8)*B0/60, "II: places of the exceptions"); less(4*F(205, 100), H, "II: squares at most 4l edges")
less(T(5), F(1, 21)/(gam*T(11)*F(102, 100)), "II: passes"); less(2*D0+8*H+20+4*F(103, 100)/(7*gam*3*T(8)), D, "paths at most D h, with the rounds")
# rooms in section 3
less(2*g*(2*T(13)+22*L+20), LamMin/100, "3: offsets"); less(140*2*g*L**5, LamMin, "3: inner nodes"); less(4*g*(T(13)+22*L+10), 2*LamMin/(100*L**3), "3: inner nodes, hanging edges")
less(20*g*(L**2+T(13)), E/2, "3: anchors"); less(T(-7), F(95, 100)*F(99, 100)**2/(8*256**2), "3: spans"); less(10*T(20)/L, T(12), "4: losses for tau <= 1e10 Lambda")
less(1/T(10)+10/L, T(-7)*F(11, 100), "4: losses for larger tau"); less(50*L**2*T(13), nu*F(7, 10)*T(6)*q, "4: (C), hanging edges"); less(80*L**2/q, nu*2*T(-4), "4: (C), larger tau"); less(200, xi*F(7, 10)*T(6)*q, "4: arms near the first boundary")
less(50, T(6)*q*th**2/10, "4: first boundary, |w-q0|")
# section 7 of L
less(50*g*(K+L*L), E/2, "L 6.6 room"); less(1000*g, F(3, 10)*cs*B0, "L 6.6 final marks"); less(40, nu*F(9, 10)*cs*B0, "L 6.7 (C) from T on")
less(4*(D+F(4, 7)*D+2), Hp, "L 7 packets"); less(M, K/Hp-2, "L 7 packets in a connection"); less(M*D/K, 2*dl*F(999, 1000), "L 7 pairs at once"); less(2*h+4+5/dl, T(5)*h, "L 7 passes enough")
room.sort(); print("constants.py:", n, "comparisons hold; the tightest:")
for x in room[:8]: print("   factor %.3g  %s" % x)
