#!/usr/bin/env python3
"""openlines.py N: all graceful lines of paths on N nodes with v (inside or at the end) on slot 0; how many are open (WRITEUP section 4), how many of those are not zigzags"""
import sys
n0=int(sys.argv[1]);from phase import throat
def lines(n):   # all graceful lines of paths with v on 0: choose a bracket per length, longest first
    out=[]
    def rec(d,E,deg,par):
        if d==0:out.append(E);return
        for a in range(n-d):
            b=a+d
            if deg[a]>1 or deg[b]>1:continue
            def f(x):
                while par[x]!=x:x=par[x]
                return x
            x,y=f(a),f(b)
            if x==y:continue
            D=deg[:];D[a]+=1;D[b]+=1;P=par[:];P[x]=y;rec(d-1,E+[(a,b)],D,P)
    rec(n-1,[],[0]*n,list(range(n)));res=[]
    for E in out:
        p=[-1]*n;st=[0];seen={0}
        while st:
            x=st.pop()
            for a,b in E:
                for u,w in((a,b),(b,a)):
                    if u==x and w not in seen:p[w]=x;seen.add(w);st.append(w)
        res.append(tuple(p))
    return res
def zig(R,l):
    p=[-1]*(R+l);a=0;lo,hi=0,R-1
    for k in range(1,R):
        if k%2:b=hi;hi-=1
        else:lo+=1;b=lo
        p[b]=a;a=b
    if l:p[R]=0
    return tuple(p)
L=[p for p in lines(n0) if throat(p)];Z={zig(n0,0),zig(n0-1,1)}
print(n0,'nodes:',len(lines(n0)),'path lines with v on slot 0,',len(L),'open, not a zigzag:',sum(p not in Z for p in L))
