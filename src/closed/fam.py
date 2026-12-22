#!/usr/bin/env python3
"""fam.py KIND ARGS : trees as edge lists, one per line.
 arms k L m      centre with k equal arms, each a path of L edges ending in a hub of m leaves
 sym d1 d2 ..    spherically symmetric tree with those branchings
 hub a b L [p]   two hubs of a and b leaves joined by a path of L edges, optional pendant path of p edges at its middle
 spider l1 l2 .. | comb k (path of k nodes, each with one leaf) | comb2 k (each with a leg of 2)
 rand n count seed (uniform random labelled trees) | thin n count leaves seed | deg n count D seed (largest degree at most D)"""
import sys, random
E=[]; c=[1]
def add(v): u=c[0]; c[0]+=1; E.append((v,u)); return u
def leg(v,L):
    for _ in range(L): v=add(v)
    return v
def out(e=None): print(' '.join('%d-%d'%x for x in (e or E)))
def prufer(n,r):
    p=[r.randrange(n) for _ in range(n-2)]; d=[1]*n
    for x in p: d[x]+=1
    e=[]
    for x in p:
        l=min(i for i in range(n) if d[i]==1); e.append((l,x)); d[l]-=1; d[x]-=1
    a,b=[i for i in range(n) if d[i]==1]; e.append((a,b)); return e
k=sys.argv[1]; a=list(map(int,sys.argv[2:]))
if k=='arms':
    for _ in range(a[0]):
        h=leg(0,a[1]); [add(h) for _ in range(a[2])]
    out()
elif k=='sym':
    lv=[0]
    for d in a: lv=[add(v) for v in lv for _ in range(d)]
    out()
elif k=='hub':
    P=[0]
    for _ in range(a[2]): P.append(add(P[-1]))
    [add(P[0]) for _ in range(a[0])]; [add(P[-1]) for _ in range(a[1])]
    if len(a)>3: leg(P[a[2]//2],a[3])
    out()
elif k=='spider': [leg(0,x) for x in a]; out()
elif k in('comb','comb2'):
    v=0; w=1 if k=='comb' else 2; leg(v,w)
    for _ in range(a[0]-1): v=add(v); leg(v,w)
    out()
elif k=='rand':
    r=random.Random(a[2])
    for _ in range(a[1]): out(prufer(a[0],r))
elif k=='thin':
    r=random.Random(a[3])
    for _ in range(a[1]):
        n,l=a[0],a[2]; cut=[1+r.randrange(3) for _ in range(l)]
        while sum(cut)<n-1: cut[r.randrange(l)]+=1
        E.clear(); c[0]=1; leg(0,cut[0])
        for x in cut[1:]: leg(r.choice([v for v in range(c[0])]),x)
        out()
elif k=='deg':
    r=random.Random(a[3])
    for _ in range(a[1]):
        d=[0]*a[0]; E.clear()
        for v in range(1,a[0]):
            u=r.choice([i for i in range(v) if d[i]<a[2]]); d[u]+=1; d[v]+=1; E.append((u,v))
        out()
