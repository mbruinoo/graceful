# Referee twobr_B: on every graceful line of a tree on n nodes (v on slot 0), join two lines when one comes from the other by
# hanging a set Z of nodes (none on v) straight onto v, tested from the definition (no use of loops). Size = |Z|.
# Then the least K for which the star reaches L by steps of size at most K, folds and unfolds mixed freely, is compared with the
# longest loop of pi. Also: the number of lines of the path with its end on slot 0.
import sys
from itertools import combinations
def lines(n):
    out=[]
    def rec(d,comp,E):
        if d==0: out.append(tuple(E)); return
        for x in range(n-d):
            a,b=comp[x],comp[x+d]
            if a!=b: rec(d-1,[a if t==b else t for t in comp],E+[(x,x+d)])
    rec(n-1,list(range(n)),[]); return out
def parents(n,E):
    A=[[] for _ in range(n)]
    for x,y in E: A[x].append(y);A[y].append(x)
    p=[None]*n;p[0]=-1;q=[0]
    for u in q:
        for w in A[u]:
            if p[w] is None:p[w]=u;q.append(w)
    return tuple(p)
for n in range(3,int(sys.argv[1])+1):
    P=[parents(n,E) for E in lines(n)]; idx={p:i for i,p in enumerate(P)}
    e=[]
    for p in P:
        F=[c for c in range(1,n) if p[c]]
        for k in range(1,len(F)+1):
            for Z in combinations(F,k):
                q=list(p)
                for c in Z:q[c]=0
                if tuple(q) in idx:e.append((k,idx[p],idx[tuple(q)]))
    e.sort(); r=list(range(len(P)))
    def f(i):
        while r[i]!=i:r[i]=r[r[i]];i=r[i]
        return i
    star=idx[(-1,)+(0,)*(n-1)]; need={star:0}; k0=0
    for K in range(1,n):
        for k,i,j in e:
            if k==K:r[f(i)]=f(j)
        for i in range(len(P)):
            if i not in need and f(i)==f(star):need[i]=K
    bad=0
    for i,p in enumerate(P):
        s=set();m=0
        for c in range(1,n):
            z=0
            while c not in s:s.add(c);c=abs(c-p[c]);z+=1
            m=max(m,z)
        if i!=star and need.get(i)!=m:bad+=1
    ends=sum(1 for p in P if max([p.count(c) for c in range(n)])<=1)
    print("n",n,"lines",len(P),"least step size differs from longest loop:",bad,"(star: needs 0, longest loop 1) | path lines with an end on slot 0:",ends)
