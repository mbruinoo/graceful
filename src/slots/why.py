# why.py : what the branches with no slot, and those missing only the middle, share (all branches to 13 nodes)
from feat2 import par
from collections import Counter,defaultdict
T=defaultdict(set);A=defaultdict(Counter);inner=defaultdict(Counter)
def adj(p):
    a=[[] for _ in p]
    for u in range(1,len(p)): a[u].append(p[u]);a[p[u]].append(u)
    return a
def free(a):
    n=len(a);lv=[u for u in range(n) if len(a[u])<2];d=[len(x) for x in a];left=n
    while left>2:
        nx=[];left-=len(lv)
        for u in lv:
            for w in a[u]:
                d[w]-=1
                if d[w]==1: nx.append(w)
        lv=nx
    def c(u,p): return '('+''.join(sorted(c(w,u) for w in a[u] if w!=p))+')'
    return min(c(u,-1) for u in lv)
for l in open('out/s13.txt'):
    m,f,S,b,j=l.split();n=len(m)//2;f,S=int(f),int(S)
    if n<7: continue
    p=par(m);a=adj(p);full=(1<<f)-1;x=A[n]
    if not S: T[n].add(free(a))
    if n<9: continue
    c=[0]*n
    for u in range(1,n): c[u]=1-c[p[u]]
    dm=max(len(a[u]) for u in range(1,n));hubs=[u for u in range(1,n) if len(a[u])==dm]
    same=dm>3 and all(c[u]==0 for u in hubs)
    if f&1:
        q='mid only' if S==full^(1<<f//2) else 'full' if S==full else 'other'
        x[q]+=1;x[q+', crowded node(s) on the root\'s side']+=same
        # legs of 2 on the root
        kids=[u for u in range(1,n) if p[u]==0]
for n in T: print(n,'trees with no slot from any root:',len(T[n]),sorted(T[n],key=len)[:4] if n<9 else '')
for n in A:
    if A[n]: print(n,dict(A[n]))
