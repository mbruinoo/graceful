#!/usr/bin/env python3
"""plan.py COUNT HEIGHT SEED : random rooted trees of the class of the planned-reading theorem, built with no search, then checked.
Class: a node with a non-leaf child has an odd number m of non-leaf children, exactly E leaf children, E = number of children with an even
(positive) number of children, and E < m; nodes with only leaf children all at depth HEIGHT-1; at the root E is even."""
import sys, random
def make(h,r):
    """node = [children]; want(par): a non-leaf node with par%2 children, at height h above the deepest leaves"""
    def node(h,par,root=False):
        if h==1: return [[] for _ in range(r.choice([1,3,5,7] if par else [2,4,6]))]
        m=r.choice([1,3] if h>3 else [1,3,5]); 
        # number of children = m+E, so E has parity of par+m = par+1
        es=[e for e in range(m) if (m+e)%2==par]
        if not es: m=3; es=[1]                              # even node: E odd, needs m >= 3
        E=r.choice(es); return [node(h-1,0) for _ in range(E)]+[node(h-1,1) for _ in range(m-E)]+[[] for _ in range(E)]
    return node(h,1)
def build(root):
    """turn order t0=root,t1,..; each turn node pushes all children (forward ones first); returns edges as labels, and checks the plan"""
    order=[root]; side={id(root):0}; S=[[root],[]]; ptr=[0,-1]; edges=[]; ids={id(root):('L',0)}
    k=lambda u:(len(u)+1)%2 if u is not root else 0
    # planned order of the non-leaf children of p: E of them even; ceil(E/2) on even places if p is even or E even, floor on odd places
    plan={}; q=[root]; i=0; pos={id(root):0}
    while i<len(q):
        p=q[i]; i+=1; I=[u for u in p if u]
        if not I: continue
        ev=[u for u in I if len(u)%2==0]; od=[u for u in I if len(u)%2]; m=len(I); E=len(ev); a=(E+k(p))//2; seq=[None]*m
        for z in range(a): seq[2*z+1]=ev.pop()
        for z in range(E-a): seq[2*z]=ev.pop()
        for z in range(m):
            if seq[z] is None: seq[z]=od.pop()
        q+=seq; plan[id(p)]=seq
    # the two stacks in planned order, per parent: element = node or leaf
    turn={id(u):n for n,u in enumerate(q)}; n=0; cnt=[1,0]; T=q
    lab=[]                                                 # moves: (side, index, 'X'/'S')
    where={id(root):(0,0)}; 
    for n,w in enumerate(T):
        sd,ix=where[id(w)]; assert ptr[sd]==ix,'pointer not on the turn node'
        sq=plan.get(id(w),[]); put=[[],[]]                 # planned pushes per side
        s1=(turn[id(sq[0])]%2) if sq else None
        for u in sq: put[turn[id(u)]%2].append(u); 
        full=[[],[]]
        if sq:
            for u in sq: d=turn[id(u)]%2; full[d].append(u); full[1-d]+=[[]]*k(u)   # its skipped leaves lie on the other side, before the next turn node
        f=(len(w)+k(w)+1)//2; b=len(w)-f
        if sq: assert (len(full[1-sd]),len(full[sd]))==(f,b),'counts'
        else: full[1-sd]=[[]]*f; full[sd]=[[]]*b
        for u in full[1-sd]: S[1-sd].append(u); edges.append(((sd,ix),(1-sd,len(S[1-sd])-1))); ptr[1-sd]+=1; (u and where.__setitem__(id(u),(1-sd,len(S[1-sd])-1)))
        for u in full[sd]: S[sd].append(u); edges.append(((sd,ix),(sd,len(S[sd])-1))); ptr[1-sd]-=1; assert ptr[1-sd]>=0; (u and where.__setitem__(id(u),(sd,len(S[sd])-1)))
    m=len(edges); L=lambda z: z[1] if z[0]==0 else m-z[1]
    return [(L(a),L(b)) for a,b in edges]
def graceful_closed(E):
    m=len(E); lab={0}; X=[1,m]; Y=[1,m]
    for a,b in E:
        assert a in lab and b not in lab; lab.add(b); l=abs(a-b)
        assert b in X and l in Y                            # every new label and length is an end of its block
        X=[X[0]+1,X[1]] if b==X[0] else [X[0],X[1]-1]; Y=[Y[0]+1,Y[1]] if l==Y[0] else [Y[0],Y[1]-1]
    return len(lab)==m+1
def shape(E):
    adj={}
    for a,b in E: adj.setdefault(a,[]).append(b)
    f=lambda v:'('+''.join(sorted(map(f,adj.get(v,[]))))+')'
    return f(0)
if __name__=='__main__':
    c,h,s=map(int,sys.argv[1:4]); r=random.Random(s); sys.setrecursionlimit(10**5); sz=[]; g=lambda t:'('+''.join(sorted(map(g,t)))+')'
    for _ in range(c):
        t=make(h,r); E=build(t); assert graceful_closed(E) and shape(E)==g(t); sz.append(len(E)+1)
    print('height',h,'trees',c,'all built and checked; nodes from',min(sz),'to',max(sz))
