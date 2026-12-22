# printed.py : the six start lines printed in section 3 and the rows of the first table, tested from the definition: K = 1..12 and 50, 200, every m to 40, leaves 1..3, both sides.
from defs import *; from rules import *
ST=[((2,),1,[0,3,2,1]),((2,),5,[0,7,3,4,2,5,6,1]),((2,),9,[0,11,3,8,2,9,5,6,4,7,10,1]),((3,),3,[0,3,2,4,6,1,5]),((3,),4,[0,4,3,5,2,7,1,6]),((3,),8,[0,8,3,9,2,6,5,7,4,11,1,10])]
reach={(2,):set(),(3,):set()}; bad=n=0
for A,m,sl in ST:
    E=[(i-1,i) for i in range(1,m+1)]+[(0 if i==m+1 else i-1,i) for i in range(m+1,m+1+A[0])]; s=dict(enumerate(sl)); q=m; y=m+A[0]; c=throat(E,s)
    ok=graceful(E,s) and s[0]==0 and comes_off(E,s,y) and not between(s,y,q,c) and depth(s,q,c)==1
    print('start',A,m,'graceful, tip, throat, depth 1:',ok,'throat before slot',c)
    mm=m
    while mm<=40:
        reach[A].add(mm)
        for l in (1,2,3):
            F,r=list(E),dict(s)
            for _ in range(l): k=max(r)+1; r[k]=len(r); F.append((0,k))
            for K in list(range(1,13))+[50,200]:
                G,z,new=put(F,r,q,sorted(nest(K,1)),throat(F,r)); n+=1
                deg={}; 
                for a,b in G: deg[a]=deg.get(a,0)+1; deg[b]=deg.get(b,0)+1
                bad+=not(graceful(G,z) and z[0]==0 and comes_off(G,z,y) and deg[0]==2+l and deg[q]==K+1 and deg[y]==1)
        E,s,new=put(E,s,q,[ring(1)],throat(E,s)); q=new[0][-1]; mm+=3
print('trees',n,'wrong',bad); print({A:[m for m in range(1,41) if m not in r] for A,r in reach.items()})
