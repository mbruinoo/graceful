"""Every numerical inequality used in notes/proofs/opening_B.md, sections 3 to 6, at the proof's own constants.
Exact fractions where g alone enters; logarithms (base 10) where g^(-2l) enters. n is taken as infinite (terms O(1)/n dropped)."""
from fractions import Fraction as Q
from math import log10, ceil
def iroot3(g):
    a=1<<((g.bit_length()+2)//3)
    while True:
        b=(2*a+g//(a*a))//3
        if b>=a: return a
        a=b
tests=0
def ok(c,msg):
    global tests; tests+=1; assert c,msg
def run(eta,delta,c0,step3):
    L=max(64,ceil(5/delta)); L+=-L%4; Lp=30*L; Lam=ceil(2/delta)
    need=max(2*10**6*L*L, ceil(5*10**4*L*L/(c0*delta**3)))
    r=max(ceil(10**4/eta),iroot3(need)+1)
    while eta*r*r/512<max(400*Lp/delta,10**3*Lp/(c0*delta**3)): r*=2
    g=r**3
    for _ in range(step3): r=g; g=r**3                         # g0, g0^3, g0^9; r is the exact cube root
    rho=eta*r*r/512; eps=Q(2000*L,g); m=Q(g,3)
    ok(eps<=Q(1,1000*L),'eps'); ok(m>L and m<=Q(g,2)-1,'m')
    # count 2, in units of eta n
    tnl=Q(1,64)+Q(2,r)/eta+Q(4,g)/eta; b=Q(2,g)/eta
    W=1-tnl-b; d=Q(1,32)+Q(4,r*r)/eta
    ok(W-d>=Q(9,10) and d<=Q(1,25),'count2')
    # route B
    ok(Q(4,g)+Q(1,100)+Q(1,1000)+Q(4,1000)<=Q(1,20),'usable')    # shares of the busy degree; 1/K1=s'/100, theta tiny
    ok(Q(9,10)-Q(1,20)>=Q(1,3),'kept')
    ok(2*(Q(12,g)+Q(1,g))<Q(27,g),'sites B')
    ok(Q(10,1000)/g<=Q(1,10),'W1'); ok(Q(8,10)>2*(Q(1,25)+Q(1,10)),'path of 5')
    ok(20*Lp/m+2/m<=eps,'p')
    ok(L//4>=16,'window')
    y=m; I=y/(2*L)-Q(5,4)
    ok(Q(2,3)*I>=y/(4*L),'number of centres')
    h=y*(1+eps); ok(4*eps*y+h/(60*L)+1<y/(4*L),'jump'); ok(y/4+Q(5*L,4)+eps*(y+L)<y/2,'jump above x')
    ok(Q(1,30*L)+Q(4,L)+2*eps<=Q(5,L) and Q(5,L)<=delta,'item 3 B')
    ok(Q(2,15*L)-eps>=Q(1,10*L),'Q B'); ok(2*(eps+Q(27,g))<=Q(1,10*L),'item 4 B')
    ok(Q(27,g)<=c0*delta**2/(10*L),'item5 B sites'); ok(Q(5*Lp*27,g)<=c0*delta**3/(10*L),'item5 B numbers')
    # route A
    ok(Q(1,64)-Q(1,256)>Q(1,128),'A left'); ok(Q(12)+Q(1,2)<15,'sites A'); ok(Q(20*Lp)/rho<=delta/20,'p A')
    ok(2*delta/20+(1+delta/20)/(2*Lp)+1/rho<Q(1,2),'jump A')
    ok(Q(1,Lp)+40*Lp/rho<=delta,'item 3 A')
    qa=Q(1,5)-delta/20; ok(qa>=Q(1,10) and 2*(delta/20+15/rho)<=qa,'item 4 A')
    ok(15/rho<=c0*delta**2/10 and 75*Lp/rho<=c0*delta**3/10,'item 5 A')
    # route C
    K=128*Lam+1; D2=ceil(16*g**(K+1)/eta); l=40*(K*D2+2); G=log10(g); e=log10(eta); ll=log10(l)
    ok(K*D2+1<=l//40 and l>K and l%2==0,'l')
    ok(Q(2*g**K,D2)<=eta/(8*g),'long stretches')
    GG=Q(G); s=Q(e)-2*l*GG                                                  # log10 of s'
    left=e-log10(8*g)                                          # eta/(2g)-eta/(8g)-eta/(4g)
    ok(s+1+(l+5)*GG<Q(left)-3,'other losses C'); ok(s+1<e-3,'degree one')
    ok(Q(101,100)+4*Q(68,100)<4 and Q(4,3)*Q(1,2)*(1+Q(4,l))<Q(68,100),'U'); ok(16*Lam>8*Lam,'choice')
    ok(Q(64*39,100)*Lam>=19*Lam and 19*Lam-Q(44,10)>=2*Q(44,10),'item 4 C'); ok(Q(1,Lam)<=delta/2,'item 3 C')
    ok(Q(l-1,1)/(1-Q(4,l))<=Q(11,10)*l,'S C')
    return G,ll
for eta in (Q(49,100),Q(1,10),Q(1,100)):
    for delta in (Q(9,10),Q(1,5),Q(1,20)):
        for c0 in (Q(9,10),Q(1,100)):
            for k in range(3): G,ll=run(eta,delta,c0,k)
print(tests,'inequalities at 54 choices of constants: all hold. Last: log10 g =',round(G),', log10 l =',round(ll))
