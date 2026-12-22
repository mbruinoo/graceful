# models.py : the kinds of trees of the test.  gen(kind,n,rng) -> (adj, v) with v a node of degree 3 or more (random among them).
import random
def prufer(n,r):
    s=[r.randrange(n) for _ in range(n-2)];d=[1]*n
    for x in s: d[x]+=1
    import heapq;h=[i for i in range(n) if d[i]==1];heapq.heapify(h);E=[]
    for x in s:
        l=heapq.heappop(h);E.append((l,x));d[x]-=1
        if d[x]==1: heapq.heappush(h,x)
    E.append((heapq.heappop(h),heapq.heappop(h)));return E
def grow(n,r,base,pick):                                  # add single nodes to a base tree
    E=list(base);k=max((max(e) for e in E),default=0)+1
    while k<n: E.append((pick(E,k),k));k+=1
    return E
def subdiv(E,n,r):                                        # put nodes of degree 2 on random edges up to n nodes
    E=list(E);k=max(map(max,E))+1
    while k<n: i=r.randrange(len(E));a,b=E[i];E[i]=(a,k);E.append((k,b));k+=1
    return E
def adjof(E):
    n=len(E)+1;A=[[] for _ in range(n)]
    for a,b in E: A[a].append(b);A[b].append(a)
    return A
def gen(kind,n,r):
    while True:
        if kind=='uniform': E=prufer(n,r)
        elif kind=='caterpillar': m=r.randint(n//3,2*n//3);E=grow(n,r,[(i,i+1) for i in range(m-1)],lambda E,k:r.randrange(m))
        elif kind=='lobster':
            m=r.randint(n//4,n//2);E=[(i,i+1) for i in range(m-1)];k=m;mid=[]
            while k<n:
                if not mid or r.random()<.5: E.append((r.randrange(m),k));mid.append(k)
                else: E.append((r.choice(mid),k))
                k+=1
        elif kind=='thin': E=subdiv(prufer(max(6,n//3),r),n,r)
        elif kind=='crowded':
            b=prufer(max(6,n//2),r);c=[r.randrange(max(6,n//2)) for _ in range(r.randint(1,4))];E=grow(n,r,b,lambda E,k:r.choice(c))
        elif kind=='legsonly':                            # a random tree without leaves on branch nodes: every leaf edge gets at least one more node
            b=prufer(max(5,n//3),r);d={}
            for x,y in b: d[x]=d.get(x,0)+1;d[y]=d.get(y,0)+1
            lf=[x for x in d if d[x]==1]
            if len(b)+1+len(lf)>n: continue
            k=len(b)+1;E=list(b)
            for x in lf: E.append((x,k));k+=1
            E=subdiv(E,n,r)
        elif kind=='farleaf':                             # no branch node next to another branch node: every edge between branch nodes is divided; leaves stay
            b=prufer(max(6,n//2),r);d={}
            for x,y in b: d[x]=d.get(x,0)+1;d[y]=d.get(y,0)+1
            E=[];k=len(b)+1
            for x,y in b:
                if d[x]>2 and d[y]>2: E+=[(x,k),(k,y)];k+=1
                else: E.append((x,y))
            if k>n: continue
            hubs=[x for x in d if d[x]>2]
            if not hubs: continue
            E=grow(n,r,E,lambda E,k:r.choice(hubs))
        A=adjof(E);B=[i for i in range(n) if len(A[i])>2]
        if B and len(E)==n-1: return A,r.choice(B)
KINDS=['uniform','caterpillar','lobster','thin','crowded','legsonly','farleaf']
