# shared by corollary.py and remarks.py
from itertools import combinations
def lines(m):
    out=[]
    def rec(d,e,q):
        if d==0:out.append(tuple(e));return
        for i in range(m-d):
            a,b=q[i],q[i+d]
            if a!=b:rec(d-1,e+[(i,i+d)],[a if x==b else x for x in q])
    rec(m-1,[],list(range(m)));return out
def gr(e,m,S=()):
    f=lambda s:s-sum(x<s for x in S)
    return sorted(f(b)-f(a) for a,b in e if a not in S and b not in S)==list(range(1,m-len(S)))
def an(e,m,mark=None):# leaf -> class key (root slot 0, optional marked dot), served leaves avoiding the marked dot, code
    A=[[] for _ in range(m)]
    for a,b in e:A[a].append(b);A[b].append(a)
    cd=[None]*m;key=[None]*m
    def f(v,p):cd[v]=('[' if v==mark else '(')+''.join(sorted(f(u,v) for u in A[v] if u!=p))+')';return cd[v]
    f(0,-1)
    def g(v,p,k):
        key[v]=k+(cd[v],)
        for u in A[v]:
            if u!=p:g(u,v,key[v])
    g(0,-1,())
    lf=[x for x in range(1,m) if len(A[x])==1]
    return lf,key,cd[0]
def served(e,m,lf):
    one={x for x in lf if gr(e,m,(x,))};s=set(one)
    for x,y in combinations([x for x in lf if x not in one],2):
        if gr(e,m,(x,y)):s|={x,y}
    return s
