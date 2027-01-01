"""Every comparison between constants in few_nonleaves_number_B.md, set up anew, exact fractions.
q is a symbol: each line is homogeneous in q or k, or is checked at the worst end of its range."""
from fractions import Fraction as Q
n = 0
def ok(name, c):
    global n
    n += 1
    assert c, name
La = 10**4 * 2**120; lam = 10**16; J = 10**40; B = 10**43; K = 10**241; de = Q(1, 10**95); D = 10**400
# section 2, F = 1
ok("minus case, B>F", 5000 - 2*1103 - 1100 + 1103 > 1)           # B = p-t-v
ok("plus x", 5000 + 2*1103 + 1100 < 8400); ok("minus x low", 5000 - 2*1103 - 1100 > 1600)
ok("minus x high", 10**4 - 3000 < 8400); ok("heads", 10**4 - 6 - 24 == 9970)
ok("(H-x)/2", Q(9970 - 8400, 2) > 1)
for s in range(14, 400): ok("1600 sigma", 7*129*Q(3, 2)*s + 21*129 < 1600*s)
ok("numbers present", Q(3, 14) + Q(4, 14) <= Q(1, 2))
ok("outside forests", 2**55*14 - 1 > 1600*14)
ok("forest", Q(2, 3)**41 * 2**56 - 1 > 10**6)
# section 3, E = 3 La q, unit La q
ok("P>4E", 200 - 3 > 4*3 + 1); ok("u,v enough", 100 - (9 + 1) > 4*3 + 1)
# section 4, per q; N >= Dq/2
N = Q(D, 2)
ok("V", N/La - (K + 1) >= N/(2*La)); ok("V2", 1/Q(2*La) - de >= 1/Q(4*La)); ok("delta", de <= 1/Q(4*La))
k = de*N/(100*La); ok("k", k >= 10**151)
ok("h", 3*(2*k + 4 + 13*(2*k + 3)) <= 200*k)
kk = Q(10**151)
ok("mu", kk/(2*lam**2) - 1 >= kk/(3*lam**2)); ok("mu big", kk/(3*lam**2) > 10**100)
hm = 600*lam**2; ok("h/mu", hm == 6*10**34); Wm = B*hm; ok("W/mu", Wm == 6*10**77)
ok("P>100W", (N/4 - 1) > 100*B*200)
# section 5; unit S, mu <= S/lam
R = 1536 - Q(11, 4); ok("R", R == Q(153325, 100)); T = 1024
ok("leaves below R", Q(142, 100)*T < R); ok("leaves+a0", Q(1346, 1000)*T < Q(142,100)*T and Q(1404, 1000)*T < Q(142,100)*T)
lowleaf = (Q(1403, 1000), Q(1904, 1000)); highleaf = (Q(845, 1000), Q(1346, 1000))
ok("low supplier gap", 2*Q(1, 16) < Q(154, 1000) and Q(155, 1000) < lowleaf[0]/8)
ok("high supplier gap", Q(3, 2)/16 < Q(96, 1000) and Q(97, 1000) < highleaf[0]/8)
ok("low scales", lowleaf[1] < 2*lowleaf[0] and 2 < 2*lowleaf[0]); ok("high scales", highleaf[1] < 2*highleaf[0] and Q(3, 2) < 2*highleaf[0])
dd = 2*(Q(1, 1000) + Q(1, 10**6*lam))
ok("reserved", Q(1371, 1000) < Q(11, 8) - dd and Q(11, 8) + dd < Q(1379, 1000))
ok("reserved low", Q(155*8, 1000) < Q(1371, 1000) and Q(1379, 1000) < lowleaf[0])
ok("reserved high", highleaf[1] < Q(1371, 1000) and Q(1379, 1000) < Q(96*16, 1000) and Q(1379,1000) < 2*highleaf[0])
ok("z free", highleaf[1]/4 < Q(39, 100) and Q(39, 100) + Q(1, 10**5*T) < highleaf[0]/2); ok("extra A free", highleaf[1] < Q(140, 100))
ok("small places", Q(1379, 1000) < Q(97, 1000)*T)
ok("rows deficit", Q(16, 100) < Q(39, 100) and Q(39, 100) + Q(155, 1000) + Q(1, 10**5*T) < Q(55, 100))
ok("rows short", Q(97, 1000) < Q(29, 100) < Q(39, 100) - Q(97, 1000)); ok("rows short 2", Q(39, 100) + Q(1, 10**5*T) < 1 and Q(141, 100) - Q(39, 100) <= Q(103, 100))
ok("rows short 3", 1 < Q(140, 100) - Q(39, 100) - Q(1, 10**5*T))
ok("supplier window", Q(1, 1000*12) - Q(2, 2**30*lam) > Q(1, lam))
M = 10**7                                                  # closed nodes, unit mu
ok("extra excluded", M + 9*2*M + 1 < 2*10**8); ok("extra offered", Q(lam, 12*10**5) - 1 > 8*10**9)
G = Q(1, 10**12); ok("d", 16*20*G + Q(256, 10**100) < Q(1, 13*10**6) < Q(1, 12*10**6) - Q(1, 10**99))
ok("G", G*Q(1, 3*lam**2) - 1/kk >= Q(1, 4*10**44)); ok("capacity", Q(1, 12*4*10**44) >= Q(1, 5*10**45) and Q(15*100, 16*12) + 1 < 9)
ok("m0", 2*2048*(1 + Q(1, 10**90)) + 4 + Q(3, 10**90) <= 5000)
Lc = Q(3*lam**2, 15000); ok("L", Lc == 2*10**28); ok("removals", 200*15000 == 3*10**6)
ok("closed", 2*(8*G + 3*10**6 + 5000) + 1 < 10**7); ok("sites left", Q(1, 2) - Q(10**7, lam**2) - Q(1, kk) > Q(1, 3))
ok("components", Q(15000, 3) == 5000); ok("tasks", 10*R/lam + Q(10**7, lam**2) < Q(1, 2)); ok("10R", 6*R + 4*Q(11, 8) + 1 < 10*R)
ok("sep groups", Q(1, 1000) - Q(1, lam) > Q(1, 10**5) and Q(1371, 1000) - Q(1240, 1000) > Q(1, 10**5) and Q(1536 - 1379, 1000) > Q(1, 10**5))
ok("R<W/20J", R/lam < Q(B, 20*J)); ok("choices", Q(B, 10*J) - 1 > 16 + 3*Q(1, 10**100)); ok("t>2R", Q(B, 2*J) - Q(B, 20*J) > 2*R/lam)
ok("demand depth>R", Q(B, 2*J) - Q(B, 10*J) > R/lam)
ok("averaging", 18*Lc*J**3 < 10**151); ok("error", Q(11, 10)*2 + 1 <= Q(32, 10))
ok("6.4h/J", Q(64, 10)*hm/J + Q(2*hm, 4*Wm) + Q(1,10**90) < Q(1, 100)); ok("rank", Q(49, 100) - Q(1, 100) > Q(1, 10))
donor5 = 8*(44*Wm + 1); ok("donor 5", donor5 < 22*10**79)
# section 6
ok("Z/256", Q(10**7, 256) - 1 > 39000); ok("count 6", 12*(8 + 1) + 660 <= 120*14 and 12*8 <= 840)
I = 8*B*200; Z1 = 10**7*(K + 1 + I + 2)
ok("first case", de*N/(5*10**45) - 9*La >= 10**258 and 10**258 > 2*10**249 > Z1)
ok("second case", N/(4*La)/(5*10**45) - 9*La >= Q(3, 10**87)*N and Q(3, 10**87)*N > 2*(10**7*de*N + 2*10**249))
ok("2M<Q", 4*(10**7*de*N + Z1) < N); ok("8d<S", 8*(Q(1, 1000) + Q(1, 10**6*lam)) < 1); ok("holes", Q(1, 3) - Q(2, 10**6) > 0 and 4 < lam)
ok("forbidden", 16*Q(1, 10**6) < 8*Wm); donor6 = 8 + 2*8*(Q(lam, 2) + 3); ok("donor 6", donor6 < 10**17)
# section 7
ok("no far parents if r=1; r>=2", all(4*r + 12 + 100*r**3 <= 110*r**3 for r in range(2, 200)))
ok("steps", all(r*(2*r + 1) <= 3*r*r for r in range(1, 200))); ok("446", 446*8 < 10**5*8 - 10)
ok("room for cycles", all(99*r*r > 2*(r + 1)**2 for r in range(1, 200))); ok("4F", 4*10**5 + 1 < 10**6)
ok("allotment", all((4*m + 2)*15*10**4*r**3 - 5 > 4*r*m + 2 for m in (1, 2, 9) for r in (1, 2, 50)))
r = 10**78; ok("r", Wm + 1 <= r); ok("K", 10**6*r**3 + donor5 + donor6 < K and 2**35*lam + 3 + 2**22 + 3 < K)
print(n, "comparisons hold;", "donor in 5.6: %.2e, in 6.3: %.2e" % (donor5, donor6))
