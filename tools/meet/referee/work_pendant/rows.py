# referee A: rows of Lemmas 1, 2 from the page's text (own code)
def P(p,k,d=1):
    r=0;m=1
    for j in range(k):
        r+=((p//m%3+d)%3)*m;m*=3
    return r
def base(k):
    O=sum(3**i for i in range(1,k,2));E=sum(3**i for i in range(0,k,2));return O,E
def even_row(k,a,b,c):
    """stage1 edges (p,x), size of next row, stage2 edges (x,p'). a even."""
    w=3**k;q=w//2
    s1=[(q,i) for i in range(c)]
    own=[q+s*d for d in range(1,a//2+1) for s in (1,-1)]
    for p in range(w): s1.append((q if p in own else p, c+P(p,k)))
    s1+=[(q,c+w+i) for i in range(b)]
    n=w+b+c
    s2=[(x,P(x-b-c,k)) for x in range(b+c,n)] if b+c else None
    used=set(own)|{q}|{P(i,k,-1) for i in range(b)}
    return s1,n,s2,used
def odd_row(k,a,c):
    w=3**k;q=w//2;O,E=base(k)
    d1={p:[1+P(p,k)] for p in range(w)}; d1[q].append(0)
    d2={1+u:P(u,k) for u in range(w)}
    for x,y in [(2*O,1+E),(O,1+E+2*O),(0,1+q),(2*E+O,1+2*O),(E+2*O,1+2*E)]: d1[x].remove(y)
    assert d2.pop(1+2*O)==E
    for x,y in [(O,1+E),(0,1+E+2*O),(2*E+O,1+2*E),(E+2*O,1+q),(q,1+2*O)]: d1[x].append(y)
    assert 0 not in d2; d2[0]=E
    for d in range(1,(a-1)//2+1):
        for x in (q+d,q-d):
            [y]=d1[x]; d1[x]=[]; d1[q].append(y)
    s1=[(q,i) for i in range(c-1)]+[(p,y+c-1) for p in d1 for y in d1[p]]
    s2=[(x+c-1,y) for x,y in d2.items()]
    used={q,2*O}|{q+s*d for d in range(1,(a-1)//2+1) for s in (1,-1)}
    return s1,w+c,s2,used
