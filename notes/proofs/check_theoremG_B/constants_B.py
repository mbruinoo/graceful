"""Every comparison between constants in theoremG_B.md, exact fractions.
Each line is checked for the worst case allowed by the bounds of section 2.3."""
from fractions import Fraction as F
import math
bad=0; n=0
def ok(name,c,show=''):
    global bad,n
    n+=1; bad+=not c
    print(('ok   ' if c else 'FAIL ')+name, show)
def e(x): return '10^%.2f'%(math.log10(x.numerator)-math.log10(x.denominator)) if isinstance(x,F) else '10^%.2f'%math.log10(x)
al=2*10**4; be=2*10**9; ga=10**4*be; J=2*10**18; B=600*J
K=10**119; de=F(1,10**36); k1=10**52; k0=2*k1; C=10**190; E=100
# k >= k1. S power of two, k/(2al) < S <= k/al ; mu=floor(S/be); h<=120k
k=k1
ok('number of nodes: 4*28*(k+12) <= 120k',112*k+4*28*12<=120*k)
Smin=F(k,2*al); mumin=Smin/be-1
ok('mu large',mumin>10**36,e(mumin))
kmu=F(2*al*be)*(1+F(1,10**30)); ok('k/mu bound',F(k)/mumin<=kmu,e(kmu)); hmu=120*kmu; ok('h/mu<=10^16',hmu<=10**16,e(hmu))
# all further ratios: in units of mu (mu >= mumin), k=kmu*mu at most
eps=1/mumin
ok('S0=2^31 ga <= S',2**31*ga<=Smin)
ok('suppliers fit their window: .001 s/48-1 >= s/ga (s>=2^30 ga)',F(2**30*ga,48000)-1>=2**30)
ok('run of a supplier <= ga',F(1,2)*ga/(1-F(1,2**30))+1<=ga)
Sm=be*(1+eps)                       # S/mu at most
sup=2*2*4096*Sm/ga; ok('m0<=6mu',sup+4+2*eps<=6,float(sup))
L=kmu/18; ok('L<=5*10^12',L<=5*10**12,e(L))

rem=120*18; G=F(1,10**12)
cl=2*(rem+6+11*G+40*eps); ok('closed < 4400 mu',cl<4400,float(cl))
excl=5*4400+ (25*(22*G+60*eps)+100*eps); ok('places for z',F(be,48000)*(1)-2*eps>excl,(float(F(be,48000)),float(excl)))
ok('places for d',F(1,12*10**6)-2*eps>16*(44*G+80*eps)+130*eps)
ok('places for a helper',F(1,40)*be-2*eps>10*(44*G+80*eps))
ok('sites in A left >= k/3',F(1,2)-F(4400)/(al*be)>=F(1,3))
ok('tasks: 18410S+5+4400mu<=k',F(18410,al)+F(4400,al*be)+F(5,k)<=1,float(F(18410,al)))
ok('gap group-donor: 4*S/1000-4mu > S/1000+1',F(3*be,1000)-4-eps>0)
# depths
R=F(6133,al)*k; W=B*k                # h>=k ; worst h=k
ok('R<=W/(5J)=120h',R<=120*k)
ok('1.41T<=R (T=4096S), and a+R>1.41T',F(141*4096,100)<=6133,float(F(141*4096,100)))
ok('lowest demand > 2R (1.8 W/J)',F(18,10)*B/J*k>2*R)
ok('placing: 60h-1>56h+10',60*k-1>56*k+10)
ok('2300..: 20h/J <= .1 mu',20*hmu/J<=F(1,10),float(20*hmu/J))
win=F(1,2)-2*eps-F(1,10)-7*(F(1,4)+eps)*1/F(B)*1
ok('unused in mu/4 steps >=.39mu, minus .1mu > mu/10',win>=F(39,100))
lhs=F(4,5)*k/(F(J)**2*L); rhs=math.log(24*J)
ok('Hoeffding: .8h/(J^2 L) > ln(24J)',float(lhs)>rhs+1e-6,(float(lhs),rhs))
ok('variance sum: 7h<=Lh',7<=L/2)
# leaves per site
r=B*hmu+1; ok('r<=2*10^37',r<=2*10**37,e(r))
conv=F(5)*hmu/(G*(1-10**12*eps))+4; ok('helper: conversions',conv<=10**29,e(conv))
don=8*(44*r+1)+8+16*(F(be)*(1+eps)/2+2)+150*r+10**6*r**3
ok('donor',don<=K,e(don)); ok('suppliers, y, y\'',ga+2**32*ga+40<=K); ok('helpers keep half',2*conv<=K)
# capacity
c0=F(9,10)*G*(1-10**12*eps)/kmu; ok('c0>=10^-26',c0>=F(1,10**26),e(c0)); c0=F(1,10**26)
Zq=10**7*(K+2+8*B*120+2)+1                 # per q, without delta*Theta
ok('case 1: c0 delta (C-K)/24 >= Z/q',c0*de*(C-K)/24>=Zq*2,(e(c0*de*C/24),e(Zq)))
ok('case 2: c0 (1-delta) Theta/24 >= 2*(10^7 delta Theta)',c0*(1-de)/24>=2*10**7*de)
ok('case 2: c0 (1-delta)(C-K)/24 >= 2*Zq',c0*(1-de)*(C-K)/24>=2*Zq)
ok('q loose-leaf units: capacity of a helper class >= 2q+..',c0*de*(C-K)/2>=4)
ok('k0>=k1+2E',k0>=k1+2*E)

print(n,'comparisons,',bad,'fail'); raise SystemExit(bad>0)
