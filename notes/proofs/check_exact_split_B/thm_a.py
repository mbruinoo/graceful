"""Reader B's check of section 4 of exact_split_B_31dec.md: path cores and random graceful cores cut solidly, Theorem A's split in
exact fractions on the real numbers and lengths; then a real numbering from it by a simple choice per leaf."""
import random
from fractions import Fraction as F
import numpy as np
rng=random.Random(2)
def caterpillar(N):
    """a random caterpillar: edges N-1, N-2, .. between a low and a high pointer; every edge crosses the cut p, so s = 0"""
    a,b=0,N-1; E=[]
    while a<b:
        E.append((a,b))
        if rng.random()<.5: a+=1
        else: b-=1
    return E,max(x for x,_ in E)+1
def withinside():
    """all graceful numberings on N<=6 numbers with a solid cut and s>0 edges inside the ends"""
    import itertools
    for N in range(3,7):
        for lo in itertools.product(*[range(N-d) for d in range(1,N)]):
            E=[(x,x+d) for d,x in enumerate(lo,1)]; c=list(range(N))
            def f(v):
                while c[v]!=v: v=c[v]
                return v
            ok=True
            for x,y in E:
                x,y=f(x),f(y)
                if x==y: ok=False;break
                c[x]=y
            if not ok: continue
            for p in range(1,N):
                ins=[y-x for x,y in E if not x<p<=y]
                if ins and sorted(ins)==list(range(1,len(ins)+1)): yield N,E,p,len(ins)
def split(N,E,p,s,L,cnt):
    """cnt[number] = leaves. returns None if the condition fails, else {(node,number):share}, node/number in the final line"""
    q=N-p; low={a:p-1-a-s for a in range(p)}; high={N-1-j:q-1-j-s for j in range(q)}
    za=[a for a,o in low.items() if o==0]; zb=[a for a,o in high.items() if o==0]
    if not za or not zb: return None
    za,zb=za[0],zb[0]; up=lambda a:a if a<p else a+L; x={}
    def put(a,y,m):
        if m: x[(up(a),p+y)]=x.get((up(a),p+y),0)+m
    useA=useB=F(0)
    for D,z0 in ((low,zb),(high,za)):
        for a,o in D.items():
            if a in(za,zb) or not cnt[a]: continue
            if abs(o)>=L: return None
            f=F(cnt[a],L-abs(o))
            for y in range(L):
                own=(y<L-o if o>=0 else y>=-o) if D is low else (y>=o if o>=0 else y<L+o)
                put(a if own else z0,y,f)
            if D is low: useB+=f*abs(o)
            else: useA+=f*abs(o)
    if useA>cnt[za] or useB>cnt[zb]: return None
    for y in range(L): put(za,y,(cnt[za]-useA)/L); put(zb,y,(cnt[zb]-useB)/L)
    # exact on the final line
    n=N+L; num=[F(0)]*n; ln=[F(0)]*n; per={}
    for v in range(N): num[up(v)]+=1
    for a,b in E: ln[up(b)-up(a)]+=1
    for (h,b),m in x.items(): num[b]+=m; ln[abs(b-h)]+=m; per[h]=per.get(h,0)+m
    assert all(v==1 for v in num) and ln[0]==0 and all(v==1 for v in ln[1:])
    assert all(per.get(up(v),0)==cnt[v] for v in range(N))
    return x
def number(N,E,p,L,cnt,x):
    """choose a number for every leaf at its quantile, then hand out the free numbers in that order; error <= 2 rho measured"""
    n=N+L; up=lambda a:a if a<p else a+L; hits=[]
    for v in range(N):
        t=F(rng.randrange(1,100),100); acc=F(0)
        for b in range(p,p+L):
            acc+=x.get((up(v),b),0)
            while t<acc: hits.append((b,up(v))); t+=1
    assert len(hits)==L; hits.sort(); c=np.zeros(n,int); c0=np.zeros(n,int); h0=np.zeros(n,int)
    for a,b in E: c[up(b)-up(a)]+=1; c0[up(b)-up(a)]+=1
    for i,(b,h) in enumerate(hits): c0[abs(b-h)]+=1; h0[b]+=1; c[abs(p+i-h)]+=1
    ideal=np.array([0]*p+[1]*L+[0]*(N-p)); r=max(np.abs(np.cumsum(h0-ideal)).max(),np.abs(np.cumsum(c0)-np.arange(n)).max())
    e=np.abs(np.cumsum(c)-np.arange(n)).max(); assert e<=2*r+1; return e,r
def counts(N,L,z):
    c=[0]*N; h=rng.sample(range(N),rng.randint(1,min(N,5)))
    for _ in range(L): c[rng.choice(z) if rng.random()<.6 else rng.choice(h)]+=1
    return c
done=fail=0; top=(0,0,0)
while done<400:
    N=rng.randint(4,24); E,p=caterpillar(N); L=rng.randint(N,120); c=counts(N,L,[p-1,p]); x=split(N,E,p,0,L,c)
    if x is None: fail+=1; continue
    done+=1; e,r=number(N,E,p,L,c,x); top=max(top,(e,r,N+L))
print('caterpillar cores, 4..24 nodes: exact split',done,'; condition not met',fail,'; largest error after a simple rounding',top[0],'(rho',top[1],', n',str(top[2])+')')
done=fail=0; I=list(withinside())
for N,E,p,s in I:
    q=N-p; z=[a for a in range(p) if p-1-a==s]+[N-1-j for j in range(q) if q-1-j==s]
    for _ in range(3):
        L=rng.randint(N,30); x=split(N,E,p,s,L,counts(N,L,z or [0]))
        if x is None: fail+=1
        else: done+=1
print('all solid cores to 6 nodes with s >= 1 edges inside the ends:',len(I),'cores; exact',done,'; no node with offset 0 or condition not met',fail)
