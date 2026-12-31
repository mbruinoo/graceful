def fan(J):
    E=[]
    for h in range(1,J+1):
        a,b,c=(h-1)**2,h*(h-1),h*h
        for i in range(h):
            E+=[(a+h-1+i,b+i),(a+i,b+h+i),(c+h+1+i,b+i),(c+i,b+h+i)]   # (low,high)
    return E
def chk(J):
    E=fan(J); T=2*J*(J+1)
    assert sorted(x+y for x,y in E)==list(range(T))
    adj={}
    for x,y in E:
        u,v=('L',x),('H',y); adj.setdefault(u,[]).append(v); adj.setdefault(v,[]).append(u)
    assert all(len(adj[('H',y)])==2 for y in range(J*(J+1))) and all(len(adj[('L',x)])==2 for x in range(J*J))
    assert all(len(adj.get(('L',x),[]))==(x!=J*J+J) for x in range(J*J,(J+1)**2))
    assert len(adj)==J*J+2*J+J*(J+1)
    seen=set(); paths=[]
    for s in sorted(adj):
        if len(adj[s])==1 and s not in seen:
            p=[s]; prev=None
            while True:
                seen.add(p[-1]); n=[w for w in adj[p[-1]] if w!=prev]
                if not n: break
                prev=p[-1]; p.append(n[0])
            paths.append(p)
    assert len(paths)==J and len(seen)==len(adj)   # no cycle
    return paths
for J in range(1,151): chk(J)
print('J<=150 ok')
for J in (3,5,8):
    print(J,[(len(p),p[0][1]-J*J,p[-1][1]-J*J) for p in chk(J)])
ok=all(all(len(p)<=4*J+1 for p in chk(J)) for J in range(1,61)); print('len<=4J+1',ok)
