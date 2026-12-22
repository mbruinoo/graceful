#!/usr/bin/env python3
"""twolegs.py : two bare legs of a and b nodes put in together behind v (t slots behind it), by nested shells (shells.cpp), assembled from
bare-path lines of src/hub (with a throat) and e2e.pathline (any line).  legs(a,b,t) -> (P, Q): slots 1..a+b of the nodes of the two legs, in order
from v; arcs from v have length t + slot.  None if no filling with at most 4 shells.  Every answer is checked here from the definition."""
import os,sys,ctypes
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D+'/../e2e')
from e2e import arm,pathline
_L=ctypes.CDLL(D+'/out/shells.so');_I=ctypes.c_int
def pattern(a,b,t,kmax=4):
    o=(_I*64)();k=_L.shell_find(a+b,a,t,kmax,o)
    if not k: return None
    return [tuple(o[1+6*j:7+6*j]) for j in range(k)],[o[1+6*k+j] for j in range(k)]
def ok(a,b,t,P,Q):
    M=a+b;E=[P[0]+t,Q[0]+t]+[abs(x-y) for w in (P,Q) for x,y in zip(w,w[1:])]
    return len(P)==a and len(Q)==b and sorted(P+Q)==list(range(1,M+1)) and sorted(E)==list(range(1,M+1))
_memo={}
def legs(a,b,t,kmax=4):
    if (a,b,t) in _memo: return _memo[a,b,t]
    r=_legs(a,b,t,kmax) if a<=b else (lambda x:x and (x[1],x[0]))(_legs(b,a,t,kmax))
    _memo[a,b,t]=r;return r
def _legs(a,b,t,kmax):
    M=a+b;p=pattern(a,b,t,kmax)
    if p is None: return None
    sh,od=p;K=len(sh);lo=1;hi=M;box=[]
    for s,sd,lg,i,e,d in sh:
        f,g=(s+1)//2,s//2;lb,rb=(f,g) if sd==0 else (g,f);box.append((lo,hi,lb,rb));lo+=lb;hi-=rb
    out={0:[],1:[]}
    for j in od:
        s,sd,lg,i,e,d=sh[j];lo,hi,lb,rb=box[j];last=j==od[-1] or sh[od[od.index(j)+1]][2]!=lg
        if j==K-1 and last:
            r=pathline(s,i);pos=[lo+x for x in r]
        else:
            A,B=arm('0'*s,i);where={}
            for k,u in enumerate(A): where[u]=lo+k if sd==0 else hi-k
            for k,u in enumerate(B): where[u]=hi-k if sd==0 else lo+k
            pos=[where[u] for u in range(s)]
        out[lg]+=pos
    P,Q=out[0],out[1]
    if len(P)!=a: P,Q=Q,P
    assert ok(a,b,t,P,Q),(a,b,t,sh,od,P,Q)
    return P,Q
if __name__=='__main__':
    import random,time
    if sys.argv[1]=='all':
        m0,m1=int(sys.argv[2]),int(sys.argv[3]);miss=[];c=0
        for M in range(m0,m1+1):
            for a in range(2,M//2+1):
                for t in range(M-1):
                    c+=1
                    if legs(a,M-a,t) is None: miss.append((a,M-a,t))
        print('M %d to %d: %d cases, built and checked from the definition: %d, missing:'%(m0,m1,c,c-len(miss)),miss)
    else:
        M=int(sys.argv[1]);n=int(sys.argv[2]);r=random.Random(M);t0=time.time();miss=[]
        for _ in range(n):
            a=r.randint(2,M//2);t=r.randint(0,M-2)
            if legs(a,M-a,t) is None: miss.append((a,M-a,t))
        print('M %d: %d random (a,b,t) built and checked, missing %s, %.2fs each'%(M,n,miss,(time.time()-t0)/n))
