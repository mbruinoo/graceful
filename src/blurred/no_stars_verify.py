"""Independent check of a labelling written by no_stars.cpp (DUMP=file): lines "node node number number".  Uses nothing else from that program."""
import sys
from collections import Counter
num={};deg=Counter();leafnb=Counter();E=[]
for line in open(sys.argv[1]):
    a,b,x,y=map(int,line.split()); assert num.setdefault(a,x)==x and num.setdefault(b,y)==y; E.append((a,b)); deg[a]+=1;deg[b]+=1
n=len(num); p=list(range(n))
def f(a):
    while p[a]!=a: p[a]=p[p[a]];a=p[a]
    return a
for a,b in E:
    x,y=f(a),f(b); assert x!=y; p[x]=y
assert len(E)==n-1 and sorted(num.values())==list(range(n)) and sorted(abs(num[a]-num[b]) for a,b in E)==list(range(1,n))
for a,b in E:
    if deg[a]==1: leafnb[b]+=1
    if deg[b]==1: leafnb[a]+=1
print(f"{n} nodes: a tree, numbers 0..{n-1} once each, lengths 1..{n-1} once each: GRACEFUL. Largest degree {max(deg.values())}, most leaves at a node {max(leafnb.values())}")
