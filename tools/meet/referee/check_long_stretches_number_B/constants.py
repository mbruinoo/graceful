# Reader B: the comparisons between constants of long_stretches_number_B.md, set up again from the page, in exact fractions.
# Tree quantities are at their worst: m>=3, h>=h0, u=h+B0*m, c*u<=k<=4u. A square root is compared by squaring.
from fractions import Fraction as F
T=lambda a:F(10)**a
n=0;low=[]
def less(a,b,what):                       # a<=b ; remember the factor of room
    global n
    n+=1;a=F(a);b=F(b);assert a<=b,what
    low.append((float(b/a) if a>0 and b/a<T(300) else 1e300,what))
def root(a,b,what): less(a,F(b)**2,what)   # sqrt(a)<=b
eps,dl,th=T(-93),T(-94),T(-191);xi=th**4;nu=xi/10;H,D0=1000,10**6;L,D,K=T(9),3*T(9),T(115);g,E=T(767),T(886)
J,B0,h0,gam,A,c=2000/th,T(1010),T(2800),T(-7),T(5610),F(1,200);h=h0;Lam=B0**2;Hp=20*D;M=Hp
# 3
k1=F(999999,10**12);t1=T(-9)              # K1/n
less(7*t1/(2*k1),F(177,10**4)/2,"3.2 spreading against half the weight");less(3*T(-10),F(99,100)*T(-9)/2,"3.3 carving")
q=2*k1/100;p1=T(-10)*q/2;less(F(99,100)*T(-18),p1,"3.3 p1")
s=eps/480;cQ=(eps*s**8/2400)**2;less(2*T(-1800)*36**2,cQ,"3.4 pair load");less(50000*36*s**-3,T(300),"3.4 H large: 12 ln H and constants against H^(1/6)/Delta")
less((250/s+2)*T(-600),eps/100,"3.4 rounds");d=F(103,100)
for _ in range(11): d*=F(27,100)
less(d,k1,"3.5 eleven rounds");T0=51*eps+4*eps*F(2001,1000);less(T0,6*T(-92),"3.5 T0");Tt=F(4,3)*4**11*T0
less(2*(4*eps*F(2001,1000)+Tt),q/4*p1**2,"3.5 basic step");less(2*(Tt+3*eps),q/4*t1**2,"3.5 last step");less(108*Tt+24*eps,t1**8*k1/12,"3.5 rotation")
less(3*(Tt*12+3*eps)*F(2,3)*k1,t1**3*F(4,9)*k1**2/2,"3.5 padding rows")
# 4
less(4*dl,eps*F(99,100),"4 entries gone");less(3*4*dl,F(1,20),"4 choice of y");less(2*dl,F(1,10),"4 different t");less(4/dl+12,5/dl,"4 R0")
# 5
less(2*8*nu,th**2,"5 (H2): w changes by at most theta^2 w/2");root(17**2*40*th,eps,"5.4 17R<=eps w");less(3*7*2*F(101,100)*th**2+F(415,10)*43*th**2,1900*th**2,"5.4 errors")
less(1900*th**2/(30*th)+F(21)*th,150*th,"5.4 total");less(4*xi+30*xi**2+6*xi+9*xi/100,12*xi,"5.2 error");less(12*xi+2*T(-1801),th**2/10,"5.2 Delta")
less((80*th)**2*100,30*th,"5.4 80 theta w<=R/10")
less(2*D0+8*H+20,D,"5.5 lengths");less(F(6*H,D0),F(1,100),"5.3 long paths in a direct step")
# 6
less(h0*(h0+B0)/gam,A,"6.1 A");less(K*gam/B0,F(1,2),"6.1 a connection exists");less(T(-7),F(1,8*512**2),"6.4 spans");less(140*g*L**5,Lam,"6.4 room")
less(T(-4),T(-7)*32**2,"6.4 L0 from tau=32 Lambda m");less(10*g*L**2,E/2,"6.4 anchors");less(1/T(8)+10/L,T(-7)/5,"6.4 losses for tau>=1e8 Lambda");less(2*T(8)*Lam+1,h*h/10,"6.4 losses below")
less(2*T(-8),F(8,10)*T(-7),"6.4 (W1)");less(c*c,F(4,10**5),"6.4 k>=c*u");less(13,16,"6.4 k<=4u");less(24*B0,Lam,"6.4 excess")
less(2*(3*E+3)/(c*c*B0**2)+20/h+40/(c*h),th**2/10,"6.5 q0/k");less(8*g+2,c*B0/60,"6.5 places of exceptions");less(F(5,2)/(31*h/B0)+B0/h,1,"6.5 d0<=m")
less(50*g*(K+L*L),E/2,"6.6 room");less(1000*g,F(3,10)*c*B0,"6.6 final marks");less(2*4+3,J,"6.6 last gap above k")
less(K*E/B0,1,"6.7 a jump of K bands is below u");less(8*J/(c*c*B0),th**2/5,"6.7 width from T on");less(4*T(5)*L*L*(1/h+1/B0),nu,"6.7 (C) before T");less(40,nu*F(9,10)*c*B0,"6.7 (C) from T on")
less(2+F(0),xi*h/2*F(8,10),"6.7 (H1) a");less(40/g,xi/2,"6.7 (H1) b");less(8*nu*101/th,th/10,"6.7 (H2)");less(F(202*44,10)/th+10,J,"6.7 (H2) last gap long enough")
less(2*T(4)*B0*(2*2800*F(24,10)+1),h/10,"6.7 (H4) direct steps");less(F(25,10)*T(4)*B0,h,"6.7 (H4) t/w");less(6*(F(25,10)*T(4)*B0)**2,xi*D0*h,"6.7 resting, up to T");less(12/(c*c),xi*D0*h*F(9,10),"6.7 resting, after T");less(1/(c*h),xi*F(9,10),"6.7 P(F)")
less(2*K*E/B0+(J+9)/h,c,"6.7 F-T");less(32*B0,h/2,"6.7 T<=1.5hu");less(1100*gam,F(1,4),"6.7 sizes");less(101,c*h/2*F(99,100),"6.7 t>=100w, inner")
# 7
Nk=1/(F(99,100)*gam*c);less(Nk,D,"7 N<=D k h");less(T(5)+1,1/(64*gam),"7 passes for each opening");less(4*(D+F(D,2)+4),Hp,"7 packets")
less(M,K/Hp-2,"7 packets in a connection");less(M*D/K,2*dl*F(999,1000),"7 PAIRS AT ONCE, with N<=D k h");less(M*Nk/K,2*dl*F(999,1000),"7 pairs at once, with N<=2.03e9 k h")
less(2*h+4+5/dl,T(5)*h,"7 passes enough")
low.sort();print("constants:",n,"comparisons hold; the tightest:");[print("   factor %.4g  %s"%x) for x in low[:10]]
