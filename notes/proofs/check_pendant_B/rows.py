"""Rows for reader B's page pendant_B.md (own code). A row is a list of stages; a stage is a list of
edges (p, p'); positions are counted from the first number of each row."""
def digits(p,k): return [(p//3**j)%3 for j in range(k)]
def num(d): return sum(x*3**j for j,x in enumerate(d))
def P(p,k): return num([(x+1)%3 for x in digits(p,k)])
TH9=[5,6,2,8,4,7,0,3,1]
TH27=[14,12,15,16,11,17,10,24,25,23,26,7,8,13,21,19,5,22,20,18,3,9,2,6,4,0,1]
def theta(p,k):
    """plain stage with theta(q)=q: blocks of two digits, and one of three if k is odd"""
    r=0;b=1
    if k%2: r=TH27[p%27];p//=27;b=27;k-=3
    while k: r+=b*TH9[p%9];p//=9;b*=9;k-=2
    return r
def even(k,a,b,c,centre=False):
    """returns stages, labels {(row,pos):what}, size of the middle row (or None)"""
    w=3**k;q=w//2;S=set();E=[(q,i) for i in range(c)];lab={(0,q):'v'}
    for d in range(1,a//2+1): S|={q-d,q+d}
    for i in range(c): lab[1,i]='lost'
    for i in range(b): lab[1,c+i]='leaf'
    for s in S: lab[0,s]='leaf'
    E+=[(q if p in S else p,c+P(p,k)) for p in range(w)]+[(q,c+w+i) for i in range(b)]
    if b+c==0: return [E],lab,[w,w]
    return [E,[(p,P(p-b-c,k)) for p in range(b+c,w+b+c)]],lab,[w,w+b+c,w]
def odd(k,a,c):
    w=3**k;q=w//2;O=sum(3**i for i in range(1,k,2));e=sum(3**i for i in range(0,k,2))
    assert e==3*O+1 and w==2*e+2*O+1 and a%2 and c>=1 and k%2
    S=set();lab={(0,q):'v',(0,2*O):'leaf'}
    for d in range(1,(a-1)//2+1): S|={q-d,q+d}
    for s in S: lab[0,s]='leaf'
    t=c-1;new={O:e,0:e+2*O,2*e+O:2*e,e+2*O:q}
    assert not S&(set(new)|{2*O})
    E=[(q,i) for i in range(t+1)]      # t lost leaves and the strand of v at position t
    for p in range(w):
        if p==2*O: continue
        E.append((q if p in S else p,t+1+new.get(p,P(p,k))))
    E.append((q,t+1+2*O))
    for i in range(t): lab[1,i]='lost'
    lab[1,t+1+2*O]='lost'
    F=[(t,e)]+[(t+1+p,P(p,k)) for p in range(w) if p!=2*O]
    return [E,F],lab,[w,w+c,w]
def pair(k,d1,d2):
    w=3**k;q=w//2;r=(q-4,q-1);g={q-3:r[0],q-2:r[1]};lab={(0,r[0]):'v0',(0,r[1]):'v1',(0,q-3):'leaf0',(0,q-2):'leaf1'}
    for i,d in enumerate((d1,d2)):
        for x in range(1,(d-3)//2+1):
            for s in (-1,1): g[r[i]+9*s*x]=r[i];lab[0,r[i]+9*s*x]='leaf%d'%i
    assert len(g)==d1+d2-4
    return [[(g.get(p,p),P(p,k)) for p in range(w)]],lab,[w,w]
def two_more(k):
    w=3**k;q=w//2
    E=[(q,0)]+[(q+1+i,i) for i in range(q+1)]+[(i,q+2+i) for i in range(q)]+[(w,q+1)]
    return [E,[(p,P(p-1,k)) for p in range(1,w+1)]],{},[w+1,w+1,w]
def exchange(k):
    w=3**k;q=w//2
    up=[(4,0),(5,0),(3,3),(7,3),(8,4),(6,5),(1,6),(2,7),(0,8)]
    dn=[(1,3),(1,4),(2,5),(2,7),(4,8),(5,6),(6,0),(7,1),(8,2)]
    return [[(a,q-4+h) for a,h in up]+[(p,P(p,k)) for p in range(9,w)],
            [(q-4+h,w-9+b) for h,b in dn]+[(p,P(p,k)) for p in range(w) if abs(p-q)>4]],{},[w,w,w]
def balance(k,stages,size,extra=0):
    """places used once each over the whole row, last row in balance"""
    w=3**k;q=w//2;A=[0,0];st=[0]*(len(size))
    n=[0,0];tot=[];
    for r,s in enumerate(size): st[r]=n[r%2];n[r%2]+=s
    for r,E in enumerate(stages): tot+=[st[r]+st[r+1]+x+y for x,y in E]
    F=len(tot);r=len(size)-1
    return sorted(tot)==list(range(q,q+F)) and size[r]==w and F==st[r]+(n[(r+1)%2]) 
