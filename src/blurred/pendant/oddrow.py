"""The odd row (PENDANT.md, Lemma 2) and the even row (Lemma 1): every sum once, every position once; k = 3, 5, 7. Also the identity E = 3O+1."""
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../notes/proofs/check_long_stretches_fresh'))
from rows import P
from collections import Counter
def check(w,q,e1,e2,a,b,c):
    X=w+b+c; assert sorted(y for _,y in e1)==list(range(X)) and sorted(y for _,y in e2)==list(range(w))
    assert sorted([x+y for x,y in e1]+[w+x+y for x,y in e2])==list(range(q,q+X+w))
    d1=Counter(x for x,_ in e1); d2=Counter(x for x,_ in e2)
    assert d1[q]==1+a+b+c and sum(d1[p]==0 for p in range(w))==a and all(d1[p]<=1 for p in range(w) if p!=q) and max(d2.values())==1 and len(d2)==w
n=0
for k in(3,5,7):
    w=3**k;q=(w-1)//2;p1=P(k);O=sum(3**i for i in range(1,k,2));E=sum(3**i for i in range(0,k,2)); assert E==3*O+1 and O+E==q
    M=(3**(k-2)-1)//2
    for h in sorted({0,1,2,M//2,M}):
        if h>M: continue
        for c in(1,2,3,w,5*w):
            f=c-1; ow=[2*O]+[q+s*d for d in range(1,h+1) for s in(1,-1)]
            ch={O:1+E,0:1+E+2*O,2*E+O:1+2*E,E+2*O:1+q}; assert not set(ch)&set(ow)
            e1=[(q,i) for i in range(c)]+[(q,f+1+2*O)]+[(q if p in ow else p,f+ch.get(p,1+p1[p])) for p in range(w) if p!=2*O]
            e2=[(f,E)]+[(f+1+u,p1[u]) for u in range(w) if u!=2*O]
            check(w,q,e1,e2,2*h+1,0,c); n+=1
            for b in(0,1,w//9-1):
                ow=ow[1:] if len(ow)%2 else ow
                e1=[(q,i) for i in range(c)]+[(q if p in ow else p,c+p1[p]) for p in range(w)]+[(q,c+w+i) for i in range(b)]
                check(w,q,e1,[(p,p1[p-b-c]) for p in range(b+c,w+b+c)],2*h,b,c); n+=1
print(n,"rows right (w = 27, 243, 2187)")
