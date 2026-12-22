#!/usr/bin/env python3
"""Builds graceful lines of hubs with long arms by the argument of WRITEUP.md, and tests every whole line from the definition.

A throat line is kept as two lists of nodes, one for each side, outermost first.  Then
  ring lemma      = put the lists of the inner piece behind those of the outer one (right when slot of x = depth of w),
  inside out      = reverse both lists.
A word is a string of digits: leaves on x_1, x_2, ... ;  half-comb: every second digit is 0.
"""
import sys,random,os
D_=os.path.dirname(os.path.abspath(__file__))+'/'
sys.setrecursionlimit(100000)
E=12; R={}; X={}
def load(fn):
    for l in open(fn):
        a,b=l.split('|');w,s,e=a.split();p=list(map(int,b.split()));R.setdefault(w,{})[int(s),int(e)]=p;X.setdefault(w,{}).setdefault(int(s),p)
def load2():
    """the table for words with at most 2 leaves on a node, and the single longer words that the moves of the proof miss (made by one1.cpp)"""
    load(D_+'rings2_12.txt')
    for l in open(D_+'more2.txt'):
        a,b=l.split('|');w,s=a.split();X.setdefault(w,{})[int(s)]=list(map(int,b.split()))
def nodes(w): return sum(1+int(c) for c in w)
def cols(w):
    """colour (0 = colour of x) of each node, in table order"""
    r=[]
    for i,c in enumerate(w): r+=[i%2]+[1-i%2]*int(c)
    return r
def lists(w,p,off):
    """two lists (colour of x first) of node numbers off+..., outermost first, from slots p"""
    c=cols(w);n=len(p);o=sorted(range(n),key=lambda u:p[u]);a=[off+u for u in o if c[u]==0];b=[off+u for u in reversed(o) if c[u]==1];return a,b
class Arm:
    """all lines of one word and its tails; nodes numbered along the spine from off"""
    def __init__(s,w,off=0):
        s.w=w;s.k=len(w);s.off=[off]
        for c in w: s.off.append(s.off[-1]+1+int(c))
        s.memo={};s.L=[0]*(s.k+1);s.ch={}
        for i in range(s.k): s.L[i]=sum(1 for c in cols(w[i:]) if c==0)
    def chains(s,i):
        """D[c][s0] = {depth: (previous cut, depth there)} from tail i"""
        if i in s.ch: return s.ch[i]
        D={i:[{z:None} for z in range(4)]}
        for c in range(i+1,s.k+1):
            D[c]=[{} for _ in range(4)]
            for j in range(c-1,i-1,-1):
                if s.off[c]-s.off[j]>E: break
                for (a,e) in R[s.w[j:c]]:
                    for z in range(4):
                        if a in D[j][z] and e not in D[c][z]: D[c][z][e]=(j,a)
        s.ch[i]=D;return D
    def chain(s,i,c,z,e):
        D=s.chains(i);P=[]
        while c>i: j,a=D[c][z][e];P.append((j,c,a,e));c,e=j,a
        A,B=[],[]
        for j,c,a,e in reversed(P):
            u,v=lists(s.w[j:c],R[s.w[j:c]][a,e],s.off[j])
            if (j-i)%2: u,v=v,u
            A+=u;B+=v
        return A,B
    def zigzag(s,i):
        A,B=[],[]
        for j in range(i,s.k):
            l=[s.off[j]+1+t for t in range(int(s.w[j]))]
            if (j-i)%2==0: A.append(s.off[j]);B+=l
            else: B.append(s.off[j]);A+=l
        return A,B
    def line(s,i,t):
        """throat line of the tail i with its first node on slot t (two lists), or None"""
        if not 0<=t<s.L[i]: return None
        if (i,t) in s.memo: return s.memo[i,t]
        L=s.L[i];s.memo[i,t]=None;r=s.raw(i,t)
        if not r and 2*t!=L-1:                 # the other way round
            r=s.raw(i,L-1-t)
            if r: r=(r[0][::-1],r[1][::-1])
        s.memo[i,t]=r;return r
    def raw(s,i,t):
        """the same by one move: table, zigzag, chip inside out, or chip as it stands"""
        w=s.w[i:];r=None
        if s.off[-1]-s.off[i]<=E:
            p=X[w].get(t);r=lists(w,p,s.off[i]) if p else None
        elif t in X.get(w,{}): r=lists(w,X[w][t],s.off[i])
        elif t==0: r=s.zigzag(i)
        else:
            D=s.chains(i);lx=0;cy=[0,0]
            for c in range(i+1,s.k):
                q=(c-1-i)%2;cy[q]+=1;cy[1-q]+=int(s.w[c-1]);z=cy[0]-1-t
                if z>12: break
                if 0<=z<4:
                    for e in sorted(D[c][z]):
                        t2=cy[q]-1-e
                        if t2<s.L[c]:
                            n=s.line(c,t2)
                            if n:
                                A,B=s.chain(i,c,z,e);A,B=A[::-1],B[::-1];u,v=n
                                if (c-i)%2: u,v=v,u
                                r=(A+u,B+v);break
                if not r and t<4 and z>=0:
                    for e in sorted(D[c][t]):
                        if e<s.L[c]:
                            n=s.line(c,e)
                            if n:
                                A,B=s.chain(i,c,t,e);u,v=n
                                if (c-i)%2: u,v=v,u
                                r=(A+u,B+v);break
                if r: break
        return r
def edges(w,off,parent):
    E_=[];p=parent;o=off
    for c in w:
        if p is not None: E_.append((p,o))
        for t in range(int(c)): E_.append((o,o+1+t))
        p=o;o+=1+int(c)
    return E_
def check(order,Ed):
    n=len(order);pos={u:i for i,u in enumerate(order)}
    if sorted(order)!=list(range(n)) or len(Ed)!=n-1: return False
    if sorted(abs(pos[a]-pos[b]) for a,b in Ed)!=list(range(1,n)): return False
    f=list(range(n))
    def g(x):
        while f[x]!=x: x=f[x]
        return x
    for a,b in Ed: f[g(a)]=g(b)
    return len({g(x) for x in range(n)})==1
class Tree:
    """a throat line being built: side[0], side[1] outermost first"""
    def __init__(s,w,t):
        a=Arm(w);l=a.line(0,t);s.ok=l is not None
        if s.ok: s.S=[l[0],l[1]];s.Ed=edges(w,0,None);s.n=nodes(w)
    def depth(s,v):
        for i in (0,1):
            if v in s.S[i]: return i,len(s.S[i])-1-s.S[i].index(v)
    def hang(s,v,w):
        i,d=s.depth(v);a=Arm(w,s.n);l=a.line(0,d)
        if l is None: return False
        s.S[1-i]=s.S[1-i]+l[0];s.S[i]=s.S[i]+l[1];s.Ed+=edges(w,s.n,v);s.n+=nodes(w);return True
    def order(s): return s.S[0]+s.S[1][::-1]
    def last(s,v,w):
        """hang the last arm (no throat needed); returns the whole order or None"""
        i,d=s.depth(v);a=Arm(w,s.n);m=nodes(w);Ed=s.Ed+edges(w,s.n,v)
        for t in (d,m-1-d):
            if not 0<=t<a.L[0]: continue
            l=a.line(0,t)
            if l is None: continue
            x,y=l;R_=x+y[::-1]              # x on slot t, counted from the left
            if (t==d)==(i==0) and not (i==0 and t==m-1-d and t!=d): pass
            for r in (R_,R_[::-1]):
                o=s.S[i]+r+s.S[1-i][::-1]
                if o.index(s.n)-o.index(v)==m: return o,Ed
        return None
