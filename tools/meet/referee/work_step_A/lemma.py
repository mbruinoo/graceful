# new 2e lemma: dist(theta,H)^2 <= 220 eps^2. Random search plus hill climbing for the worst ratio.
import itertools,random,time
def nrm(a): a%=1.0; return min(a,1-a)
def best(vals):   # min over c of mean ||v-c||^2 on the circle, exact
    v=sorted(x%1.0 for x in vals); n=len(v); S=sum(v); Q=sum(x*x for x in v); m=9e9
    for i in range(n):
        if i: S+=1; Q+=2*v[i-1]+1
        m=min(m,Q/n-(S/n)**2)
    return max(m,0)
def ratio(k,d,s,a,b,P):
    e=0.0
    for z in P:
        F=[a[y]+sum(b[(s*(y-zi))%k] for zi in z) for y in range(k)]
        e+=sum(nrm(p-q)**2 for p in F for q in F)/k/k
    e/=len(P)
    D=min(best([a[y]+s*d*mu*y/k for y in range(k)])+best([b[t]-mu*t/k for t in range(k)]) for mu in range(k))
    return D/e if e>1e-12 else 0
rng=random.Random(5); worst={}; T=time.time()
while time.time()-T<150:
    k=rng.randrange(2,8); d=rng.choice((1,2)); s=rng.choice((1,-1)); P=list(itertools.product(range(k),repeat=d))
    sc=rng.choice((1,.3,.05,.01)); mu=rng.randrange(k)
    a=[-s*d*mu*y/k+sc*rng.uniform(-.5,.5) for y in range(k)]; b=[mu*t/k+sc*rng.uniform(-.5,.5) for t in range(k)]
    r=ratio(k,d,s,a,b,P); h=sc
    for it in range(150):
        a2=a[:];b2=b[:];v=rng.choice((a2,b2)); v[rng.randrange(k)]+=rng.gauss(0,h*.3)
        r2=ratio(k,d,s,a2,b2,P)
        if r2>r: a,b,r=a2,b2,r2
    worst[k,d]=max(worst.get((k,d),0),r)
print('worst dist^2/eps^2 by (k,delta):',{x:round(v,3) for x,v in sorted(worst.items())},' lemma allows 220')
