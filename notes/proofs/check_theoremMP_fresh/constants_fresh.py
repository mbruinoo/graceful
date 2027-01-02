# The comparisons of theoremG_B.md between constants, set up from the page; exact fractions. k runs over sizes from k1 upward.
from fractions import Fraction as F
from math import log
al=2*10**4; be=2*10**9; ga=10**4*be; J=2*10**18; B=600*J; k1=10**52; k0=2*k1; K=10**119; de=F(1,10**36); C=10**190
n=0; bad=[]
def ck(name,c):
    global n; n+=1
    if not c: bad.append(name); print("FALSE",name)
ck("gamma<2^60",ga<2**60)
ks=[k1]
for e in range(52,80): ks+=[10**e,2*10**e+7,5*10**e+1]
p=1
while p<k1: p*=2
for i in range(40): ks+=[al*p*2**i, al*p*2**i-1, al*p*2**i+1]
for k in [x for x in ks if x>=k1]:
    S=1
    while 2*S*al<=k: S*=2
    mu=S//be; T=4096*S; R=6133*S; G=mu//10**12
    for h in (k,120*k):
        W=B*h; I=8*W; L=k//(18*mu)
        ck("k/mu",F(k,mu)<=F(81,10)*10**13); ck("h/mu",F(h,mu)<=10**16); ck("mu",mu>10**38)
        ck("z room",F(S,48000)-1>=41000*mu and 41000*mu>5*4400*mu+1)
        ck("m0",4*mu+2+F(4*T,ga)<=6*mu); ck("L",7<=L<=5*10**12); ck("sep",F(h,L+1)<=2160*mu)
        ck("closed",2*(20+11*G+2160*mu+6*mu)<4400*mu)
        ck("k/3",F(k-100,2)-4400*mu>=F(k,3)); ck("comps",F(k,3*L)>=6*mu)
        ck("tasks",18410*S+6+4400*mu<k); ck("R",R<=120*k and 120*h==F(W,5*J)); ck("depth",F(16*W,10*J)>R and F(18*W,10*J)>2*R)
        ck("d values",16*(44*G+80)+120<F(mu,12*10**6)-1); ck("helper room",F(S,40)-1>10*(44*G+80))
        ck("ends windows",4*mu+8*(F(S,1000)+F(mu,10**6))+3<F(9*S,1000)); ck("groups off donors",4*F(S,1000)-4*mu>F(S,1000)+1)
        ck("c0",F(9,10)*F(G,k)>=F(1,10**26) and F(22*G-71,22*k)>=F(9,10)*F(G,k))
        ck("conv",F(5*h,G)+4<=10**29 and 6*h+7*G+36<=7*h)
        ck("Hoeffding",F(8*h,10*J*J*L)>=400); ck("union",400>log(24*J))
        ck("place",F(W,10*J)-1>56*h+3)
        ck("density",F(mu,2)-2-F(20*h,J)-F(7*h,W)*(F(mu,4)+1)>=F(39,100)*mu and F(20*h,J)<=F(mu,10))
        rho=-(-W//mu); don=8*(44*F(W,mu)+1)+2*10**10+16*(4*F(W,mu)+5)+10**6*rho**3
        ck("rho",rho<=2*10**37); ck("donor",don<10**118<K)
        ck("blocks fit",(4*mu+2)*10**6*rho**3>32*W+10); ck("y",2**32*ga<K//2)
        ck("margin",S>4*mu); ck("holes",16*F(mu,10**6)<I)
        ck("F6.3 donor",2*4*2*(F(S,2*mu)+3)+8<2*10**10)
        ck("supplier places",F(2**30*ga,1000)/48-1>=F(2**30*ga,ga) )
        for q in (k,10**6*k):                      # k<=q
            nu=(K+1)*q+10; Z=10**7*(nu+q+I+1)
            ck("case1",F(1,10**26)*de*(C-K)*q/24>Z+1)
            for Th in ((C-K)*q,10**9*C*q,10**60*C*q):
                Z=10**7*(nu+de*Th+q+I+1); ck("case2",F(1,10**26)*(1-de)*Th/24>Z+1); ck("N big",Th>4*(Z+S)+100*W)
            ck("helpers",F(1,10**26)*de*(C-K)*q/2>=q)
ck("case 2: V2 large",k1+100<=k0); ck("200",200<=k0)
ck("sites h",4*14*2*(k1+12)<=120*k1)
# windows of 5.1, in units of T
w=[("z after T/4 leaves",F(1346,4000)<F(39,100)),("z before T/2 leaves",F(39,100)+F(1,4096000)<F(845,2000)),("zA",F(1346,1000)<F(14,10)),("zA in ends",F(141,100)*4096+1<6133+F(11,2)),("leaves in ends",F(1404,1000)*4096+1<6133+F(11,2)),
("low sup",F(3,2)*F(1,8)>F(155,1000)>F(154,1000)>F(1,8) and F(1403,8000)>F(155,1000)),("high sup",F(3,32)<F(96,1000) and F(97,1000)<F(845,8000)),("donor high",F(1346*4,1000)<F(5491,1000) and F(845*8,1000)>F(5509,1000)),("donor low",F(1904*2,1000)<F(5191,1000) and F(1403*4,1000)>F(5509,1000)),
("sup/donor",F(155*32,1000)<F(5191,1000) and F(96*64,1000)>F(5509,1000) and F(154*64,1000)>6),("first scales",F(2*845,1000)>F(3,2))]
for a,b in w: ck(a,b)
print(n,"comparisons,",len(bad),"false")
