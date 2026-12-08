import random,itertools,sys
from hh import graceful,buildable
from hh3 import greedy
def gen(beta,svec,mode='outer'):
    k=len(svec); q=beta+k+sum(svec); d=beta+k
    if d%2==0: return None
    S=[];lo,hi=1,q
    while len(S)<d:
        S.append(hi);hi-=1
        if len(S)<d: S.append(lo);lo+=1
    arms=S[:k]; edges=[(0,x) for x in S]
    pool=set(range(lo,hi+1))
    for i,a in enumerate(arms):
        if i==k-1: keep=pool; pool=set()
        else:
            s=svec[i]; sig=a+arms[i+1]
            T={x for x in pool if sig-x in pool}
            keep=pool-T
            if len(keep)>s: return None
            need=s-len(keep)
            pairs=sorted({tuple(sorted((x,sig-x))) for x in T}, key=lambda p:(p[1]-p[0]), reverse=(mode=='outer'))
            for p in pairs:
                if need==0: break
                if p[0]==p[1]:
                    continue
                if need>=2:
                    keep|=set(p); need-=2
            if need==1:
                c=[p for p in pairs if p[0]==p[1] and p[0] not in keep]
                if not c: return None
                keep.add(c[0][0]); need=0
            if need: return None
            pool=pool-keep
        edges+=[(a,x) for x in keep]
    return q,edges
if __name__=='__main__':
    st={}
    for beta in range(0,4):
      for k in range(1,6):
        for svec in itertools.product(range(1,6),repeat=k):
            if beta+k+sum(svec)>17: continue
            r=gen(beta,list(svec))
            if r is None: st['none']=st.get('none',0)+1; continue
            q,e=r; assert graceful(e,q)
            b=buildable(q,e); st[b]=st.get(b,0)+1
            if not b: print('NOT',beta,svec,e)
    print(st)
