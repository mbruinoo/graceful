# Referee, one strip per hub: exponents in exact fractions, written from the two pages. Units of n.
from fractions import Fraction as F
print("Theorem 1, h=n^1/9, m=n^2/9, w=n^1/9, k*=n^2/3, M~n")
e=F(1,9); h,m,w,k=e,2*e,e,F(2,3); B=1-m; H=1-k; rho=h-B/2; S=1-h
T={'hub up':-h,'aside S':S-1,'aside m+h':m-1,'rho':rho,'E':w-m,'1/w':-w,'sum q eta':rho,
 'match j>=1':h-B/3,'match j=0':(k-m-B)/3,'fourth root':F(3,4)*h-B/4,'sqrt(hL/B)':(h-B)/2,'Z_H/B':H-B,
 'm H^2/n':m+2*H-1,'sqrt(mH/n)':(m+H-1)/2,'mH/n':m+H-1}
for a,v in T.items(): print(f'  {a:14s}{v}')
print('  largest',max(T.values()),'| min strip k*B/n =',k+B-1,'vs shift |H| =',H)
def t2(tag):
    c=F(1,91); N=91; h,w,m,kk,thin=F(302,100),F(102,100),F(506,100),F(486,10),F(604,100)
    H=N-kk; B=N-m; need=1+h+thin
    # (lhs, strict upper bound), units of c
    T={'S/rho^2':(2-h,-1),'4th root':(-(B-3*thin)/4,-need),'match j>=1':(-(B-2*thin-h)/3,-need),
     'match j=0':(-(B-2*thin-(kk-m))/3,-need),'sqrt(L/qB)':(-(B-thin)/2,-need),'Z_H/B':(H-B,-need),
     'hw/m':(h+w-m,-1),'(4) third':(F(3,2)*h+(m+thin-N)/2,-1),'(4) fourth':(2*h+m+thin-N,-1),'1/w':(-w,-1),
     'U thin':(h-thin,-3),'U tails':(-h,-3),'U in E':(w-m,-3),'U left-overs':(-need,-3),
     'shift: m|H|/k*':(m+H-kk,-1),'chance: m/k*':(m-kk,-2),'numbers m':(m-N,-1),'numbers |H|':(H-N,-1)}
    bad=[a for a,(x,y) in T.items() if not x<y]
    print(tag,'fails:',bad,' least slack',min(y-x for x,y in T.values()),'c')
    for a,(x,y) in T.items(): print(f'  {a:16s}{float(x):9.3f}c < {float(y):8.3f}c')
    return N,h,m,kk,thin,H
N,h,m,kk,thin,H=t2('Theorem 2, c=1/91')
print("The gap: high hubs with mostly tailed pieces (k_s = tops to serve)")
R=N-kk-h          # number of such hubs: each owns k* (h+2) nodes
print('  |H| =',float(R),'c ; choose k_s ~ m|H| =',float(m+R),'c  < k* =',float(kk),'c')
print('  left over >= ~ m|H|^2 =',float(m+2*R),'c ; (4) allows n^(1-10.06c) =',float(N-1-h-thin),'c ; exceeds:',m+2*R>N-1-h-thin)
print("Repair 2: strip floor((1-th/4)B k_s/k)+floor(th B/(4|H|)), k_s=tops to serve")
B=N-m; E=-1+B-H
print('  E/|H| =',float(E-H),'c (>0 needed)  chance th^2 k/(|H| m), k>=n^(1-thin):',float(-2+N-thin-H-m),'c (>0 needed)')
