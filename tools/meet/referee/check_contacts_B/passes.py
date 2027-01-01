"""Reader B: (1) the whole selection on a toy (legs of 2 nodes at listed and unlisted sites, pairs by blocks);
(2) the ladder on random shares; (3) the count of windows at one hub on random trees, from the definitions."""
import numpy as np, math, random, collections
rng=np.random.default_rng(3); R=random.Random(3)
def toy(H,share,unl,s=.05,xi=.05,W=20,r=150,shift=True):
    """pieces: parent y, leaf z = M-y plus a random shift up to H/40 (without it y fixes all entries, and the pair load is not small);
    lengths |y-z| and y-c. share: listed shares; unl: number of other sites, which hold the rest of .25.
    Each piece keeps r of its possible rows, drawn at random, with the weight scaled up: a thinning, so that H can be large."""
    M=H-1; nl=len(share); cs=[2*i for i in range(nl+unl)]; rest=(.25-sum(share))/unl if unl else 0
    nf=rng.random(H)>xi; lf=rng.random(H)>xi; U=rng.random(H//W+1); y=np.arange(H); Q=H//40
    nb=np.zeros(H); lb=np.zeros(H); nu=np.zeros(H,int); lu=np.zeros(H,int); start=0; cand=[]; want=0
    def legal(c): return (y-c>=1)&(y>Q)&(y<M-Q)
    for i in range(nl):
        cnt=int(round(share[i]*H)); yy=y[legal(cs[i])]; yy=yy[yy//W==(yy-cs[i])//W]; d=yy-cs[i]; w=cnt/H; x=w/(1-xi)**2; assert x<=1.25*share[i]
        au=nf[yy]&lf[d]&(U[yy//W]>=start)&(U[yy//W]<start+x); start+=1.25*share[i]; want+=cnt*len(yy)/H
        nb[yy]+=w; lb[d]+=w; nu[yy]+=au; lu[d]+=au; cand.append((i,cnt,yy[au],1/H/w))
    assert start<=1 and nu.max()<=1 and lu.max()<=1
    ns=nf&(nu==0); ls=lf&(lu==0); pn=1-xi-nb; pl=1-xi-lb
    for i in range(nl,nl+unl):
        yy=y[legal(cs[i])]; cnt=int(round(rest*H)); want+=cnt*len(yy)/H; cand.append((i,cnt,yy,1/H))
    I=[];J=[];S=[];V=[]; P=0
    for i,cnt,yy,w in cand:
        if len(yy)==0: P+=cnt; continue
        k=rng.integers(0,len(yy),(cnt,r)); I.append(np.repeat(np.arange(P,P+cnt),r)); J.append(yy[k].ravel()); S.append(np.full(cnt*r,i)); V.append(np.full(cnt*r,w*len(yy)/r)); P+=cnt
    I,J,S,u=map(np.concatenate,(I,J,S,V)); c=np.array(cs)[S]; l=S<nl; Z=M-J+(rng.integers(-Q,Q+1,len(J)) if shift else 0); A=np.abs(J-Z)
    u=u*(A>0)*(A!=J-c)*(J!=Z)*ns[Z]/pn[Z]*ls[A]/pl[A]*np.where(l,1,ns[J]/pn[J]*ls[J-c]/pl[J-c]); f=u>0; I,J,S,c,l,u,Z,A=I[f],J[f],S[f],c[f],l[f],u[f],Z[f],A[f]
    O=np.stack([np.where(l,2*H+S*H+J,J),Z,H+A,np.where(l,2*H+S*H+J,H+J-c)]); T=2*H+nl*H+1; dup=l
    def load(v): return sum(np.bincount(O[k],v*(1 if k<3 else ~dup),T) for k in range(4)),np.bincount(I,v,P)
    def trim(v):
        l_,pp=load(v); g=1/np.maximum(1,pp[I])
        for k in range(4): g=np.minimum(g,1/np.maximum(1,l_[O[k]]))
        return v*g
    u=trim(u); placed=[]
    for _ in range(math.ceil(math.log(1/s)/s)):
        t=rng.random(len(u))<s*u; lt,pt=load(t.astype(float)); good=t&(pt[I]==1)
        for k in range(4): good&=lt[O[k]]==1
        placed+=[(I[k],J[k],c[k],Z[k]) for k in np.nonzero(good)[0]]; ll,lp=load(np.log1p(-s*u)); surv=(pt[I]==0)/np.exp(lp[I])
        for k in range(4): surv*=np.where((k==3)&dup,1,(lt[O[k]]==0)/np.exp(ll[O[k]]))
        u=trim((1-s)*u*surv)
    num=np.zeros(H,int); ln=np.zeros(H,int); pc=np.zeros(P,int)               # check from the numbers themselves
    for p,a,c0,z in placed:
        pc[p]+=1
        for v in (a,z): num[v]+=1; assert nf[v]
        for v in (abs(z-a),a-c0): ln[v]+=1; assert v>0 and lf[v]
    assert num.max()<=1 and ln.max()<=1 and pc.max()<=1
    return len(placed)/want
S3,S2,S0=((.12,.08,.05),0),((.1,.05),40),((),80)
for name,(share,unl),kw in (('three listed, no others',S3,{}),('two listed, 40 others',S2,{}),('80 others only',S0,{}),('three listed, finer step',S3,dict(s=.02)),('three listed, NO shift',S3,dict(shift=False))):
    print('toy, %-25s placed / wanted'%(name+':'),', '.join('%.3f (H = %d)'%(np.mean([toy(H,share,unl,**kw) for _ in range(n)]),H) for H,n in ((1600,6),(8000,4),(40000,1))),flush=True)
print('toy: no number, length or piece used twice in any run')
for _ in range(3000):
    H=10**6; I=R.randint(3,40); lam=[R.uniform(.01,.3)]; C=R.uniform(1.1,1.5)
    for _ in range(I): lam.append(.5*lam[-1]**C)
    tot=2*H; x=[]
    while tot>0 and len(x)<400:
        a=min(tot,int(H*math.exp(R.uniform(math.log(lam[-1]+1e-6),0)))+1); x.append(a); tot-=a
    st=[sum(a for a in x if lam[j+1]<a/H<=lam[j]) for j in range(I)]; j=st.index(min(st)); assert st[j]<=2*H/I
    left=[a/H for a in x if not lam[j+1]<a/H<=lam[j]]; assert all(a>lam[j] or a<=lam[j+1] for a in left) and sum(a>lam[j] for a in left)<2/lam[j]
print('ladder: 3000 random sets of shares: a step with at most 2H/I contacts, nothing left inside it')
for it in range(60):
    adj=collections.defaultdict(list); n=1
    def new(p):
        global n
        adj[p].append(n); adj[n].append(p); n+=1; return n-1
    hubs=[0]+[new(new(0)) if R.random()<.5 else new(0) for _ in range(R.randint(0,5))]; d0=40
    for h in hubs:
        for _ in range(R.randint(20,1500)):
            p=new(h)
            for _ in range(R.choice((1,1,2,3))): new(p)
            if R.random()<.3:
                q=new(p); [new(q) for _ in range(R.randint(0,4))]
    wl={v:[p for p in adj[v] if len(adj[p])<=d0 and any(len(adj[l])==1 for l in adj[p])] for v in hubs}
    h=max(hubs,key=lambda v:len(wl[v])); w=len(wl[h]); sites=set(hubs); oth=[v for v in range(n) if v not in sites]
    extra=set(R.sample(oth,R.randint(0,w//40))); sites|=extra; stack=list(sites); cnt=collections.Counter()
    while stack:                                             # closure: two neighbours among the sites make a site
        for x in adj[stack.pop()]:
            cnt[x]+=1
            if cnt[x]>=2 and x not in sites: sites.add(x); stack.append(x)
    rem=set(R.sample([v for v in oth if v not in sites],R.randint(0,w//60))); loss=len(sites)+sum(len(adj[v]) for v in rem)
    good=[p for p in wl[h] if p not in sites and p not in rem and not any(x in rem for x in adj[p]) and any(len(adj[l])==1 and l not in sites for l in adj[p])]
    assert len(good)>=w-2*loss; gs=set(good)
    for p in good: assert [x for x in adj[p] if x in sites]==[h] and not any(x in gs for x in adj[p])
    col={0:0}; qq=[0]
    for v in qq:
        for x in adj[v]:
            if x not in col: col[x]=1-col[v]; qq.append(x)
    for cl in (0,1):
        cand=set(v for v in range(n) if col[v]==cl and v not in sites and v not in rem and len(adj[v])>1); pr=1/(2*d0)
        assert sum((1-pr)**sum(x in cand for x in [p]+adj[p]) for p in good)>=(1-(d0+1)/(2*d0))*len(good)
print('one hub: 60 random trees: parents lost <= 2*losses; each has only the hub as site neighbour; no two adjacent; coins leave >= 0.49 on average')
