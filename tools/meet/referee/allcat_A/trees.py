"""Independent count of the trees: grow all caterpillars with max degree 3 leaf by leaf, up to isomorphism (AHU),
and compare with the number of words up to reversal used by witness.cpp. Also the excused half-places."""
import sys
def canon(adj):
    n=len(adj); deg=[len(a) for a in adj]; left=n; layer=[v for v in range(n) if deg[v]<=1]
    while left>2:
        left-=len(layer); new=[]
        for v in layer:
            for u in adj[v]:
                deg[u]-=1
                if deg[u]==1: new.append(u)
        layer=new
    def f(v,p): return '('+''.join(sorted(f(u,v) for u in adj[v] if u!=p))+')'
    return min(f(c,-1) for c in layer)
def cat(adj):
    inner=[v for v in range(len(adj)) if len(adj[v])>1]; s=set(inner)
    return all(sum(u in s for u in adj[v])<=2 for v in inner)
def words(m):
    if m==0: return ['']
    return [w+'0' for w in words(m-1)]+([w+'1' for w in words(m-2)] if m>1 else [])
def ones(n):  # impossible (i),(ii) on half the places, straight from the statement
    t=0
    for w in words(n-2):
        if w>w[::-1]: continue
        # adjacency of the tree
        L=len(w)+2; e=[(i,i+1) for i in range(L-1)]; k=L
        for i,c in enumerate(w):
            if c=='1': e.append((i+1,k)); k+=1
        d=[0]*n; col=[0]*n
        for a,b in e: d[a]+=1; d[b]+=1; col[b]=1-col[a]
        two=[v for v in range(n) if d[v]==2]
        if len(two)==1:
            R=col.count(col[two[0]]); assert R%2==1; t+=sum(1 for p in range(1,R,2) if 2*p<=R-1)
        if len(two)==n-2 and n%4==1: t+=2
    return t
level={canon([[1],[0]]):[[1],[0]]}
for n in range(3,int(sys.argv[1])+1):
    new={}
    for adj in level.values():
        for v in range(n-1):
            if len(adj[v])<3:
                a=[list(x) for x in adj]+[[v]]; a[v].append(n-1)
                if cat(a): new.setdefault(canon(a),a)
    level=new; w=sum(x<=x[::-1] for x in words(n-2)); print(n,len(level),w,'OK' if len(level)==w else 'DIFFERENT')
print('excused, half the places:',{n:ones(n) for n in range(11,24,2)})
