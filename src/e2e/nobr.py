#!/usr/bin/env python3
"""nobr.py : the smallest branches for which the slot rules know no slot, in the trees that stayed unbuilt; and whether a throat line exists (search, at most 26 nodes)"""
import json,ctypes
from e2e import *
import slots
from census import why
L4=ctypes.CDLL(D+'/out/fill40.so');slots.CAP=12
def exists(adj,b,p,lim=3*10**7):
    par=[0];st=[(b,p,0)]
    while st:
        u,q,i=st.pop();par.append(i);k=len(par)-1
        for w in adj[u]:
            if w!=q: st.append((w,u,k))
    M=len(par)-1;n=M+1;r=[]
    for t in range(M):
        o=(I*n)();c=L4.fill(M,t,(I*n)(*par),1,(I*n)(),(I*n)(),(I*16)(),25,ctypes.c_long(lim),0,o);r.append('y' if c>=0 else '.' if c==-1 else '?')
    return ''.join(r)
B={}
for f in ('rnd100_12_all3','rnd200_12_all3'):
    for d in json.load(open('out/%s.json'%f)):
        if d['r']=='ok' or not d['cls'].startswith('q'): continue
        adj=parse(d['name']);o,z=slots.solve_slots(adj,0);T=z.T
        e=next(u for u in sorted(range(T.n),key=lambda u:T.size[u]) if u!=0 and not z.G[u]);p=T.par[e] if hasattr(T,'par') else None
        if p is None: p=next(w for w in adj[e] if w not in T.ch[e])
        B[name(adj,e,p)]=(T.size[e],exists(adj,e,p) if T.size[e]<=19 else '')
for k,x in sorted(B.items(),key=lambda x:x[1][0]): print(x,k if x[0]<60 else '')
