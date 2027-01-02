#!/usr/bin/env python3
# all trees with s nodes, rooted at p (node 0), with a marked node v != p that is no leaf.
# out: "s v par1 ... par_{s-1}"   (par_i < i)
import sys
def canon(adj,x,par,v):
    return '('+('*' if x==v else '')+''.join(sorted(canon(adj,y,x,v) for y in adj[x] if y!=par))+')'
def trees(n):
    T={'()':[None]}
    for k in range(1,n):
        U={}
        for par in T.values():
            for a in range(k):
                q=par+[a]; adj=[[] for _ in q]
                for i in range(1,len(q)): adj[i].append(q[i]); adj[q[i]].append(i)
                U.setdefault(canon(adj,0,-1,-1),q)
        T=U
    return T.values()
for s in range(int(sys.argv[1]),int(sys.argv[2])+1):
    for q in trees(s):
        adj=[[] for _ in q]
        for i in range(1,s): adj[i].append(q[i]); adj[q[i]].append(i)
        if any(len(adj[w])==1 for w in adj[0]): continue   # a leaf at p belongs to the pile
        seen=set()
        for v in range(1,s):
            if len(adj[v])<2: continue
            c=canon(adj,0,-1,v)
            if c in seen: continue
            seen.add(c); print(s,v,*q[1:])
