# Exhaustive enumeration of core data with ALL core leaves on the hub's side.
# usage: enum.py J A q [useO]    (useO=1 default; 0 drops (O) only)
import sys,itertools,time
from fractions import Fraction
sys.setrecursionlimit(10000)
def enum(J,A,q,useO=True,cap=None):
    hubtop=(A%2==1); s=J*q; K=J*A; tot=J*(A+q)
    if A%2==0:
        a=A//2; T=a*J; B=(a+q)*J
    else:
        a=A//2; T=(a+1+q)*J; B=a*J
    topfree=set(range(T)); botfree=set(range(1,B+1))
    hubside = topfree if hubtop else botfree
    colen_used=[False]*K; leaflen_used=[False]*(s+1)
    sols=[]; stems=[]
    def stem(idx,c1min):
        if cap and len(sols)>=cap: return
        if idx==J:
            finish(); return
        # choose path coords c1..cA
        def path(k,c):
            if k>A:
                leaves(c,[],0); return
            pool = topfree if k%2==1 else botfree
            prev=c[-1] if c else 0
            for x in sorted(pool):
                if k==1 and x<c1min: continue
                co=prev+x
                if co>=K or colen_used[co]: continue
                if useO and k>=3 and not x>c[k-3]: continue
                pool.remove(x); colen_used[co]=True
                path(k+1,c+[x])
                pool.add(x); colen_used[co]=False
        def leaves(c,Ls,minx):
            if len(Ls)==q:
                stems.append((tuple(c),tuple(Ls)))
                stem(idx+1,c[0]+1)
                stems.pop(); return
            h=c[-1]
            for x in sorted(hubside):
                if x<minx: continue
                l=abs(h-x)
                if l<1 or l>s or leaflen_used[l]: continue
                hubside.remove(x); leaflen_used[l]=True
                leaves(c,Ls+[x],x+1)
                hubside.add(x); leaflen_used[l]=False
        path(1,[])
    def finish():
        hubs=[st[0][-1] for st in stems]
        tgt=sorted(range(T,T+J)) if hubtop else sorted(range(B+1,B+J+1))
        for dl in itertools.permutations(range(s+1,s+J+1)):
            if sorted(h+d for h,d in zip(hubs,dl))==tgt:
                sols.append(([st[0] for st in stems],[st[1] for st in stems],dl)); return   # one delta suffices
    stem(0,0)
    return sols
def Dn(sol):
    return sum(max(0,c[-1]-x) for c,L in zip(sol[0],sol[1]) for x in L)
if __name__=="__main__":
    J,A,q=map(int,sys.argv[1:4]); useO=(len(sys.argv)<5 or sys.argv[4]!='0')
    t=time.time(); sols=enum(J,A,q,useO)
    want=Fraction(A*J*(J-1),8)
    print('J',J,'A',A,'q',q,'O' if useO else 'noO','#cores(up to stem order, one delta)',len(sols),
          'identity ok on all' if all(Dn(x)==want for x in sols) else 'IDENTITY FAIL','Dn target',want,'%.1fs'%(time.time()-t),flush=True)
