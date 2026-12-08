from ref import *
from ref2 import L
def star(s): return frozenset((i,s) for i in range(s))
seeds=[frozenset({(0,1)}),path_edges([0,2,1]),path_edges([2,0,1])]
def to_seed_generic(E):
    """peel any two nonadjacent leaves greedily (DFS) until seed; used for E,F where steps are stated"""
    pass
# lemma 7 b=1
for a in range(1,40):
    E,A,B,Cc=L(a,1,1); assert graceful(E)
    X,Y=sorted((A[-1],B[-1])); P=peel(E,X,Y)
    assert P==path_edges(Z(a)),a      # L(a-1,0,1)=Z(a)=T_0 of a-1
    assert graceful(P) and is_D(P,E)
print("lemma7 b=1 ok (lands on Z(a), not covered by Theorem B literally: b'=0)")
# Corollary E
for x in range(1,61):
    Z1=Z(x+1); Te=path_edges(Z1); t=x+1
    assert max(b for a,b in Te)==t
    T0=layer(Te,t,0)[0]
    d=deg(T0); assert d[x+2]==3
    assert (0,x+2) in T0 and (1,x+2) in T0
    P=peel(T0,0,1)
    assert P==comp(path_edges(Z(x))),x
    assert is_D(P,T0) if x<=25 else True
    for b in (1,2,3,4,7):
        peel_layers(Te,t,b,x<=12)
        Eb=layer(Te,t,b)[0]
    # shape
    Eb=layer(Te,t,3)[0]; d=deg(Eb); hubs=[v for v in d if d[v]==4]; assert len(hubs)==1
print("cor E ok")
for s in range(0,120):
    St=star(s) if s>0 else frozenset(); t=s
    T0=layer(St,t,0)[0]
    E=T0; k=0
    while len(E)>2:
        d=deg(E); c=max(d,key=d.get); assert d[c]==len(E)
        assert (0,c) in E and (1,c) in E
        P=peel(E,0,1); assert graceful(P)
        if len(E)<30: assert is_D(P,E)
        E=P; k+=1
    assert E in seeds or len(E)==1
    for b in (1,2,5):
        peel_layers(St,t,b,s<=8)
print("cor F ok")
