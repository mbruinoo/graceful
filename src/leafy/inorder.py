#!/usr/bin/env python3
"""inorder.py : builds in which every non-leaf node is served completely the first time a finger lands on it ("in-order builds").
A turn of a node with c children: u go on the other stack, d on its own, u-d = rise >= 1; the other finger must land on a
non-leaf node and may pass only leaves. Search with memory; prints rise/d per turn. Usage: stdin trees, argv[1] = start (default 0)."""
import sys
from itertools import combinations
sys.setrecursionlimit(100000)
def read(l):
    g={}
    for e in l.split():
        a,b=map(int,e.split('-'));g.setdefault(a,[]).append(b);g.setdefault(b,[]).append(a)
    return g
def solve(g,v,limit=300000):
    kids={};st=[(v,-1)]
    while st:
        x,p=st.pop();kids[x]=[y for y in g[x] if y!=p];st+=[(y,x) for y in kids[x]]
    sig={}
    def s(x):
        if x not in sig: sig[x]=tuple(sorted((s(y) for y in kids[x]),reverse=True))
        return sig[x]
    s(v);dead=set();out=[]
    # own/opp = stack contents strictly above the finger, 0 = leaf ; cur = node being served, seq opp starts just above other finger
    def go(cur,own,opp,ncore):
        if ncore==0: return True
        key=(sig[cur],tuple(sig[x] if x else 0 for x in own),tuple(sig[x] if x else 0 for x in opp))
        if key in dead or len(dead)>limit: return False
        core=sorted((k for k in kids[cur] if kids[k]),key=lambda k:sig[k]);c=len(kids[cur]);m=len(core)
        for d in range(0,(c-1)//2+1):
            u=c-d
            for r in range(max(0,m-u),min(m,d)+1):
                seen=set()
                for own_k in combinations(core,r):
                    sg=tuple(sig[k] for k in own_k)
                    if sg in seen: continue
                    seen.add(sg);opp_k=[k for k in core if k not in own_k]
                    for A in combinations(range(d),r):
                        for B in combinations(range(u),m-r):
                            for flip in ((0,) if len({sig[k] for k in core})<2 else (0,1)):
                                a=[0]*d;b=[0]*u
                                for i,k in zip(A,own_k[::-1] if flip else own_k):a[i]=k
                                for i,k in zip(B,opp_k[::-1] if flip else opp_k):b[i]=k
                                O=own+a;Q=opp+b;rise=u-d
                                if ncore==1 : out.append((cur,rise,d,own_k,tuple(opp_k)));return True
                                if any(Q[:rise-1]) or not Q[rise-1]: continue
                                out.append((cur,rise,d,own_k,tuple(opp_k)))
                                if go(Q[rise-1],Q[rise:],O,ncore-1): return True
                                out.pop()
        dead.add(key);return False
    r=go(v,[],[],sum(1 for x in kids if kids[x]))
    return ('Y' if r else ('?' if len(dead)>limit else 'N')),out,kids
if __name__=='__main__':
    for l in sys.stdin:
        g=read(l);v=int(sys.argv[1]) if len(sys.argv)>1 else 0
        r,o,k=solve(g,v);print(len(g),r,' '.join('%d:c%d,rise%d,d%d%s'%(x,len(k[x]),a,d,'own'+','.join(map(str,p)) if p else '') for x,a,d,p,q in o))
