"""Depth law, by listing. (1) path of K nodes, every bracket over one gap: the depths of its two ends add up to ceil(K/2)-1.
(2) core line of depth t on m nodes with a smaller core inside it (m' nodes, m' > t): the smaller one has depth t too.   usage: depth.py NMAX"""
import sys
NM=int(sys.argv[1]);c1=c2=0
def paths(n,start=None):
    w=[]
    def rec(us,ul):
        if len(w)==n: yield w;return
        for y in range(n):
            if us>>y&1: continue
            if w:
                l=abs(y-w[-1])
                if ul>>l&1: continue
            else: l=0
            w.append(y);yield from rec(us|1<<y,ul|(1<<l if len(w)>1 else 0));w.pop()
    yield from rec(0,0)
for n in range(2,NM+1):
    for w in paths(n):
        a=max(min(x,y) for x,y in zip(w,w[1:]));b=min(max(x,y) for x,y in zip(w,w[1:]))
        if a<b:
            p=a+1;d=lambda s:p-1-s if s<p else s-p
            assert d(w[0])+d(w[-1])==(n+1)//2-1,w;c1+=1
        t=w[0]
        for k in range(1,n-1):
            m=n-k;I=w[k:];lo,hi=min(I),max(I)
            if hi-lo+1!=m or m<=t or abs(w[k]-w[k-1])!=m: continue
            if not all(min(x,y)<lo and max(x,y)>hi for x,y in zip(w[:k],w[1:k])): continue
            u=w[k-1];assert (lo-u-1 if u<lo else u-hi-1)==t,(w,k);c2+=1
print(f'n <= {NM}: {c1} throat paths, {c2} cores inside cores, 0 wrong')
