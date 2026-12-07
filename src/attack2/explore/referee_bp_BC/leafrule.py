# Leaf rule check: all graceful labellings of trees on n<=9 vertices (labels 0..m)
import sys
def labellings(m):
    edges=[]
    parent=list(range(m+1))
    def find(x):
        while parent[x]!=x: x=parent[x]
        return x
    def rec(d):
        if d==0: yield list(edges); return
        for i in range(0,m-d+1):
            a,b=find(i),find(i+d)
            if a==b: continue
            parent[a]=b; edges.append((i,i+d))
            yield from rec(d-1)
            edges.pop(); parent[a]=a
    yield from rec(m)
tot=0;mis=0;rem=0
for n in range(2,10):
    m=n-1; cnt=0
    for E in labellings(m):
        cnt+=1
        deg=[0]*(m+1)
        for a,b in E: deg[a]+=1; deg[b]+=1
        for v in range(m+1):
            if deg[v]!=1: continue
            e=[x for x in E if v in x][0]; r=e[1]-e[0]
            # actual removal
            sh=lambda x: x-1 if x>v else x
            newE=[(sh(a),sh(b)) for a,b in E if (a,b)!=e]
            actual = sorted(b-a for a,b in newE)==list(range(1,m))
            over={b-a for a,b in E if a<v<b}
            rule = over=={L for L in range(1,m+1) if L>r}
            tot+=1; rem+=actual
            if actual!=rule: mis+=1; print('MISMATCH',E,v)
    print('n=',n,'labellings',cnt)
print('leaf instances',tot,'removable',rem,'mismatches',mis)
