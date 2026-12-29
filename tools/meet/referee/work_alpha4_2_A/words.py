# the class from the definition (trees grown leaf by leaf) against the words; usage: words.py MAXNODES
import sys,itertools
from common import *
def canon(adj):
    n=len(adj);deg=[len(a) for a in adj];layer=[i for i in range(n) if deg[i]<=1];left=n
    while left>2:
        left-=len(layer);nxt=[]
        for x in layer:
            for y in adj[x]:
                deg[y]-=1
                if deg[y]==1:nxt.append(y)
        layer=nxt
    def enc(x,p): return '('+''.join(sorted(enc(y,x) for y in adj[x] if y!=p))+')'
    return min(enc(c,-1) for c in layer)
def lobster(adj):
    n=len(adj)
    if n<3:return True
    rem=set(range(n))
    for _ in range(2): rem-={x for x in rem if sum(y in rem for y in adj[x])<=1}
    return all(sum(y in rem for y in adj[x])<=2 for x in rem)
def ok_path(adj,P,S):
    for u in P:
        off=[v for v in adj[u] if v not in S]
        if len(off)>2:return False
        kids=[]
        for v in off:
            k=0
            for w in adj[v]:
                if w!=u:
                    if len(adj[w])!=1:return False
                    k+=1
            kids.append(k)
        if len(kids)==2 and 0 not in kids:return False
    return True
def inclass(adj):
    n=len(adj)
    for a in range(n):
        st=[(a,[a])]
        while st:
            x,P=st.pop()
            if ok_path(adj,P,set(P)):return True
            for y in adj[x]:
                if len(P)<2 or y!=P[-2]:st.append((y,P+[y]))
    return False
def adj_of(n,E):
    a=[[] for _ in range(n)]
    for x,y in E:a[x].append(y);a[y].append(x)
    return a
def wordtree(w):   # cap + word w (ending in e)
    E=[];n=1;prev=0
    for ch in w:
        x=n;n+=1;E.append((prev,x))
        for k in BR[ch]:
            v=n;n+=1;E.append((x,v))
            for _ in range(k):E.append((v,n));n+=1
        prev=x
    return adj_of(n,E)
def words(total):   # words v with node sum total
    if total==0: yield '';return
    for ch in BR:
        if SZ[ch]<=total:
            for r in words(total-SZ[ch]): yield ch+r
if __name__=='__main__':
    N=int(sys.argv[1]);level={'()':[[]]}
    reps={canon([[]]):[[]]}
    for n in range(2,N+1):
        new={}
        for adj in reps.values():
            for x in range(len(adj)):
                if len(adj[x])<4:
                    a=[list(y) for y in adj];a[x].append(len(adj));a.append([x])
                    if lobster(a):
                        c=canon(a)
                        if c not in new:new[c]=a
        reps=new
        if n<5:continue
        A={c for c,a in reps.items() if inclass(a)}
        B={canon(wordtree(v+'e')) for v in words(n-2)}
        print(n,'lobsters',len(reps),'class',len(A),'words-as-trees',len(B),'equal',A==B,flush=True)
