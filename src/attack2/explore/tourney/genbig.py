# genbig.py SEED COUNT SIZES... : random trees, lines "tag u v u v ..."
# families: uni (uniform, Pruefer), thin (attach to a vertex of degree<=2, so max degree 3, long),
#           leafy (attach to a random vertex, then half the new vertices as leaves of random vertices), spider3 (3 random legs)
import sys, random
seed=int(sys.argv[1]); cnt=int(sys.argv[2]); sizes=[int(x) for x in sys.argv[3:]]
R=random.Random(seed)
def pruefer(n):
    s=[R.randrange(n) for _ in range(n-2)]; deg=[1]*n
    for x in s: deg[x]+=1
    E=[]; import heapq
    h=[i for i in range(n) if deg[i]==1]; heapq.heapify(h)
    for x in s:
        l=heapq.heappop(h); E.append((l,x)); deg[x]-=1
        if deg[x]==1: heapq.heappush(h,x)
    a=heapq.heappop(h); b=heapq.heappop(h); E.append((a,b)); return E
def thin(n):
    E=[]; deg=[0]*n
    for v in range(1,n):
        while True:
            u=R.randrange(max(0,v-6),v)  # recent vertex: long and thin
            if deg[u]<=2 and (u>0 or deg[0]<2): break
        E.append((u,v)); deg[u]+=1; deg[v]+=1
    return E
def leafy(n):
    k=n//2; E=pruefer(k)
    for v in range(k,n): E.append((R.randrange(k),v))
    return E
def spider(n):
    m=n-1; a=R.randint(1,m-2); b=R.randint(1,m-a-1); c=m-a-b; E=[]; nxt=1
    for L in (a,b,c):
        prev=0
        for _ in range(L): E.append((prev,nxt)); prev=nxt; nxt+=1
    return E
for n in sizes:
    for fam,f in (("uni",pruefer),("thin",thin),("leafy",leafy),("spider",spider)):
        for i in range(cnt):
            E=f(n); print(f"{fam}{n}_{i}",' '.join(f"{u} {v}" for u,v in E))
