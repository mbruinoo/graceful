# Referee Z: build S(J,4,M) labelling from README skeleton + my P(k); check from definitions.
import sys, random
from zp import P, checkP
def build(k,M,pairs=None):
    J=2*k
    assert k%2==0
    pairs=P(k) if pairs is None else pairs
    r=[J-1,0]+[J-c for c in range(2,J)]
    w=[J-1-c for c in range(J)]
    w[k-2],w[k-1],w[k]=k,k-1,k+1
    hubleaves={}
    def add(h,l): hubleaves.setdefault(h,[]).append(l)
    # cross
    for H in range(J+1,2*J-2,2): add(H,2*H+2)
    for H in range(2*J+5,3*J,2): add(H,2*H-2*J)
    add(2*J,2*J+3); add(2*J,2*J+6); add(2*J+2,3*J+3); add(2*J+2,4*J); add(2*J-3,2*J-2)
    for h,l in pairs: add(2*h-1,2*l-1)
    stems=[]
    for c in range(J):
        u1=c; b2=J+r[c]-c; u3=J+c; b4=2*J+w[c]-c; dl=2*J+1+c
        stems.append((u1,b2,u3,b4,dl))
    m=J*(4+M)
    edges=[]; lab=[0]; names=[]
    hubset=set()
    for c,(u1,b2,u3,b4,dl) in enumerate(stems):
        assert b4 not in hubset; hubset.add(b4)
        ls=hubleaves.get(b4,[])
        assert len(ls)==2,(c,b4,ls)
        ls=list(ls)+[b4+dl+J*t for t in range(M-2)]
        x1,x2,x3,x4=m-u1,b2,m-u3,b4
        edges+=[(0,x1),(x1,x2),(x2,x3),(x3,x4)]+[(x4,l) for l in ls]
    assert set(hubleaves)<=hubset, set(hubleaves)-hubset
    return m,edges
def check(m,edges,J,M):
    errs=[]
    verts=set()
    for a,b in edges: verts.add(a);verts.add(b)
    if len(edges)!=m or len(verts)!=m+1 or verts!=set(range(m+1)): errs.append('labels')
    L=sorted(abs(a-b) for a,b in edges)
    if L!=list(range(1,m+1)): errs.append('lengths')
    # degree check: S(J,4,M)
    deg={}
    for a,b in edges: deg[a]=deg.get(a,0)+1; deg[b]=deg.get(b,0)+1
    if deg[0]!=J: errs.append('centre deg')
    from collections import Counter
    cnt=Counter(deg.values())
    # degrees: centre J, hubs M+1 (J of them), other path vertices 2 (2J), leaves 1 (JM)
    exp=Counter(); exp[J]+=1; exp[M+1]+=J; exp[2]+=3*J; exp[1]+=J*M
    if J==M+1 or J==2 or M+1==2: pass
    else:
        if cnt!=exp: errs.append('degree seq')
    # growth: longest first, exactly one foot already used
    es=sorted(edges,key=lambda e:-abs(e[0]-e[1]))
    used=set(es[0]); 
    for a,b in es[1:]:
        if (a in used)+(b in used)!=1: errs.append('growth'); break
        used.add(a);used.add(b)
    # decrease along paths from 0 (rooted at label 0): lengths strictly decrease going outward
    adj={}
    for a,b in edges: adj.setdefault(a,[]).append(b); adj.setdefault(b,[]).append(a)
    stack=[(0,None,10**9)]; seen=set([0]); bad=False
    while stack:
        x,p,pl=stack.pop()
        for y in adj[x]:
            if y==p: continue
            l=abs(x-y)
            if l>=pl: bad=True
            stack.append((y,x,l))
    if bad: errs.append('decrease')
    return errs
if __name__=="__main__":
    ks=eval(sys.argv[1]); Ms=eval(sys.argv[2])
    nb=0; n=0
    for k in ks:
        if checkP(k): print('P fails',k); nb+=1; continue
        for M in Ms:
            m,e=build(k,M); er=check(m,e,2*k,M); n+=1
            if er: print(k,M,er); nb+=1
    print('trees',n,'bad',nb)
