#!/usr/bin/env python3
"""glue.py : what classical gluing alone builds (Huang, Kotzig, Rosa 1982; Superdock arXiv 1403.1564, Theorems 2.33, 2.34): T1 with a throat and w beside the throat, T2 graceful with w on 0, glued at w.
Pieces of at most 13 nodes are searched.  A longer chain of gluings keeps the first node u on 0 when each piece has its entry node on 0 and the next gluing node beside the throat.
  A0(w,K): the branches K at w and w itself have a throat line with w on 0.   G0(w,K): the same, any graceful line.
  python3 glue.py N COUNT        the trees of census.py rnd N COUNT, percent built; needs out/rndN_12_all3.json for the comparison"""
import sys,random,json,os
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from e2e import fill,parse,name,L_,I
from slots import profile
from models import gen,KINDS
sys.setrecursionlimit(10000)
B=12
class Glue:
    def __init__(s,adj):
        s.adj=adj;s.n=len(adj);s.sz={};s.nm={};s.m={};s.cut=0
        for u in range(s.n):
            for w in adj[u]: s.dn(u,w)
    def dn(s,p,u):                                   # size and shape of the branch that starts with p -> u
        st=[(p,u)]
        while st:
            a,b=st[-1]
            if (a,b) in s.sz: st.pop();continue
            k=[(b,c) for c in s.adj[b] if c!=a];o=[x for x in k if x not in s.sz]
            if o: st+=o;continue
            s.sz[a,b]=1+sum(s.sz[x] for x in k);s.nm[a,b]='('+''.join(sorted(s.nm[x] for x in k))+')' ;st.pop()
    def subs(s,w,K):                                 # subsets of K up to equal branches
        g={}
        for c in K: g.setdefault(s.nm[w,c],[]).append(c)
        g=list(g.values());t=1
        for x in g: t*=len(x)+1
        if t>5000: s.cut+=1;return
        for z in product(*[range(len(x)+1) for x in g]): yield [c for x,i in zip(g,z) for c in x[:i]]
    def par(s,w,K,p=None,R=()):                      # parent list, w = 0, branches K, without the branches R at p; index of p
        par=[0];ip=0;st=[(c,w,0) for c in sorted(K,key=lambda c:s.nm[w,c])] if p!=w else []
        while st:
            u,q,i=st.pop();par.append(i);k=len(par)-1
            if u==p: ip=k
            st+=[(c,u,k) for c in sorted((c for c in s.adj[u] if c!=q),key=lambda c:s.nm[u,c]) if not(u==p and c in R)]
        return par,ip
    def base(s,w,K,al):
        par,_=s.par(w,K);z=[0]*len(par);return fill(par,0,al,z,z,[0]*16,lim=3*10**6)[0]>=0
    def Z(s,w,K,al):
        k=(al,'|'.join(sorted(s.nm[w,c] for c in K)))
        if k in s.m: return s.m[k]
        M=sum(s.sz[w,c] for c in K);r=False
        if M<=B: r=not K or s.base(w,K,al)
        elif len(K)==1 and s.nm[w,K[0]]=='('*M+')'*M: r=True
        elif len(K)==2 and all(set(s.nm[w,c][:s.sz[w,c]])=={'('} for c in K): r=True          # path with w inside: Rosa 1977
        else:
            st=[(c,w) for c in K]
            while st and not r:
                p,q=st.pop();kd=[c for c in s.adj[p] if c!=q];d=s.sz[q,p]-1
                if M-d>B: continue                   # what is above p is too big for one piece
                for R in s.subs(p,kd):
                    m=M-sum(s.sz[p,c] for c in R)
                    if not R or m>B: continue
                    par,ip=s.par(w,K,p,set(R))
                    if profile(par,0,ip)[0]&1 and s.Z(p,R,al): r=True;break
                st+=[(c,p) for c in kd]
        s.m[k]=r;return r
    def anywhere(s):
        for w in sorted(range(s.n),key=lambda w:-len(s.adj[w])):
            K=s.adj[w]
            for A in s.subs(w,K):
                Y=[c for c in K if c not in A]
                if len(A)<len(K) and s.Z(w,A,1) and s.Z(w,Y,0): return w
        return None
def job(a):
    kind,nm=a;g=Glue(parse(nm));return kind,g.Z(0,g.adj[0],0),g.anywhere() is not None,g.cut
if __name__=='__main__':
    n,c=int(sys.argv[1]),int(sys.argv[2]);J=[]
    f='out/rnd%d_12_all3.json'%n;bad={d['name'] for d in json.load(open(f)) if d['r']!='ok'} if os.path.exists(f) else set()
    for k in KINDS:
        r=random.Random(k+str(n))
        for _ in range(c): adj,v=gen(k,n,r);J.append((k,name(adj,v)))
    H={}
    with ProcessPoolExecutor() as ex:
        for (k,nm),(_,z,w,cut) in zip(J,ex.map(job,J)):
            h=H.setdefault(k,[0]*7);h[0]+=1;h[1]+=z;h[2]+=w or z;h[3]+=nm not in bad;h[4]+=(nm in bad and (w or z));h[5]+=(nm in bad and z);h[6]+=cut>0
    print('n =',n,' kind, trees | gluing alone: v on 0, graceful with v anywhere | final builder: v on 0 | not built there but graceful by gluing, with v on 0 | not all splits tried')
    for k,h in H.items(): print('%-12s %4d | %6.1f %6.1f | %6.1f | %3d %3d | %d'%(k,h[0],*[100*x/h[0] for x in h[1:4]],*h[4:]))
