import sys,random,itertools
sys.setrecursionlimit(10000)
from hh import graceful,buildable
def hh_gen(beta,svec):
    k=len(svec); q=beta+k+sum(svec); d=beta+k
    assert d%2==1
    S=[];lo,hi=1,q
    while len(S)<d:
        S.append(hi);hi-=1
        if len(S)<d: S.append(lo);lo+=1
    arms=S[:k]; edges=[(0,x) for x in S]
    pool=list(range(lo,hi+1)); prev=0
    for i,a in enumerate(arms):
        if i==k-1: keep=pool; pool=[]
        else:
            s=svec[i]; nxt=arms[i+1]; L,R=pool[0],pool[-1]
            diff=(L+R)-(a+nxt)
            if (s-diff)%2 or s<abs(diff): return None
            t=(s-diff)//2; tp=s-t
            keep=pool[:t]+pool[len(pool)-tp:]; pool=pool[t:len(pool)-tp]
        edges+=[(a,x) for x in keep]; prev=a
    return q,edges
if __name__=="__main__":
    res={}
    for beta in range(0,4):
      for k in range(1,6):
        if (beta+k)%2==0: continue
        for svec in itertools.product(range(1,6),repeat=k):
            if beta+k+sum(svec)>18: continue
            r=hh_gen(beta,list(svec))
            if r is None: res.setdefault('notype1',[]).append((beta,svec)); continue
            q,e=r; assert graceful(e,q),(beta,svec)
            b=buildable(q,e)
            res.setdefault(b,[]).append((beta,svec))
    for key,v in res.items(): print(key,len(v),v[:15])
    