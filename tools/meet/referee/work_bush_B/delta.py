"""Theorem 2 by hand.  S: a tree with N edges, a graceful line of it with c on slot N (the last).  Give every node but c one leaf:
node on slot i goes to 2i, its leaf to 2(N-i)-1, c to 2N.  (Stanton-Zarnke Delta+1 with a single edge.)  Old edges get the even lengths 2..2N, the new ones
|4i+1-2N|, all odd lengths 1..2N-1.  Turn the line round: c on slot 0.  With S = path, c inside: two combs on c.  S = spider: any number of combs.
Then the result goes into the throat of any line that has a node beside it (Huang-Kotzig-Rosa).  Everything below is tested from the definition."""
import itertools,random
def search(par):
    """a graceful line with node 0 (= c) on the last slot"""
    n=len(par);lab=[n-1]+[None]*(n-1)
    def go(i,us,ln):
        if i==n:return True
        for x in range(n-1):
            d=abs(x-lab[par[i]])
            if x not in us and d not in ln:
                lab[i]=x
                if go(i+1,us|{x},ln|{d}):return True
        return False
    return lab if go(1,frozenset([n-1]),frozenset()) else None
def ok(par,lab):return sorted(lab)==list(range(len(par))) and sorted(abs(lab[i]-lab[q]) for i,q in enumerate(par) if q is not None)==list(range(1,len(par)))
def legs(L):
    par=[None]
    for k in L:
        q=0
        for _ in range(k):par.append(q);q=len(par)-1
    return par
hosts=[([None],[0],1,0)]
def host(k,rnd):
    """random caterpillar with a throat, grown at it; c beside the throat, v = node 0 on slot 0"""
    par=[None];lab=[0];p=1;c=0
    for _ in range(k):
        low=lab[c]<p;lab=[x+(x>=p) for x in lab];lab.append(p);par.append(c)
        if not low:p+=1
        if rnd.random()<.5:c=len(par)-1
    return par,lab,p,c
def glue(H,par,lab):
    P,l,p,c=H;m=len(par)-1;low=l[c]<p;l=[x+(m if x>=p else 0) for x in l];new=lambda x:l[c]+x if low else l[c]-x;n=len(P)
    return P+[c if q==0 else n+q-1 for q in par[1:]],l+[new(x) for x in lab[1:]]
rnd=random.Random(3);cnt=none=big=0
for L in list(itertools.combinations_with_replacement(range(1,8),2))+[x for r in(3,4) for x in itertools.combinations_with_replacement(range(1,5),r) if sum(x)<=11]:
    S=legs(L);s=search(S)
    if s is None:none+=1;print('no line of the bare spider with c at an end:',L);continue
    N=len(S)-1;par=S+list(range(1,N+1));lab=[2*x for x in s]+[2*(N-s[i])-1 for i in range(1,N+1)];assert ok(par,lab)
    lab=[2*N-x for x in lab];assert ok(par,lab) and lab[0]==0
    for k in range(12):
        H=host(rnd.randint(0,40),rnd);a,b=glue(H,par,lab);assert ok(a,b) and b[0]==0;cnt+=1;big=max(big,len(a))
print(cnt,'whole trees (2, 3 or 4 combs on c, random hosts, v on slot 0), largest',big,'nodes: 0 wrong; bare spiders without a line:',none)
