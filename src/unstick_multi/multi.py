#!/usr/bin/env python3
"""Multi-dot peel moves. usage: multi.py N MOVESET   (all trees on N dots)  |  multi.py fam MOVESET
A line = sorted tuple of slot-edges (u,v) u<v on slots 0..m-1, lengths distinct 1..m-1.
A move removes a set S of slots, closes the gaps; remainder must be a tree and graceful.
Move sets (comma joined): L1 L2 L3 P2 P3 P4 P5 STAR SUB2 SUB3 SUB4 ANY2 ANY3 ANY4"""
import sys, itertools
import networkx as nx
sys.setrecursionlimit(10000)

def adjof(line,m):
    a=[[] for _ in range(m)]
    for u,v in line: a[u].append(v); a[v].append(u)
    return a

def close(line,m,S):
    S=set(S); keep=[x for x in range(m) if x not in S]
    rk={x:i for i,x in enumerate(keep)}
    ne=[(rk[u],rk[v]) for u,v in line if u not in S and v not in S]
    k=len(keep)
    if len(ne)!=k-1: return None
    ds={v-u for u,v in ne}
    if len(ds)!=k-1 or max(ds)!=k-1 or min(ds)<1: return None   # distinct, within 1..k-1, count k-1 => exactly 1..k-1
    # connected? k-1 edges, forest (subgraph of tree) with k-1 edges on k vertices => tree
    return tuple(sorted(ne))

def canon(line,m):
    r=tuple(sorted((m-1-v,m-1-u) for u,v in line))
    return min(line,r)

def pieces(line,m,a,K):
    """pendant pieces: cut edge c-p, component of c, size<=K. yields (set, c, p)"""
    out=[]
    for c in range(m):
        for p in a[c]:
            seen={c}; st=[c]; ok=True
            while st and len(seen)<=K:
                x=st.pop()
                for y in a[x]:
                    if y==p and x==c: continue
                    if y not in seen: seen.add(y); st.append(y)
            if len(seen)<=K and len(seen)<m-0: out.append((frozenset(seen),c,p))
    return out

def candidates(line,m,a,ms):
    leaves=[x for x in range(m) if len(a[x])==1]
    C=set()
    for k in (1,2,3):
        if f'L{k}' in ms:
            for s in itertools.combinations(leaves,k): C.add(frozenset(s))
    need=[x for x in ms if x[:1] in 'PS' and x!='STAR' or x=='STAR' or x.startswith('SUB')]
    if need:
        for S,c,p in pieces(line,m,a,6):
            k=len(S)
            if k>=m-1: continue
            inS=lambda x:x in S
            # path piece with c an end
            def ispath():
                if any(sum(1 for y in a[x] if y in S)>2 for x in S): return False
                return sum(1 for y in a[c] if y in S)<=1
            if f'P{k}' in ms and k>=2 and ispath(): C.add(S)
            if 'STAR' in ms and k>=2 and all(len(a[x])==1 for x in S if x!=c): C.add(S)
            for j in (2,3,4,5):
                if f'SUB{j}' in ms and k<=j and k>=2: C.add(S)
    for j in (2,3,4):
        if f'ANY{j}' in ms:
            for k in range(2,j+1):
                for s in itertools.combinations(range(m),k): C.add(frozenset(s))
    return C

def make(ms):
    memo={}
    def red(line,m):
        if m<=2: return True
        key=canon(line,m)
        if key in memo: return memo[key]
        a=adjof(line,m)
        res=False
        for S in candidates(line,m,a,ms):
            if len(S)>=m-1: continue
            nl=close(line,m,S)
            if nl is not None and red(nl,m-len(S)): res=True; break
        memo[key]=res
        return res
    return red,memo

def lines_of(n,edges):
    """all graceful labellings of tree (edge list on 0..n-1) as lines"""
    adj=[[] for _ in range(n)]
    for u,v in edges: adj[u].append(v); adj[v].append(u)
    order=[0]; par={0:-1}
    for x in order:
        for y in adj[x]:
            if y not in par: par[y]=x; order.append(y)
    pos={}; usedslot=[False]*n; usedlen=[False]*n
    def rec(i):
        if i==n:
            yield tuple(sorted((min(pos[u],pos[v]),max(pos[u],pos[v])) for u,v in edges)); return
        x=order[i]; p=pos[par[x]]
        for s in range(n):
            if usedslot[s]: continue
            d=abs(s-p)
            if d==0 or usedlen[d]: continue
            usedslot[s]=True; usedlen[d]=True; pos[x]=s
            yield from rec(i+1)
            usedslot[s]=False; usedlen[d]=False
    for s in range(n):
        usedslot[s]=True; pos[0]=s
        yield from rec(1)
        usedslot[s]=False

def tree_ok(n,edges,red):
    for ln in lines_of(n,edges):
        if red(ln,n): return True
    return False

def DAB(a,b,L):
    ed=[(0,2),(1,2)]; v=3
    for _ in range(a): ed.append((0,v)); v+=1
    for _ in range(b): ed.append((1,v)); v+=1
    prev=2
    for _ in range(L): ed.append((prev,v)); prev=v; v+=1
    return v,ed

if __name__=='__main__':
    if sys.argv[1]=='fam':
        ms=set(sys.argv[2].split(','))
        red,_=make(ms)
        specs=[(1,2,14),(1,2,3),(2,2,7),(1,1,5)]
        for a,b,L in specs:
            n,ed=DAB(a,b,L)
            print('D',a,b,L,'n',n,tree_ok(n,ed,red),flush=True)
    else:
        n=int(sys.argv[1]); ms=set(sys.argv[2].split(','))
        red,memo=make(ms)
        bad=[]; tot=0
        for T in nx.nonisomorphic_trees(n):
            tot+=1
            ed=list(T.edges())
            if not tree_ok(n,ed,red): bad.append(sorted(d for _,d in T.degree()) if False else ed)
        print(f'n={n} moves={sorted(ms)} trees={tot} failing={len(bad)}')
        for b in bad[:3]: print('  ',b)
