# 2b and 2c: build Lambda from its generators, integer echelon form (own HNF), quotient by Smith form
import itertools,random,math
from trees import *
def echelon(gens,dim):
    basis={}   # pivot -> row
    def add(v):
        v=list(v)
        for p in range(dim):
            if not v[p]: continue
            if p not in basis:
                if v[p]<0: v=[-a for a in v]
                basis[p]=v; return
            b=basis[p]
            while v[p]:
                q=b[p]//v[p]; b=[x-q*y for x,y in zip(b,v)]; b,v=v,b
            if b[p]<0: b=[-a for a in b]
            basis[p]=b
    for g in gens: add(g)
    return basis
def member(B,v):
    v=list(v)
    for p in range(len(v)):
        if not v[p]: continue
        if p not in B or v[p]%B[p][p]: return False
        q=v[p]//B[p][p]; v=[x-q*y for x,y in zip(v,B[p])]
    return True
def smith(M):
    M=[r[:] for r in M]; D=[]
    while M and any(any(r) for r in M):
        _,i,j=min((abs(M[i][j]),i,j) for i in range(len(M)) for j in range(len(M[0])) if M[i][j])
        p=M[i][j]; done=True
        for a in range(len(M)):
            if a!=i and M[a][j]:
                q=M[a][j]//p; M[a]=[x-q*y for x,y in zip(M[a],M[i])]; done&=not M[a][j]
        for b in range(len(M[0])):
            if b!=j and M[i][b]:
                q=M[i][b]//p
                for r in M: r[b]-=q*r[j]
                done&=not M[i][b]
        if not done: continue
        bad=[a for a in range(len(M)) if a!=i and any(x%p for x in M[a])]
        if bad: M[i]=[x+y for x,y in zip(M[i],M[bad[0]])]; continue
        D.append(abs(p)); M=[[M[a][b] for b in range(len(M[0])) if b!=j] for a in range(len(M)) if a!=i]
    return D
def vec(k,s,y,z):
    v=[0]*(2*k); v[y]+=1
    for zi in z: v[k+(s*(y-zi))%k]+=1
    return v
def Lam(k,delta,s):
    G=set()
    for z in itertools.product(range(k),repeat=delta):
        v0=vec(k,s,0,z)
        for y in range(1,k): G.add(tuple(a-b for a,b in zip(vec(k,s,y,z),v0)))
    return echelon(sorted(G),2*k)
