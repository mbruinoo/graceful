from pos import *
from add import build
import random
L=10**15
rng=random.Random(5)
for q,r in ((1/3,.01),(1/8,.01)):
  for H in (3,5,7):
    ws=[0]+[int(r*L*q**(h-1)) for h in range(1,H+1)]
    mu=ws[H]//20+1
    for kind in (lambda r:L, lambda r:r.randrange(L,2*L)):
        N=build(H,rng,ws,kind,True)
        memo={}
        a=pos(N,mu,mu,memo,False)
        nodes=[];
        def walk(N,m,d):
            if N.h==0: return
            a=memo.get((id(N),m)) or pos(N,m,mu,memo,False)
            g=gaps(a,N.size)
            big=[x for x in g if x[1]-x[0] > N.w-2*m]
            interior=[x for x in g if x[0]>0 and x[1]<N.size]
            nodes.append((N.h, len(g), len(big), max((y-x for x,y in interior),default=0)/ws[1], sum(y-x for x,y in big)/N.size))
            walk(N.kids[0],m+N.w,d+1)
        walk(N,mu,0)
        print(q,H,'(height, gaps, gaps longer than the root block, widest interior gap/W1, share in long gaps)',[(h,n,b,round(g,2),round(s,3)) for h,n,b,g,s in nodes])
