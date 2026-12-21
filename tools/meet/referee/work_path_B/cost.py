#!/usr/bin/env python3
"""cost.py (referee path_B): the least possible largest number of waiting dots, any class, gracefulness ignored.
cost(T) = min over a start dot r of c_r(T), with c = 0 at a leaf, else max(1, c1, c2 + 1), c1 >= c2 the two largest costs of the child branches.
  python3 cost.py brute 300   against exhaustive search over all builds (start edge, moves of one or two leaves on old dots) and against pathwidth
  python3 cost.py trees       the trees named in the report"""
import sys, random
sys.setrecursionlimit(10**5)
def adj(E):
    A={}
    for a,b in E: A.setdefault(a,[]).append(b); A.setdefault(b,[]).append(a)
    return A
def c(A,u,p,memo):
    if (u,p) not in memo:
        L=sorted((c(A,w,u,memo) for w in A[u] if w!=p),reverse=True)
        memo[u,p]=0 if not L else max(1,L[0],L[1]+1 if len(L)>1 else 0)
    return memo[u,p]
def cost(E):
    A=adj(E); m={}; return min(c(A,r,None,m) for r in A)
def waiting(N,S,n): return sum(1 for v in range(n) if S>>v&1 and N[v]&~S)
def masks(E):
    n=len(E)+1; N=[0]*n
    for a,b in E: N[a]|=1<<b; N[b]|=1<<a
    return n,N
def brute(E,two):                      # least largest number of waiting dots over whole moves
    n,N=masks(E); full=(1<<n)-1; best={}
    for a,b in E: S=1<<a|1<<b; best[S]=waiting(N,S,n)
    layer=[[] for _ in range(n+1)]; layer[2]=list(best)
    for k in range(2,n):
        for S in layer[k]:
            f=[v for v in range(n) if not S>>v&1 and N[v]&S]
            for i,x in enumerate(f):
                for P in [S|1<<x]+([S|1<<x|1<<y for y in f[:i]] if two else []):
                    w=max(best[S],waiting(N,P,n))
                    if P not in best: best[P]=w; layer[bin(P).count('1')].append(P)
                    elif w<best[P]: best[P]=w
    return best[full]
def pwb(E):
    n,N=masks(E); best=[0]*(1<<n)
    for S in range(1,1<<n): best[S]=max(waiting(N,S,n),min(best[S&~(1<<v)] for v in range(n) if S>>v&1))
    return best[-1]
def layout(E):                          # pathwidth from above: best of a few orders "main path, side branches in turn"; the largest count is what is returned
    A=adj(E)
    def comp(S,x):
        T={x}; st=[x]
        while st:
            for z in A[st.pop()]:
                if z in S and z not in T: T.add(z); st.append(z)
        return T
    def far(S,x):                        # longest path from x inside S
        st=[(x,None)]; P={x:None}
        for u,p in st: st+=[(z,u) for z in A[u] if z in S and z!=p]; P[u]=p
        r=[st[-1][0]]
        while P[r[-1]] is not None: r.append(P[r[-1]])
        return r
    def val(S):                          # order for S: try the longest path, and each path of 1 or 3 dots round a dot of high degree
        S=frozenset(S)
        if S in M: return M[S]
        c=[far(S,far(S,next(iter(S)))[0])]
        if len(c[0])<len(S):
            for u in S:
                nb=[z for z in A[u] if z in S]
                if len(nb)==max(len([z for z in A[y] if z in S]) for y in S): c+=[[u]]+([[nb[i],u,nb[j]] for i in range(len(nb)) for j in range(i)] if len(nb)<4 else [])
        best=None
        for P in c[:12]:
            o=[]; k=1 if len(S)>1 else 0; R0=S-set(P)
            for u in P:
                o.append(u)
                for z in A[u]:
                    if z in R0: q=val(comp(R0,z)); k=max(k,q[0]+1); o+=q[1]
            if best is None or k<best[0]: best=(k,o)
        M[S]=best; return best
    M={}; k,o=val(A); pl=set(); w=0
    assert sorted(o)==sorted(A)
    for u in o: pl.add(u); w=max(w,sum(1 for x in pl if any(z not in pl for z in A[x])))
    return w
def join3(F):                           # three rooted trees (root 0) on a new dot 0
    E=[]; o=1
    for X in F: n=len(X)+1; E+= [(0,o)]+[(a+o,b+o) for a,b in X]; o+=n
    return E
def s(k): return [(0,1)] if k==1 else join3([s(k-1)]*2)     # smallest rooted branch of cost k: 2, 5, 11, 23, 47 dots
def C(k): return join3([s(k-1)]*3)                          # smallest tree of cost k: 7, 16, 34, 70, 142 dots
def sep(k):
    E=[(0,1)]
    for _ in range(k-1): E=join3([E]*3)
    return E
if sys.argv[1]=='brute':
    R=random.Random(5); bad=0; H={}
    for t in range(int(sys.argv[2])):
        n=R.randint(3,12); k=R.choice((2,3,12)); E=[(R.randrange(max(0,j-k),j),j) for j in range(1,n)]
        a=(brute(E,False),brute(E,True),cost(E)); q=pwb(E); bad+= len(set(a))>1 or q>a[0]; H[q,a[0]]=H.get((q,a[0]),0)+1
    print('trees',sys.argv[2],'bad',bad,'(pathwidth, cost):',H)
else:
    for nm,E in [('C(%d)'%k,C(k)) for k in range(2,6)]+[('Sep%d'%k,sep(k)) for k in range(2,5)]: print(nm,'dots',len(E)+1,'pathwidth at most',layout(E),'cost',cost(E),flush=True)
    print('C(3) exhaustive:',brute(C(3),True)); print('C(5):',' '.join('%d-%d'%e for e in C(5)))
