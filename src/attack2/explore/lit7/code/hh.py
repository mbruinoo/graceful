import sys
from functools import lru_cache
def hh_label(beta,s,k):
    # Hrnciar-Haviar style type-1 transfers on F(beta,s,k): centre 0, arms at S=(q,1,q-1,2,...), needs beta+k odd
    q=beta+k+k*s; d=beta+k
    assert d%2==1
    S=[];lo,hi=1,q
    while len(S)<d:
        S.append(hi);hi-=1
        if len(S)<d: S.append(lo);lo+=1
    arms=S[:k]
    edges=[(0,x) for x in S]
    pool=list(range(lo,hi+1))  # free leaves currently at 0 -> transferred to arms[0]
    prev=0
    for i,a in enumerate(arms):
        # transfer pool from prev to a: check sum condition pool symmetric with sum prev+a
        assert pool[0]+pool[-1]==prev+a,(pool,prev,a)
        if i==k-1:
            keep=pool; pool=[]
        else:
            nxt=arms[i+1]
            # keep s outermost (s odd): inner interval with sum a+nxt
            # pool=[L..R], L+R = prev+a; inner interval [L+t, R-t'] with sum a+nxt
            L,R=pool[0],pool[-1]
            diff=(L+R)-(a+nxt)  # = t' - t ... we keep t left, t' right, t+t'=s
            # inner = [L+t, R-t'], sum L+R+t-t'... need L+t+R-t' = a+nxt -> t'-t = diff
            t=(s-diff)//2; tp=s-t
            assert t>=0 and tp>=0 and t+tp==s and tp-t==diff,(L,R,a,nxt,s)
            keep=pool[:t]+pool[len(pool)-tp:]
            pool=pool[t:len(pool)-tp]
        edges+= [(a,x) for x in keep]
        prev=a
    return q,edges
def graceful(edges,q):
    return sorted(abs(a-b) for a,b in edges)==list(range(1,q+1))
def buildable(q,edges):
    @lru_cache(None)
    def rec(es):
        es=list(es); m=len(es)
        if m==1: return True
        deg={}
        for a,b in es:
            deg[a]=deg.get(a,0)+1; deg[b]=deg.get(b,0)+1
        for g,dg in deg.items():
            if dg!=1: continue
            ne=[(a,b) for a,b in es if a!=g and b!=g]
            f=lambda x: x-1 if x>g else x
            ne=tuple(sorted(tuple(sorted((f(a),f(b)))) for a,b in ne))
            if graceful(ne,m-1) and rec(ne): return True
        return False
    return rec(tuple(sorted(tuple(sorted(e)) for e in edges)))
if __name__=='__main__':
    for beta in range(0,5):
      for k in range(1,6):
        if (beta+k)%2==0: continue
        for s in (1,3,5):
            q,e=hh_label(beta,s,k)
            if q>22: continue
            assert graceful(e,q)
            print(beta,s,k,q,buildable(q,e),flush=True)
