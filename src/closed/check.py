#!/usr/bin/env python3
"""check.py BX BY : reads ./closed output made with SHOW=1 and replays every printed build with its own code: start on label 0, one new node per step,
labels and lengths distinct, unused labels in at most BX blocks and unused lengths in at most BY after every step, final shape = the rooted tree."""
import sys,re
bx,by=int(sys.argv[1]),int(sys.argv[2]); n0=0
def bl(s): return sum(x-1 not in s for x in s)
def canon(adj,v,p): return '('+''.join(sorted(canon(adj,u,v) for u in adj[v] if u!=p))+')'
def tree(E):
    a={}
    for x,y in E: a.setdefault(x,[]).append(y); a.setdefault(y,[]).append(x)
    return a
for l in sys.stdin:
    h,r=l.split('|'); A=tree([tuple(map(int,x.split('-'))) for x in h.split()[2:]])
    for v,b in re.findall(r'(\d+):1M?\[([^\]]*)\]',r):
        E=[tuple(map(int,x.split('>'))) for x in b.split()]; m=len(E); X=set(range(1,m+1)); Y=set(X)
        for w,s in E:
            assert w not in X and s in X and abs(w-s) in Y; X.remove(s); Y.remove(abs(w-s)); assert bl(X)<=bx and bl(Y)<=by
        assert not X and canon(tree(E),0,-1)==canon(A,int(v),-1); n0+=1
print(n0,'builds replayed, all correct')
