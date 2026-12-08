import random, itertools
from ref import *
random.seed(7)
# Lemma 5
for m in range(3,200):
    E=path_edges(Z(m)); X,Y=0,Z(m)[m]
    X,Y=sorted((X,Y))
    P=peel(E,X,Y)
    assert P==comp(path_edges(Z(m-2))),m
    assert is_D(P,E) if m<=60 else True
print("lemma5 ok")
# Theorem A for random graceful trees: generate by random forward D moves
def forward(P,m):
    opts=[]
    for g1 in range(m+2):
        for g2 in range(g1,m+2):
            f=lambda z:z+(z>=g1)+(z>=g2)
            old=[(f(a),f(b)) for a,b in P]
            lens=sorted(b-a for a,b in old)
            X,Y=g1,g2+1
            vs=[f(z) for z in range(m+1)]
            for p in vs:
              for q in vs:
                E=frozenset(old)|{tuple(sorted((X,p))),tuple(sorted((Y,q)))}
                if graceful(E): opts.append(E)
    return opts
def rand_tree(m):
    P=random.choice([frozenset({(0,1)}),path_edges([0,2,1]),path_edges([2,0,1])]); k=len(P)
    while k<m:
        P=random.choice(forward(P,k)); k+=2
    return P
cnt=0
for _ in range(300):
    m=random.choice([2,3,4,5,6,7,8,9,10,11,12])
    T=rand_tree(m) if m>=2 else None
    t=len(T)
    for b in range(1,8):
        peel_layers(T,t,b,True)
    cnt+=1
print("theoremA random trees",cnt,"ok")
# L(a,b,c) and lemma 7
def L(a,b,c):
    C=a+b+1; m=a+b+c
    A=[C-a+i//2 if i%2==0 else C-(i+1)//2 for i in range(a)]
    B=[b-i//2 if i%2==0 else C+1+(i-1)//2 for i in range(b)]
    Cc=[i//2 if i%2==0 else m-(i-1)//2 for i in range(c)]
    E=set()
    for leg in (A,B,Cc):
        prev=C
        for x in leg: E.add(tuple(sorted((prev,x)))); prev=x
    return frozenset(E),A,B,Cc
n7=0
for a in range(1,26):
    for b in range(1,26):
        if b%2==1:
            E,A,B,Cc=L(a,b,b); assert graceful(E),(a,b,b)
            X,Y=sorted((A[-1],B[-1])); P=peel(E,X,Y)
            assert P==L(a-1,b-1,b)[0] if a-1>=0 and b-1>=1 else True,(a,b)
            if b-1==0: pass
            assert is_D(P,E) if a+b<=14 else True
        else:
            E,A,B,Cc=L(a,b,b+2); assert graceful(E),(a,b,b+2)
            X,Y=sorted((A[-1],Cc[-1])); P=peel(E,X,Y)
            assert P==L(a-1,b,b+1)[0],(a,b)
            assert is_D(P,E) if a+b<=14 else True
        n7+=1
print("lemma7 ok",n7)
# which L(a,b,c) graceful otherwise (to check 'not graceful' claims)
bad=[(a,b) for a in range(1,12) for b in range(2,12,2) if not graceful(L(a,b,b)[0])]
bad2=[(a,b) for a in range(1,12) for b in range(1,12,2) if not graceful(L(a,b,b+2)[0])]
print("b even c=b nongraceful all?",len(bad)==5*11 or len(bad), "; b odd c=b+2 nongraceful?",len(bad2),"of",6*11)
