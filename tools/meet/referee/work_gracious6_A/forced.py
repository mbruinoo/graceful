"""Put-back with cut nodes joined to each other: force each listed line at the top level,
cut nodes adjacent (parent of a repaired node is itself a cut) or joined through one node."""
import random,itertools,time,collections,sys
import mine
from mine import *
load(int(__import__('os').environ.get('K','6')));rng=random.Random(int(sys.argv[1]))
def add(adj,p,s):
    a=len(adj);adj.append([p]);adj[p].append(a)
    for c in kids(s):add(adj,a,c)
def node(adj,p):
    a=len(adj);adj.append([p]);adj[p].append(a);return a
def build(d,hub,style):
    cuts=d['_c'];n=len(cuts);adj=[[]];us=[0];col=[cuts[hub][0]]
    U={hub:0}
    for i in range(n):
        if i==hub:continue
        if cuts[i][0]!=cuts[hub][0]:
            a=node(adj,U[hub])
            if style==1:b=node(adj,a);a=node(adj,b)
        else:
            a=node(adj,node(adj,U[hub]))
        U[i]=a
    if n==1:node(adj,0)
    for i,(c,f,need) in enumerate(cuts):
        if i!=hub and not need:
            for _ in range(rng.randrange(3)):node(adj,U[i])
    for i in range(n):
        for b in toplevel(d['cuts'][i][1]):add(adj,U[i],b)
    return adj,U
real_find=mine.find
t0=time.time();done=skip=0
order=list(range(len(mine.L)))[int(sys.argv[1])::4];rng.shuffle(order)
while time.time()-t0<140:
    for li in order:
        d=mine.L[li]
        for hub in range(len(d['_c'])):
            adj,U=build(d,hub,rng.randrange(2))
            if real_find(T(adj),rng,[li]) is None:skip+=1;continue
            top=[True]
            def f(t,r,o=None):
                if top[0]:
                    top[0]=False;return real_find(t,r,[li])
                return real_find(t,r,o)
            mine.find=f
            c=colouring(adj,rng.randrange(2))
            verify(adj,c,label(adj,c,rng));done+=1
            mine.find=real_find
        if time.time()-t0>=140:break
print('forced put-backs',done,'skipped',skip,'keys',len(keys),dict(stats))
