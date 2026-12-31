# identities of section 1 and the strip of section 2, from the page's statements only
import random
from fractions import Fraction as Q
from collections import Counter
random.seed(1); cnt=Counter()
def u_(y,M): return {('n',y),('l',y)}
def v_(y,M): return {('n',y),('l',M-y)}
def leaves(a,ys): return [x for y in ys for x in (('n',y),('l',abs(a-y)))]
while min(cnt['even'],cnt['odd'],cnt['hi'],cnt['lo'])<20000:
    M=2*random.randint(50,5000)
    def rep():
        d=random.randint(1,M-1);y0=random.randint(1,M-1);t=random.randint(1,M-d)
        if (t-d)%2: return None
        s=random.choice((1,-1)); a=(M-d+t)//2;y1=(M+d+t)//2;b=y0+s*t
        return (d,y0,t,a,y1,b) if 0<b<M and y1<M and a>0 else None
    r=rep()
    if r:
        d,y0,t,a,y1,b=r
        base=Counter(leaves(a,[y1,t]))+Counter(leaves(b,[y0])); want=Counter([('l',d),('n',y0)])+Counter(v_(y1,M))+Counter(u_(t,M))
        assert base==want and (b-y0-d)%2==0
        if b%2==0:
            assert Counter(leaves(b,[b//2]))==Counter(u_(b//2,M)); cnt['even']+=1
        else:
            r2=rep()
            if r2 and r2[5]%2 and r2[5]!=b:
                lo,hi=sorted((b,r2[5])); y3=(lo+hi)//2;y4=(hi-lo)//2
                assert Counter(leaves(lo,[y3])+leaves(hi,[y4]))==Counter(u_(y3,M))+Counter(u_(y4,M)); cnt['odd']+=1
    a=random.randint(1,M-1)
    if a>=M/2:
        y=random.randint(1,a-1); assert Counter(leaves(a,[y,a-y]))==Counter(u_(y,M))+Counter(u_(a-y,M)); cnt['hi']+=1
    else:
        y=random.randint(a+1,M-1); assert Counter(leaves(a,[y,M+a-y]))==Counter(v_(y,M))+Counter(v_(M+a-y,M)); cnt['lo']+=1
print('identities',dict(cnt))
for M,w,z0 in ((400,40,4),(2000,200,10),(1000,37,5)):
    h=[Q(0)]*(M+1);b=[Q(0)]*(M+1)
    for x in range(M+1):
        for y in range(x+1,M+1):
            if abs(x+y-M)<w and M-(y-x)>z0: b[y-x]+=Q(1,w);h[x]+=Q(1,2*w);h[y]+=Q(1,2*w)
    eb=max(abs(b[l]-(Q(min(M-l,w),w) if M-l>z0 else 0)) for l in range(1,M+1))
    eh=0;dev=0
    for x in range(M+1):
        t=min(x,M-x)
        if t>=z0: eh=max(eh,abs(h[x]-(1 if t>=w else Q(w+t,2*w))))
        else: assert Q(w-z0-3,2*w)<=h[x]<=Q(w+z0+3,2*w)
        bb=b[M-t] if 0<t else 0
        if t<w and t>0: dev=max(dev,abs((1+bb)/2-h[x]))
    print(M,w,z0,'sum h == sum b:',sum(h)==sum(b),' w*err b',float(eb*w),' w*err h',float(eh*w),' max|a/xi-h|',float(dev),' z0/2w',z0/2/w)
