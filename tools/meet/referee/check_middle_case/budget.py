"""The tallies of sections 4 to 7, in exact fractions, in units of delta*H (omega = c0*delta^2*q*alpha at most)."""
from fractions import Fraction as F
import itertools
bad=0;n=0
def ok(c,t):
    global bad,n; n+=1
    if not c: bad+=1; print('FAILS',t)
for eta in (F(49,100),F(1,10),F(1,10**4)):
  for beta in (1,F(1,10**9),F(1,10**40)):
   for d in (None,2,30):
    tau=min(F(1,10**12)*eta**4,beta/F(10)) if beta!=1 else F(1,10**12)*eta**4
    xi=eta/100; gam=tau/10**4; th=min(xi/2,gam/10**25); p1=th/10**19; rho=th**24/10**150
    c=lambda k:p1**(k+1)/40
    de=rho/10**6
    if d: de=min(de,c(d)/(4000*d))
    c0=F(1,100); w=c0*de**2/10*de   # upper bound for omega (q<=1/10, alpha<=delta)
    Qw=c0*de**2                      # omega*H <= Qw*Q
    ok(w<=de/40,'omega')
    # laws
    ok(gam*3*4**4*F(101,50)/tau<=F(1,2),'multiplier')
    ok(4*de+6*w+30*w<=5*de,'change'); ok(F(1,3)-5*w>=F(1,4),'legal')
    ok((1-200*de)*(1+83*de-2*xi)<=1-2*xi,'scale')
    m8=16*10**8*tau/eta**3
    ok((1+m8+40*de)/(1-4*xi)<=1+eta/4,'first parts fit')
    miss=lambda r_over_j,wj:215*de*r_over_j+80*wj
    # step 1, units of Q
    ok(2*(miss(F(1,100),Qw))<p1/4,'step 1')
    # step 4, units of j; omega*H<=100*Qw*j
    wj=101*Qw; T=miss(1,wj); ok(T<=300*de,'T'); ok(2*T+3*de+201*de+22*wj<p1**2/11,'step 4 leaf')
    ok(2*T+3*de+4*T<p1**4/40,'step 4 path')
    LR=F(1,5)*215*de+80*w   # long repairs / H
    ok(LR<=45*de,'long'); ok(F(7,100)*p1*F(99,100)-203*de-LR>=F(7,100)*p1/2*F(99,100),'half the pairs')
    num=203*de; le=3*203*de+2*LR+2*de; ok(le<=740*de,'lengths')
    ok(num+6*le<c(3)/2,'step 5')
    if d: ok(num+2*d*le<c(d)/2,'step 6')
    dA=203*de+LR+de; dP=2*(num+2*LR+5*de)+2*dA; dD=2*le+3*dA
    ok(max(dA,dP,dD)<=2500*de<=rho*F(99,100),'final changes')
    # the stated error e*H of Lemma Q suffices for every list: e*H<=omega*H/30
    ok(Qw/30<p1/8,'list 1'); ok(101*Qw/30<p1**4/40,'list 2'); ok(w/30<c(3)/4,'list 3')
# alpha, theta of section 2 against the opening's wishes, generic g, ell, in logarithms base 10
import math
for lg,ell,ldel,leta in itertools.product((9,40,300),(1000,10**6),(-3,-160),(-.4,-4)):
  lb=0; lV=math.log10(3*ell)+2*lg; ls=leta-2*ell*lg; lK1=2-ls
  for lcg in (-10,-10**4):
    a=3*ldel+ls+lcg+lb-9-2*lg-lV-lK1
    ok(a<=min(ls,leta-13*lg)-3,'B'); ok(a<=leta-3.2-lg/3,'A'); ok(a<=leta-math.log10(16)-(ell+11)*lg,'C')
    ok(a+math.log10(4)+lg+max(lV,lK1)<=2*ldel-1,'omitted'); ok(a+math.log10(4)+lg+max(lV,lK1)<=leta-math.log10(400),'losses')
    ok(a+1+2*lg+lV<=lcg-1,'step 3')
print(n,'inequalities,',bad,'fail'); assert not bad
