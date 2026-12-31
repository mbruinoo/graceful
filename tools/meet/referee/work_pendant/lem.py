import random
from rows import *
def check(k,a,b,c,odd):
    w=3**k;q=w//2
    s1,n,s2,used=odd_row(k,a,c) if odd else even_row(k,a,b,c)
    # row A at side0 start 0, other side start 0, next place q
    s2=s2 or []
    sums=[p+x for p,x in s1]+[w+x+y for x,y in s2]
    assert sorted(sums)==list(range(q,q+len(sums)))
    assert sorted(x for p,x in s1)==list(range(n))
    down={}
    for p,x in s1: down.setdefault(p,[]).append(x)
    ends={p for p in range(w) if p not in down}
    if s2: assert sorted(y for x,y in s2)==list(range(w))
    nxt=dict(s2); assert len(nxt)==len(s2)
    leaves=[x for x in range(n) if s2 and x not in nxt]
    vd=down[q]; lostpos=[x for x in vd if x in leaves]
    assert len(lostpos)==c if s2 else c==0
    given=[p for p in ends]+[ x for x in leaves if x not in vd]
    assert len(ends)==(a if not odd else a) and len(leaves)-len(lostpos)==b
    for p in range(w):
        if p!=q: assert len(down.get(p,[]))==(0 if p in ends else 1)
    # strands of used positions: they stop at a leaf; all others pass straight
    for p in range(w):
        if p==q: continue
        if p in ends: assert p in used
        else:
            x=down[p][0]
            if s2 and x in leaves: assert p in used
            else: assert p not in used
    assert len(used)==a+b+1
    assert (len(vd)-c if s2 else len(vd))==a+b+1
for k in (3,5,7):
    n=0
    for a in range(1,3**(k-2)+1,2):
        for c in (1,2,3,7,3**k,5*3**k): check(k,a,0,c,True); n+=1
    print('odd k',k,'ok',n)
for k in (3,5):
    n=0
    for a in range(0,3**(k-2),2):
        for b in (0,1,2,3**(k-2)-1):
            for c in (0,1,2,9,3**k):
                check(k,a,b,c,False); n+=1
    print('even k',k,'ok',n)
