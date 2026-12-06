# Referee V: trees from README skeleton + P(k) pairing; checks graceful + growth (lengths strictly decrease from label 0)
import sys
from collections import defaultdict
from pkV import pairs, inclass, check

def build(k, P, M):
    J=2*k; A=4; q=2
    assert k%2==1 and M>=2
    r=[J-1,0]+[J-c for c in range(2,J)]
    w=[J-1-c for c in range(J)]
    w[k-2],w[k-1],w[k]=k,k-1,k+1
    assert sorted(r)==list(range(J)) and sorted(w)==list(range(J))
    leaves=defaultdict(list)
    # cross
    for h in range(J+1,2*J-2,2): leaves[h].append(2*h+2)
    for h in range(2*J+5,3*J,2): leaves[h].append(2*h-2*J)
    leaves[2*J]+= [2*J-2,2*J+3]
    leaves[2*J+2]+=[3*J+3,4*J]
    leaves[2*J+7].append(2*J+6)
    for h,f in P: leaves[2*h-1].append(2*f-1)
    stems=[]
    for c in range(J):
        u1=c; b2=J+r[c]-c; u3=J+c; b4=2*J+w[c]-c; d=2*J+1+c
        stems.append((u1,b2,u3,b4,d))
    hubs=sorted(s[3] for s in stems)
    assert all(len(leaves[h])==2 for h in hubs),[ (h,leaves[h]) for h in hubs if len(leaves[h])!=2][:5]
    assert set(leaves)==set(hubs),(set(leaves)-set(hubs))
    m=J*(A+M)
    edges=[]; lab={}
    nid=[0]
    def new(l):
        v=nid[0]; nid[0]+=1; lab[v]=l; return v
    root=new(0)
    R=M-q
    for (u1,b2,u3,b4,d) in stems:
        a=new(m-u1); b=new(b2); cc=new(m-u3); hh=new(b4)
        edges+= [(root,a),(a,b),(b,cc),(cc,hh)]
        for l in leaves[b4]+[b4+d+J*t for t in range(R)]:
            edges.append((hh,new(l)))
    return m,lab,edges,root

def verify(m,lab,edges,root):
    n=m+1
    if len(lab)!=n: return 'nverts'
    if sorted(lab.values())!=list(range(n)): return 'labels'
    if len(edges)!=m: return 'nedges'
    L=sorted(abs(lab[a]-lab[b]) for a,b in edges)
    if L!=list(range(1,m+1)): return 'lengths'
    adj=defaultdict(list)
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    # connected tree, root label 0, strictly decreasing
    seen={root}; stack=[(root,None,10**9)]
    while stack:
        v,p,pl=stack.pop()
        for u in adj[v]:
            if u==p: continue
            l=abs(lab[u]-lab[v])
            if l>=pl: return 'not decreasing'
            if u in seen: return 'cycle'
            seen.add(u); stack.append((u,v,l))
    if len(seen)!=n: return 'disconnected'
    return 'ok'

if __name__=='__main__':
    ks=[int(x) for x in sys.argv[1].split(',')]; Ms=[int(x) for x in sys.argv[2].split(',')]
    bad=0;cnt=0
    for k in ks:
        P=pairs(k)
        assert check(k,P)=='ok'
        for M in Ms:
            r=verify(*build(k,P,M)); cnt+=1
            if r!='ok': bad+=1; print('BAD',k,M,r)
    print(cnt,'trees; bad',bad)
