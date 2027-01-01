"""Every comparison between constants that the page uses.  Exact arithmetic (Fractions).
Quantities per k (sites), per mu, per q, per N are written as ratios."""
from fractions import Fraction as Q
LAM=10**4*2**120; lam=10**16; J=10**40; B=10**43; K=10**241; D=10**400; de=Q(1,10**95); k0=10**151
T=1024; n=0
def c(x,why):
    global n; n+=1; assert x,why
# section 2
c(10**4-30>9970-1,"heads"); c(5000+1103+1100+1103<8400 and 10**4-3*1103>1600 and 5000-3*1103>1600,"range of x")
c(10*Q(2,3)**41*2**56>10**7,"choices in a short forest, per sigma"); c(7*129*Q(3,2)+Q(21*129,14)<1600,"lost choices per sigma"); c(2**56/2-1>10**5,"choices outside"); c(41<=64,"denominators")
# section 3 (unit LAM*q, E=3)
c(200-3-1>12 and 100-3*3-1-1>4*3+1,"room in two piles"); c(100-(3*3+1)-2*3>0,"special piles last")
# sizes: k>=k0, mu between k/(3 lam^2) and k/lam^2, S between k/(2 lam) and k/lam
c(Q(k0,2*lam**2)-1>=Q(k0,3*lam**2),"mu"); hmu=200*3*lam**2; c(hmu==6*10**34,"h/mu")
c(84*k0+129<=200*k0,"h<=200k"); L=Q(3*lam**2,15000); c(L<=2*10**28,"L")
S0=Q(k0,2*lam); c(S0>=2**32*lam and S0>=10**6,"S large"); mu0=Q(k0,3*lam**2); c(mu0>10**100,"mu large")
c(2048*Q(1001,1000)*2+4+Q(1,10)<5000,"fixed slots per mu"); c(Q(1,12000)>Q(1,lam),"windows wide enough")
c(2*(3*10**6+5000+1)+8*2*Q(1,10**12)<10**7,"closed set per mu")
c(9*2*10**7+10**7+1<2*10**8<Q(lam,12*10**5)-1,"extra nodes: narrow window")
c(16*20*Q(1,10**12)+Q(1,10**50)<Q(1,13*10**6),"choices of d per mu")
c(Q(1,2)-Q(10**7+1,lam**2)>Q(1,3),"sites outside the closed set"); c(Q(1,3)*15000>=5000,"one slot per component")
# windows in units of T and S
for lo,hi,prev in((Q(845,1000),Q(1346,1000),[Q(673,1000),Q(3,4)]),(Q(1403,1000),Q(1904,1000),[Q(952,1000),1])): c(all(p<lo for p in prev),"leaf ranges")
c(Q(1552,1000)<Q(1690,1000) and Q(3,2)<Q(1536,1000),"high suppliers in a gap"); c(Q(1,1)<Q(1232,1000) and Q(124,100)<Q(1403,1000),"low suppliers in a gap")
gr=Q(1,500)+Q(1,10**20); c(Q(1371,1000)<Q(11,8)-gr and Q(11,8)+gr<Q(1379,1000),"donors and groups")
z0,z1=Q(39,100),Q(39,100)+Q(1,T*10**5); c(Q(673,2000)<Q(3365,10000)+Q(1,100)<z0 and z1<Q(4225,10000),"z window clear (leaves of scale T/2, T/4)"); c(Q(3,8)<z0,"first scales")
p=Q(155,1000); hp=Q(97,1000); c(p<Q(16,100) and z0-hp>Q(29,100) and z1+p<Q(55,100),"lengths at w and z"); c(1<Q(14,10)-z1 and Q(141,100)-z0<Q(103,100),"lengths to extras in A")
R=Q(3*T,2)-Q(11,4); c(Q(142,100)*T<R,"R beyond all leaves"); c(Q(3,2)-Q(96,1000)<Q(142,100),"last leaf")
c(Q(1371,1000)-Q(155,1000)*8>Q(1,10**5) and Q(1,1000)-Q(1,lam)>Q(1,10**5) and Q(1536,1000)-Q(1379,1000)>Q(1,10**5),"slots against groups")
c(6*R+Q(11,2)+1<10*R,"tasks"); c(10*R/lam+Q(10**7,lam**2)<Q(1,2),"sites for tasks")
# 4.4
c(18*2*10**28*J**3<k0,"second moment"); c(Q(64,10)*Q(hmu,J)<Q(1,100),"prefix difference < mu/100"); c(J%2==0,"J even")
c(Q(B,10*J)-1>=16+3,"greedy"); c(R/lam<Q(B,20*J),"R<W/20J"); c(2*Q(2)/B/4+Q(64,10)*Q(hmu,J)<Q(1,100),"free places per window")
c(Q(49,100)-Q(1,100)>Q(1,10),"rank")
Wmu=hmu*B; c(Wmu==6*10**77,"W/mu"); r=10**78
# expenses
exp_donor=8*(44*Wmu+1)+8+8*(lam//2+3)
exp_first=3+4*2**20+4*2**32*lam+4*lam+3
c(10**6*r**3+exp_donor+exp_first<=K,"K"); c(2*(110*r**3*2)+3*r**2+10<=10**5*r**3,"F"); c(K>=24,"K small")
# 5
c(Q(10**7,256)-1>840 and Q(10**7,256)-1>120,"Lemma 4"); c(Q(1,4)+2*Q(1,10**7)<1,"moduli")
c(2*Q(8,1000)<1,"column shifts"); c(16*Q(1,10**6)<1,"forbidden depths")
# final sizes, per q with N>=D q/2, or per N
I=8*B*200; Zq=10**7*(K+2+I+2); Nq=Q(D,2)
c(Q(1,LAM)-(K+1)/Nq>=Q(1,2*LAM),"weight of the sites"); w2=Q(1,2*LAM)-de; c(w2>=Q(1,4*LAM),"second class")
c(de*Nq/(100*LAM)>=k0,"k large"); c(w2*Nq/(100*LAM)>=k0,"k large, 2")
cap=lambda w:w/(5*10**45)-(9*LAM)/Nq
c(cap(de)>2*Zq/Nq,"capacity, first class"); c(cap(w2)>2*(10**7*de+Zq/Nq),"capacity, second class")
c(Q(1,4)-1/Nq>100*B*200/Nq,"P>100W"); c(Q(1,2)-1/Nq>4*(10**7*de+Zq/Nq),"2V<Q")
c(D<10**5610,"no cost to the joint size")
print("constants:",n,"comparisons hold")
