"""Reader B, Lemma Q on small systems, exactly (fractions, all outcomes): the start with shared choices, and one round.
Half of the systems are built to share as much as possible; then a hill climb tries to push the variance up to its bound."""
import random, itertools
from fractions import Fraction as F
rng=random.Random(5)
def prod(it):
    r=F(1)
    for x in it: r*=x
    return r
def loads(rows,w,N): return [sum(w[i] for i,e in enumerate(rows) if x in e) for x in range(N)]
def pairload(rows,w,N): return max([sum(w[i] for i,e in enumerate(rows) if x in e and y in e) for x in range(N) for y in range(x)]+[F(0)])
K=3
def start(N,nc,dep,pc,rows,w,trim=True):
    p=[prod(pc[c] for c in d) for d in dep]; pmin=min(p); b=max(max(map(len,dep)),max(sum(c in d for d in dep) for c in range(nc)))
    D=loads(rows,w,N); m=max([D[x]/p[x] for x in range(N)]+[F(0)])
    if m==0: return None
    w=[a/m for a in w]; D=loads(rows,w,N); kap=pairload(rows,w,N)
    EZ=[F(0)]*N; EZ2=[F(0)]*N; Ev=[F(0)]*len(rows)
    for o in itertools.product((0,1),repeat=nc):
        q=prod(pc[c] if o[c] else 1-pc[c] for c in range(nc)); I=[all(o[c] for c in d) for d in dep]
        v=[w[i]*prod(F(I[x])/p[x] for x in e) for i,e in enumerate(rows)]
        for i in range(len(rows)): Ev[i]+=q*v[i]
        for x in range(N):
            z=sum(w[i]/p[x]*prod(F(I[y])/p[y] for y in e if y!=x) for i,e in enumerate(rows) if x in e)
            EZ[x]+=q*z; EZ2[x]+=q*z*z
        if trim:
            ex=sum(max(F(0),l-1) for l in loads(rows,v,N)); a=sum(v)
            for x in range(N):
                l=sum(v[i] for i,e in enumerate(rows) if x in e)
                if l>1: v=[v[i]/l if x in e else v[i] for i,e in enumerate(rows)]
            assert a-sum(v)<=ex and max(loads(rows,v,N))<=1
    assert Ev==w; best=0.
    for x in range(N):
        assert EZ[x]==D[x]/p[x]<=1
        bound=K*b*b*kap/pmin**K; var=EZ2[x]-EZ[x]**2; assert var<=bound,(var,bound)
        if bound: best=max(best,float(var/bound))
    return best
def system(hard):
    N=rng.randint(4,7); nc=rng.randint(4,7)
    dep=[sorted(rng.sample(range(2 if hard and x else nc),1)) if hard else sorted(rng.sample(range(nc),rng.choice((1,1,2)))) for x in range(N)]
    pc=[F(rng.randint(2 if hard else 5,9),10) for _ in range(nc)]; rows=[]
    for e in itertools.chain.from_iterable(itertools.combinations(range(N),k) for k in (1,2,3)):
        cs=[c for x in e for c in dep[x]]
        if len(cs)==len(set(cs)) and rng.random()<.7: rows.append(e)
    return N,nc,dep,pc,rows
nsys=0; tight=0; rt=0; maxr=F(1); rv=0; keep=[]
for it in range(320):
    N,nc,dep,pc,rows=system(it%2)
    if not rows: continue
    w=[F(rng.randint(0,9)) for _ in rows]; r=start(N,nc,dep,pc,rows,w)
    if r is None: continue
    tight=max(tight,r); nsys+=1; keep.append((r,(N,nc,dep,pc,rows),w))
    R=min(len(rows),9); rows2=rng.sample(rows,R); u=[F(rng.randint(1,9)) for _ in rows2]; m=max(loads(rows2,u,N)); u=[a/m for a in u]
    s=F(1,12); k1=pairload(rows2,u,N); D=loads(rows2,u,N); eps=8*s*K*K*k1; small=4*s*K*K*k1<=1
    pp=[prod(1-s*u[i] for i,e in enumerate(rows2) if x in e) for x in range(N)]; assert all(1-s*D[x]<=pp[x] for x in range(N))
    EZ=[F(0)]*N; EZ2=[F(0)]*N; EB=F(0); Esc=F(0); sub=[A for k in (2,3,4) for A in itertools.combinations(range(N),k)]; joint=dict.fromkeys(sub,F(0))
    for o in itertools.product((0,1),repeat=R):
        q=prod(s*u[i] if o[i] else 1-s*u[i] for i in range(R)); hit=set(x for i in range(R) if o[i] for x in rows2[i]); I=[x not in hit for x in range(N)]
        for A in sub:
            if all(I[x] for x in A): joint[A]+=q
        v=[(1-s)*u[i]*prod(F(I[x])/pp[x] for x in e) for i,e in enumerate(rows2)]; Esc+=q*(sum(o)+sum(v))
        at=[rows2[i] for i in range(R) if o[i]]; EB+=q*sum(bool(set(a)&set(c)) for a,c in itertools.combinations(at,2))
        for x in range(N):
            z=(1-s)/pp[x]*sum(u[i]*prod(F(I[y])/pp[y] for y in e if y!=x) for i,e in enumerate(rows2) if x in e)
            EZ[x]+=q*z; EZ2[x]+=q*z*z
    W=sum(u); assert EB<=s*s*K*W/2 and W<=Esc
    for A in sub:
        r=joint[A]/prod(pp[x] for x in A); maxr=max(maxr,r); assert r>=1 and (r<=1+eps or not small)
    if small:
        assert Esc<=(1+eps)*W
        for x in range(N):
            assert EZ[x]<=1+eps
            if k1: rv=max(rv,float((EZ2[x]-EZ[x]**2)/(4*K*k1))); assert EZ2[x]-EZ[x]**2<=4*K*k1
    rt+=1
print('start: %d systems with shared choices, exact: means unchanged, mean load/chance <= 1; variance at most %.3f of the bound; trimming right'%(nsys,tight))
keep.sort(key=lambda t:-t[0]); top=0
for r,sysm,w in keep[:8]:
    for _ in range(60):
        w2=list(w); i=rng.randrange(len(w)); w2[i]=F(rng.randint(0,20)); r2=start(*sysm,w2,trim=False)
        if r2 and r2>r: r,w=r2,w2
    top=max(top,r)
print('start, attack: hill climb on the weights reaches %.3f of the bound'%top)
# sharing matters: x with k partners that all hang on ONE coin of chance 1/2: pair load 1/(2k), variance of Z stays 1
for k in (2,4,6):
    rows=[(0,j) for j in range(1,k+1)]; w=[F(1,2*k)]*k; z=[sum(a/F(1,2)*F(o)/F(1,2) for a in w) for o in (0,1)]
    assert sum(z)/2==1 and sum(a*a for a in z)/2-1==1
print('example: k partners on one coin: pair load 1/(2k), variance 1 for every k; so b must stand in the bound')
print('round: %d systems, exact: joint chance / product between 1 and %.4f; variance at most %.3f of the bound; collisions within s^2 K W/2'%(rt,float(maxr),rv))
