import itertools,heapq
def prufer_trees(n):
    if n==2: yield [(0,1)];return
    for seq in itertools.product(range(n),repeat=n-2):
        deg=[1]*n
        for x in seq: deg[x]+=1
        h=[i for i in range(n) if deg[i]==1];heapq.heapify(h);E=[]
        for x in seq:
            l=heapq.heappop(h);E.append((l,x));deg[x]-=1
            if deg[x]==1: heapq.heappush(h,x)
        a=heapq.heappop(h);b=heapq.heappop(h);E.append((a,b));yield E
def graceful_labs(n):
    # all graceful labelled trees as edge lists on 0..n-1 positions, deduped
    seen=set()
    for E in prufer_trees(n):
        # tree on vertices; try permutations -> too many; instead enumerate trees directly on positions
        pass
# direct: enumerate edge sets on positions 0..m with lengths 1..m each once: choose edge for each length
def placements(m):
    res=[]
    def rec(L,edges,):
        if L==0:
            # check tree
            p=list(range(m+1))
            def f(x):
                while p[x]!=x: p[x]=p[p[x]];x=p[x]
                return x
            for a,b in edges:
                fa,fb=f(a),f(b)
                if fa==fb: return
                p[fa]=fb
            res.append(list(edges));return
        for a in range(0,m+1-L):
            edges.append((a,a+L));rec(L-1,edges);edges.pop()
    rec(m,[]);return res
tot=0;mism=0;n_ok=0
for n in range(2,10):
    m=n-1
    for edges in placements(m):
        deg=[0]*n
        for a,b in edges: deg[a]+=1;deg[b]+=1
        for v in range(n):
            if deg[v]!=1: continue
            r=[b-a for a,b in edges if a==v or b==v][0]
            S={b-a for a,b in edges if a<v<b}
            rule = S==set(range(r+1,m+1))
            # actual
            new=sorted((b-a)-(1 if a<v<b else 0) for a,b in edges if a!=v and b!=v)
            act = new==list(range(1,m))
            tot+=1
            if rule!=act: mism+=1;print("MISMATCH",n,edges,v)
            if act: n_ok+=1
    print(n,"vertices done",tot,mism,flush=True)
