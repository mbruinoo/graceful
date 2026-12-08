# verify_chain.py FILE... : replays a build written by ldsearch from the definitions only.
# Checks: start is one edge of the tree with labels 0,1; every step inserts one (L) or two (D) new labels, shifts old
# ones, attaches each new vertex as a leaf to an already placed neighbour in the target tree; after every step the
# labels are 0..m and the edge differences are exactly 1..m; at the end every vertex of the tree is placed.
import sys
def check(path):
    L=[l.split() for l in open(path)]
    t=list(map(int,L[0][1:])); E=set(frozenset(t[i:i+2]) for i in range(0,len(t),2)); n=len(E)+1
    a,b=int(L[1][1]),int(L[1][2]); assert frozenset((a,b)) in E
    lab={a:0,b:1}; nL=nD=0
    def graceful():
        m=len(lab)-1; assert sorted(lab.values())==list(range(m+1))
        d=sorted(abs(lab[u]-lab[v]) for u,v in map(tuple,E) if u in lab and v in lab)
        assert d==list(range(1,m+1)),(path,m)
    graceful()
    for l in L[2:]:
        x=list(map(int,l[1:])); m=len(lab)-1; inv={z:v for v,z in lab.items()}
        if l[0]=='L':
            g,p,w=x; assert 0<=g<=m+1 and w not in lab; u=inv[p]; assert frozenset((u,w)) in E
            lab={v:z+(z>=g) for v,z in lab.items()}; lab[w]=g; nL+=1
        else:
            g1,g2,pa,wa,pb,wb=x; assert 0<=g1<=g2<=m+1 and wa not in lab and wb not in lab and wa!=wb
            u,v=inv[pa],inv[pb]; assert frozenset((u,wa)) in E and frozenset((v,wb)) in E
            lab={y:z+(z>=g1)+(z>=g2) for y,z in lab.items()}; lab[wa]=g1; lab[wb]=g2+1; nD+=1
        graceful()
    assert len(lab)==n
    return n,nL,nD
ok=0
for p in sys.argv[1:]:
    n,a,b=check(p); ok+=1
print(f"{ok} chains verified from the definition")
