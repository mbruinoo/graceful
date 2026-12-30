# tree generators (edge lists on 0..n-1); own code, no external libraries
import random
def rand_tree(n,rng):
    return [(rng.randrange(i),i) for i in range(1,n)]
def capped(n,cap,rng,bias=None):
    # random tree with at most cap leaf neighbours per node
    while True:
        E=[(rng.randrange(max(0,i-(bias or i)),i),i) for i in range(1,n)]
        if maxleaf(n,E)<=cap: return E
        E=fix(n,E,cap,rng)
        if maxleaf(n,E)<=cap: return E
def adj(n,E):
    A=[[] for _ in range(n)]
    for a,b in E: A[a].append(b); A[b].append(a)
    return A
def maxleaf(n,E):
    A=adj(n,E); return max(sum(len(A[w])==1 for w in A[v]) for v in range(n))
def fix(n,E,cap,rng):
    A=[set(x) for x in adj(n,E)]
    for _ in range(20*n):
        bad=[v for v in range(n) if sum(len(A[w])==1 for w in A[v])>cap]
        if not bad: break
        v=rng.choice(bad); L=[w for w in A[v] if len(A[w])==1]
        a,b=rng.sample(L,2)          # hang leaf a below leaf b
        A[v].remove(a); A[a]={b}; A[b].add(a)
    return [(a,b) for a in range(n) for b in A[a] if a<b]
def path(n): return [(i,i+1) for i in range(n-1)]
def caterpillar(sp,leg):
    E=path(sp); n=sp
    for i in range(sp):
        for _ in range(leg): E.append((i,n)); n+=1
    return n,E
def star_of_stars(a,b):
    E=[];n=1
    for i in range(a):
        c=n; E.append((0,c)); n+=1
        for j in range(b): E.append((c,n)); n+=1
    return n,E
def spider(legs,l):
    E=[];n=1
    for i in range(legs):
        p=0
        for j in range(l): E.append((p,n)); p=n; n+=1
    return n,E
def subdivide(n,E,t):
    F=[]
    for a,b in E:
        p=a
        for i in range(t): F.append((p,n)); p=n; n+=1
        F.append((p,b))
    return n,F
def regular(depth,br,leaves):
    E=[];n=1;front=[0]
    for d in range(depth):
        nf=[]
        for v in front:
            for i in range(br): E.append((v,n)); nf.append(n); n+=1
        front=nf
    for v in front:
        for i in range(leaves): E.append((v,n)); n+=1
    return n,E
def colour(n,E):
    A=adj(n,E); s=[0]*n; s[0]=1; st=[0]
    while st:
        v=st.pop()
        for w in A[v]:
            if not s[w]: s[w]=-s[v]; st.append(w)
    return s
def all_trees(n):
    # all trees on n nodes up to isomorphism, by adding leaves and deduplicating
    def canon(m,E):
        A=adj(m,E)
        def code(v,p): return '('+''.join(sorted(code(w,v) for w in A[v] if w!=p))+')'
        return min(code(v,-1) for v in range(m))
    cur=[[]]
    for m in range(2,n+1):
        seen={}
        for E in cur:
            for v in range(m-1):
                F=E+[(v,m-1)]; seen.setdefault(canon(m,F),F)
        cur=list(seen.values()); yield m,cur
