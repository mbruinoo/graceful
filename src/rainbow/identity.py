"""Second-moment identity for alpha-labellings, and the exact equivalence alpha = cyclic host on two intervals.
Coordinates: a = distance of a small-side node from the gap (0..p-1), b = same on the other side (0..q-1), p+q=n;
an edge has length a+b+1. x = a-(p-1)/2, y = b-(q-1)/2.
 sum over edges of pq(x/p - y/q)^2 = (n-1)/12*(2n - n^2/(pq)) + n[ sum_a (deg-(n-1)/p) x^2/p + sum_b (deg-(n-1)/q) y^2/q ]
Checked on every alpha-labelling of every labelled structure to N nodes: grow all edge choices length by length."""
import sys
from fractions import Fraction as F
def check(n):
    tot=bad=mod=0
    for p in range(1,n):
        q=n-p
        E=[[(a,c-a) for a in range(p) if 0<=c-a<q] for c in range(n-1)]
        par=list(range(n))
        def find(par,x):
            while par[x]!=x: x=par[x]
            return x
        st=[]
        def rec(c,par,edges):
            nonlocal tot,bad
            if c==n-1:
                tot+=1
                d=[0]*n
                for a,b in edges: d[a]+=1; d[p+b]+=1
                xa=[F(2*a-p+1,2) for a in range(p)]; yb=[F(2*b-q+1,2) for b in range(q)]
                L=sum(p*q*(xa[a]/p-yb[b]/q)**2 for a,b in edges)
                R=F(n-1,12)*(2*n-F(n*n,p*q))+n*(sum((d[a]-F(n-1,p))*xa[a]**2 for a in range(p))/p+sum((d[p+b]-F(n-1,q))*yb[b]**2 for b in range(q))/q)
                bad+=L!=R
                return
            for a,b in E[c]:
                r,s=find(par,a),find(par,p+b)
                if r!=s:
                    pp=par[:]; pp[r]=s; rec(c+1,pp,edges+[(a,b)])
        rec(0,list(range(n)),[])
    return tot,bad
for n in range(3,int(sys.argv[1])+1): print(n,*check(n),flush=True)
