# feven.py BMAX: the written-out lines of F(2; 1, b), b even >= 6 and b odd >= 5 (src/laststep, section 3). For every last move back: is the smaller line par-universal (static peels)?
import sys
from bad import moves,unserved,cut
for b in range(5,int(sys.argv[1])+1):
    if b%2: h=(b+7)//2; N=2*h-1; v,c,B,A,x=0,2*h-2,2*h-3,1,h-1
    else: h=b//2+3; N=2*h; v,c,B,A,x=0,2*h,2*h-2,2,h
    sp=[2*h-1,2*h-4]; E=[(0,c),(0,sp[0]),(0,sp[1]),(A,c),(B,c),(A,x)]
    E+=[tuple(sorted((s,B))) for s in range(1,N+1) if s not in (c,B,A,x,*sp)]; assert sorted(q-p for p,q in E)==list(range(1,N+1)), b
    r,lf=moves(E); pr=[p for p in r if len(p)==2]; L=[p for p in r if len(p)==1]
    print('b',b,'universal',not unserved(E),'singles',L,'pairs',len(pr),'left leaves',sorted({p[0] for p in pr}),'right',sorted({p[1] for p in pr}),'steps to a par-universal line',sum(not unserved(cut(E,p)) for p in r))
