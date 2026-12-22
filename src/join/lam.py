# lam.py NMIN NMAX : unrooted trees in which every leg has 2 nodes or more (no leaf sits on a node of degree 3 or more), paths left out: what statement R leaves over.
# How many are graceful by one gluing T = H + K across an edge q-b, both pieces with throat lines, some depth of q = some number of slots behind b.  v on slot 0 is NOT kept here.
# Reads out/aN (alpha.cpp) for N up to NMAX-2.
import sys; from functools import lru_cache; from itertools import combinations_with_replacement as cw
sys.path.insert(0,'../w3'); from plant import parse
N0,NM=(int(sys.argv[1]),int(sys.argv[2])) if __name__=='__main__' else (17,16); B={'()':1}
for n in range(2,NM-1):
    for l in open('out/a%d'%n):
        if l[0]=='B': k,c,m=l.split(); B[c]=int(m)
@lru_cache(None)
def forests(m,mx):                        # sets of 2 or more branches, or rests of such sets, each branch with 2..mx nodes
    if m==0: return [()]
    r=[]
    for s in range(min(m,mx),1,-1):
        for c in range(1,m//s+1):
            for a in cw(br(s),c): r+=[a+b for b in forests(m-c*s,s-1)]
    return r
@lru_cache(None)
def br(n): return ['()'] if n==1 else ['('+x+')' for x in br(n-1)]+['('+''.join(sorted(f))+')' for f in forests(n-1,n-2)]
def code(A,u,q): return '('+''.join(sorted(code(A,w,u) for w in A[u] if w!=q))+')'
def leg(A,b,q):
    k=1
    while len(A[b])==2: b,q=[w for w in A[b] if w!=q][0],b; k+=1
    return k if len(A[b])==1 else 0
def canon(A):
    n=len(A); d=[len(a) for a in A]; L=[u for u in range(n) if d[u]==1]; left=n
    while left>2:
        left-=len(L); M=[]
        for u in L:
            for w in A[u]:
                d[w]-=1
                if d[w]==1: M.append(w)
        L=M
    return min(code(A,u,-1) for u in L)
for n in range(N0,NM+1):
    seen=set(); c=g=gl=0; miss=[]; few=0; fm=[]
    for x in br(n-2):
        t='(('+x+'))'; ch=parse(t); A=[list(a) for a in ch]
        for u in range(n):
            for w in ch[u]: A[w].append(u)
        if max(map(len,A))<3: continue
        k=canon(A)
        if k in seen: continue
        seen.add(k); c+=1; ok=okl=False
        for q in range(n):
            for b in A[q]:
                if B.get(code(A,q,b),0)&B.get(code(A,b,q),0):
                    ok=True
                    if leg(A,b,q): okl=True
            if okl: break
        g+=ok; gl+=okl
        if not ok:
            two=max(sum(leg(A,b,q)==2 for b in A[q]) for q in range(n)); miss.append((two,k))
    miss.sort()
    if len(sys.argv)>3: print(*[k for _,k in miss],sep='\n')
    print(n,'trees with all legs of 2 or more',c,'| one gluing',g,'| with a leg',gl,'| not glued',len(miss),'| least number of 2-legs on one node among these:',miss[0] if miss else '-',flush=True)
