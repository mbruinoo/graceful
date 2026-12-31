from rows import *
from collections import Counter
def test(k,R,own,given,lost,nv,joins=0):
    st,lab,size=R;assert balance(k,st,size)
    up=Counter();dn=Counter()
    for r,E in enumerate(st):
        for x,y in E: dn[r,x]+=1;up[r+1,y]+=1
    for r,s in enumerate(size):
        for p in range(s):
            l=lab.get((r,p),'')
            if r==0: up[r,p]+=(p<3**k)
            if r==len(size)-1: dn[r,p]+=1
            if l.startswith('v'): continue
            assert up[r,p]+dn[r,p]==(1 if l else 2),(r,p,l)
            if l: assert up[r,p]==1
    for r,s in enumerate(size):          # nothing outside the rows
        assert all(p<s for (rr,p) in list(up)+list(dn) if rr==r)
    c=Counter(l[:4] for l in lab.values());assert c['lost']==lost and c['leaf']==given
    return [up[x]+dn[x] for x in lab if lab[x][0]=='v']
n=Counter()
for k in (3,5,7):
    w=3**k
    for c in (1,2,3,7,w,3*w):
        for a in range(1,min(3**(k-2),60)+1,2):
            assert test(k,odd(k,a,c),0,a,c,1)==[a+2+c];n['odd']+=1
for k in (3,4,5,6):
    w=3**k
    for c in (0,1,2,9,w,2*w+1):
        for a in range(0,min(3**(k-2),20),2):
            for b in range(0,min(w//9,9)): assert test(k,even(k,a,b,c),0,a+b,c,1)==[a+b+2+c];n['even']+=1
for k in (3,4,5,6):
    top=[d for d in (3,5,7,9) if 9*(d-3)//2<3**k//2-8]
    for d1 in top:
        for d2 in top: assert test(k,pair(k,d1,d2),0,d1+d2-4,0,2)==[d1,d2];n['pair']+=1
    test(k,exchange(k),0,0,0,0);assert balance(k,*[two_more(k)[i] for i in (0,2)]);n['exchange, two more']+=1
for k in range(2,10):
    w=3**k;q=w//2;t=[theta(p,k) for p in range(w)]
    assert sorted(t)==list(range(w)) and sorted(p+x for p,x in enumerate(t))==list(range(q,3*q+1)) and t[q]==q;n['theta']+=1
print('rows right:',dict(n))
