# Every inequality between constants in notes/proofs/long_stretches_number.md, in exact fractions.
# Quantities of the tree are replaced by their worst case (h = h0, u >= B0*m, ...).
from fractions import Fraction as F
T=lambda a:F(10)**a
bad=[];n=0
def ok(name,c):
    global n
    n+=1
    if not c: bad.append(name); print("FAILS",name)
def sq(x,y,name): ok(name,x<=y*y)      # sqrt(x)<=y
# --- section 3
eps=T(-93); th_=T(-9); t0=T(-10); n1=T(1800); e=T(-93)
ok("spread <= half of w0", 7*th_/F(19,10)*T(6)/1 <= F(177,10000)/2)
ok("carving fits", 3*t0 <= F(99,100)*T(-9)/2*F(99,100))
q=F(199,100)*T(-8)                       # q/n at least
p1=F(99,100)*T(-18); ok("p1", t0*q/2>=p1)
d=F(103,100)
for i in range(11): d=d*F(27,100)
ok("11 rounds", d<=F(99,100)*T(-6))
T0=51*eps+4*e*F(201,100); tot=F(4,3)*4**11*T0
ok("T0<=6e-92", T0<=6*T(-92)); ok("total<=6e6 T0", F(4,3)*4**11<=6*T(6))
ok("basic step", q/2*p1**2/2 > 2*(4*e*F(201,100)+2*tot+T(-500)))
ok("ports", q*th_**2/2 > 2*(3*eps+2*tot+T(-500)))
ok("rotation", 96*(tot+T(-500))+24*eps+T(-500) <= th_**8*T(-6)/12*F(99,100))
K,C0=3,6; s=e/(20*K*(C0+2)); c=(e*s**(2*K+2)/(100*K*(C0+2)))**2; b=36
ok("pair load", 2/n1 <= c/b**2/2)
D=b*s**-3; ok("deviation", T(300)*F(1,1)/D >= 10**6)    # H^(1/6)>=10^300 against 12 ln H + ...
ok("rounds", 1000/s*T(-600) <= e/100)
# --- section 4 and 5
dl=T(-94); th=T(-191); xi=th**4; g=T(767); L=T(9); KK=T(115); E=T(886); J=2000/th; B=T(1010); h=T(2800); ga=T(-7); nu=xi/10
H=1000; D0=1000*H; Dj=3*T(9); M=20*Dj; A=T(5610); cs=F(1,200)
ok("E", E>=1000*g*(KK+L*L))
ok("delta", 2*dl*2<=eps*F(99,100))
ok("half rate", 11/(F(18,10)*dl)*4*2 <= h)
sq(17*17*40*th, eps, "omissions <= eps")
ok("sum errors", 2200*th**2 <= 75*th*30*th); ok("150 theta", 150*th<=F(1,100))
ok("g against xi", 2+40*h/g<=xi*h and 80/g<=xi)
ok("8 nu", 8*nu<=th**2 and 8*nu*200/th<=th/10)
# --- section 6
c0=T(-7)
ok("c0", c0<=F(1,8*512**2)); ok("L", 10/L<=c0/10)
ok("B0 basic", B>=400 and T(-4)*B*B-3>=F(99,100)*T(-4)*B*B)
ok("h against B0", h*h>=T(10)*B*B and h>=T(8)*B)
ok("windows", B*B>=140*g*L**5)
ok("12 after T", 40/(F(9,10)*cs*B)<=nu); ok("12 before T", 4*T(5)*L*L*(1/h+1/B)<=nu)
ok("KR<=u", KK*E/B<=T(-3))
ok("width rel", 8*J/(F(9,10)*cs**2*B)<=th**2/10)
ok("q0 vs k", (3*E+3)*40000/B**2+20/h+40/(cs*h)<=th**2/10)
ok("d0<=m", h>=5*B); ok("offsets", F(1,20)*cs*B>=3*8*g+2)
ok("marks", F(3,10)*cs*B>=1000*g)
ok("F-T", KK*E/B*2+(J+8)/h<=cs); ok("T<=1.5hu", h>=100*B)
ok("sizes", 1100*ga<F(1,4))
ok("direct steps", 2*T(4)*B*20000<=h/10); ok("t/w", F(5,2)*T(4)*B<=h)
ok("rest, early", 6*(F(5,2)*T(4)*B)**2/(D0*h)<=xi); ok("rest, late", 12/(2*T(-5)*D0*h)<=xi)
ok("P(F)", 1/h<=xi*F(49,10000))
ok("b0>=100w", F(2,1000)*h>=102)
# --- section 7
ok("N<=Dkh", 1/(F(99,100)*ga*cs)<=Dj); ok("lengths", 2*D0+8*H+20<=Dj)
ok("room", F(1,8)/(4*ga)/2 >= T(5)); ok("packet", 12*Dj+1<=20*Dj)
ok("K1", KK>=M*Dj/dl); ok("K2", KK>=(M+3)*20*Dj); ok("B0>=gamma K",B>=ga*KK)
ok("A", A>=h*(h+B)/ga)
print("constants:",n,"inequalities,",len(bad),"fail")
assert not bad
