# Independent brute-force checker for the one-gap move (referee AZ).
import sys, itertools
from functools import lru_cache

def labellings(m):
    """All graceful labellings: edge sets {(a,a+l)} l=1..m forming a tree on 0..m."""
    res=[]
    par=list(range(m+1))
    def find(x):
        while par[x]!=x: x=par[x]
        return x
    edges=[]
    def rec(l):
        if l==0:
            res.append(tuple(edges)); return
        for a in range(0,m+1-l):
            b=a+l
            ra,rb=find(a),find(b)
            if ra==rb: continue
            par[ra]=rb; edges.append((a,b))
            rec(l-1)
            edges.pop(); par[ra]=ra   # ra root; undo (no path compression used)
    rec(m)
    return res

def works(edges,m,u,p,k):
    """Does the one-gap move (gap at p, width 2k, k legs at vertex labelled u) give a graceful tree?"""
    w=2*k
    sh=lambda x: x+w if x>=p else x
    used=set()
    for a,b in edges:
        l=sh(b)-sh(a)
        if l in used: return False
        used.add(l)
    M=m+w
    R=set(range(1,M+1))-used
    if len(R)!=w: return False
    U=sh(u)
    cells=list(range(p,p+w))
    Rl=frozenset(R)
    def rec(rem,avail):
        if not rem: return not avail
        c=rem[0]
        for j in range(1,len(rem)):
            b=rem[j]; s=b-c
            if s not in avail: continue
            rest=rem[1:j]+rem[j+1:]
            for a in (c,b):
                f=abs(U-a)
                if f==s or f not in avail: continue
                if rec(rest,avail-{s,f}): return True
        return False
    return rec(cells,Rl)

def dist(g_u,p,w):
    return p-g_u if g_u<p else g_u-p+1

def parity_2e(edges,m,p):
    """return 2e if p is a parity cut else None"""
    C=[b-a for a,b in edges if a<p<=b]
    Cs=set(C)
    if any(o not in Cs for o in range(1,m+1,2)): return None
    ev=sorted(c for c in C if c%2==0)
    if ev:
        e2=ev[0]
    else:
        e2=m+1 if (m+1)%2==0 else m+2
    if set(ev)!=set(range(e2,m+1,2)): return None
    return e2

def clean_t(edges,m,p):
    Cs=set(b-a for a,b in edges if a<p<=b)
    for t in range(0,m+1):
        if Cs==set(range(t+1,m+1)): return t
    return None

if __name__=="__main__":
    M=int(sys.argv[1]); K=int(sys.argv[2])
    bad=0
    for m in range(1,M+1):
        labs=labellings(m)
        cnt=dict(P_fwd=0,P_conv=0,C_fwd=0,C_neg=0,total=0)
        for ed in labs:
            for p in range(0,m+2):
                e2=parity_2e(ed,m,p); t=clean_t(ed,m,p)
                for u in range(m+1):
                    d=dist(u,p,None)
                    res={k:works(ed,m,u,p,k) for k in range(1,K+1)}
                    cnt['total']+=1
                    pc = e2 is not None and d in (e2-1,e2)
                    if pc:
                        cnt['P_fwd']+=1
                        for k in res:
                            if not res[k]: print("P-FORWARD FAIL",m,ed,u,p,k); bad+=1
                    for k in (1,2):
                        if k<=K and res[k] and not pc:
                            print("CONVERSE FAIL",m,ed,u,p,k,"e2",e2,"d",d); bad+=1
                    if K>=2 and res[1]!=res[2]:
                        print("k1!=k2",m,ed,u,p,res[1],res[2])
                    if t is not None:
                        if d==t+1:
                            cnt['C_fwd']+=1
                            for k in res:
                                if k>=2*t+1 and not res[k]: print("C-FORWARD FAIL",m,ed,u,p,k,t); bad+=1
                        for k in res:
                            if k<=2*t and res[k]: print("C-NEG FAIL",m,ed,u,p,k,t,u); bad+=1
                        cnt['C_neg']+=1
        print("m",m,"labellings",len(labs),cnt,"bad so far",bad,flush=True)
    print("TOTAL BAD",bad)
