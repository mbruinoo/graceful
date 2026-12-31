"""Reader B's check of notes/proofs/tighter_B_31dec.md, written from the text. Standard library only.
usage: check.py small | big | controls | numbers"""
import sys, random, math
from collections import deque

def recipe(n, adj, h, s0, bad=None):
    """returns (label, info). bad: None | 'nomerge' | 'allearly' | 'away' | 'ahead' """
    par=[-1]*n; order=[0]; par[0]=0
    for v in order:
        for w in adj[v]:
            if w!=par[v]: par[w]=v; order.append(w)
    par[0]=-1
    rem=[1]*n; cut=[False]*n
    for v in reversed(order):
        if rem[v]>h: cut[v]=True; rem[v]=0
        if par[v]>=0: rem[par[v]]+=rem[v]
    cuts=[v for v in order if cut[v]]          # parents first
    sig=len(cuts); assert sig>=1 and sig*(h+1)<=n
    # pieces and contacts
    seen=[False]*n; pieces=[]
    for v in order:
        if cut[v] or seen[v]: continue
        comp=[v]; seen[v]=True
        for x in comp:
            for w in adj[x]:
                if not cut[w] and not seen[w]: seen[w]=True; comp.append(w)
        if par[v]>=0: contact,cn=v,par[v]
        else: contact,cn=next((x,w) for x in comp for w in adj[x] if cut[w])
        assert len(comp)<=h
        pieces.append((contact,cn,comp))
    label=[None]*n; side=[None]*n; time=[None]*n
    cnt=[0,0]; T=0
    def put(v,s):
        nonlocal T
        label[v]=cnt[s] if s==0 else n-1-cnt[1]
        side[v]=s; time[v]=T; cnt[s]+=1; T+=1
    for i,v in enumerate(cuts): put(v,i%2)
    # inside a piece: order of nodes with colours (+1 = contact colour)
    def inner(contact,comp):
        col={contact:1}; q=[contact]; up={contact:None}
        for x in q:
            for w in adj[x]:
                if not cut[w] and w!=up[x]: up[w]=x; col[w]=-col[x]; q.append(w)
        kids={x:[w for w in adj[x] if not cut[w] and w!=up[x]] for x in comp}
        av={1:[[],[]],-1:[[],[]]}            # colour -> [with kids, without]
        def add(x): av[col[x]][0 if kids[x] else 1].append(x)
        add(contact); d=0; seq=[]; b=sum(col.values()); lo=hi=0
        while len(seq)<len(comp):
            want=-1 if d>0 else 1
            if bad=='ahead': want=-want
            c=want if av[want][0] or av[want][1] else -want
            x=(av[c][0] or av[c][1]).pop()
            seq.append((x,col[x])); d+=col[x]; lo=min(lo,d); hi=max(hi,d)
            for w in kids[x]: add(w)
        if bad is None: assert min(0,b)-2<=lo and hi<=max(0,b)+2, "colour claim"
        return seq,b,lo,hi,up
    streams={}
    for contact,cn,comp in pieces:
        s=len(comp); key=s if s<=s0 else 'B'
        seq,b,_,_,up=inner(contact,comp)
        # beta = low-high if the contact is early (opposite side to its cut node)
        es=1-side[cn]
        beta=b if es==0 else -b
        streams.setdefault(key,[]).append(dict(seq=seq,beta=beta,es=es,size=s,cn=cn,contact=contact,up=up))
    queues={}; info=dict(sig=sig,h=h,s0=s0,P=len(pieces),n=n,streams={})
    for key,pl in streams.items():
        units=[]; left=[]
        for sign in (1,0):
            grp=[p for p in pl if (p['beta']>=0)==bool(sign)]
            random.shuffle(grp)
            while len(grp)>=2: a,b2=grp.pop(),grp.pop(); units.append([a,b2])
            left+=grp
        if left: units.insert(random.randint(0,len(units)),left); lu=left
        else: lu=None
        sizes=[sum(p['size'] for p in u) for u in units]
        if key=='B':
            U=len(units); N=sum(sizes); ab=N/U
            big=[u for u,z in zip(units,sizes) if z*U>=N]; sm=[u for u,z in zip(units,sizes) if z*U<N]
            units=[]; S=0
            for i in range(U):
                u=(big if S*U<=i*N else sm).pop()
                units.append(u); S+=sum(p['size'] for p in u)
                assert -ab-1e-9<=S-(i+1)*ab<=2*h-ab+1e-9, "unit order"
        m=h if key=='B' else key
        D=0; flat=[]
        for u in units:
            isleft=u is lu
            if isleft:
                ch=[]
                dd=D
                for p in u:
                    early=(p['beta']*dd<=0)          # brings D towards 0
                    ch.append(early); dd+=p['beta'] if early else -p['beta']
                pp=list(u)
            else:
                pp=sorted(u,key=lambda p:-abs(p['beta']))
                pos=pp[0]['beta']>0 or (pp[0]['beta']==0 and pp[1]['beta']>=0)
                first_early = not ((D>=0)==pos)
                if bad=='away': first_early=not first_early
                ch=[first_early, not first_early]
            if bad=='allearly': ch=[True]*len(pp)
            for p,e in zip(pp,ch):
                p['early']=e
                D+=p['beta'] if e else -p['beta']
                flat.append(p)
            if bad is None: assert abs(D)<=m, "D between units"
        info['streams'][key]=flat
        q=[]
        for p in flat:
            sd=p['es'] if p['early'] else 1-p['es']     # side of the contact
            for x,c in p['seq']: q.append((x, sd if c==1 else 1-sd))
        queues[key]=q
    # merge: earliest deadline first among released
    M=n-sig
    merged=[]
    if bad=='nomerge':
        for k in sorted(queues,key=str): merged+=queues[k]
    else:
        import heapq
        rel=[[] for _ in range(M+2)]
        for k,q in queues.items():
            N=len(q)
            for j in range(1,N+1):
                r=(j-1)*M//N+1; d=-(-j*M//N); rel[r].append((d,str(k),j,k))
        heap=[]; it={k:iter(q) for k,q in queues.items()}; got={k:0 for k in queues}
        for t in range(1,M+1):
            for job in rel[t]: heapq.heappush(heap,job)
            d,_,j,k=heapq.heappop(heap); assert d>=t, "deadline missed"
            merged.append(next(it[k])); got[k]+=1
        assert not heap
    for x,s in merged: put(x,s)
    assert sorted(label)==list(range(n)), "not one to one"
    info.update(label=label,time=time,side=side,par=par,cut=cut,cuts=cuts,merged=merged,pieces=pieces)
    return label,info

def check(n,adj,h,s0,stats):
    label,I=recipe(n,adj,h,s0)
    sig,P=I['sig'],I['P']; M=n-sig; kap=P/M
    Ds=h+s0*(s0+5)/2+3; r=h/(s0+1)
    # per stream: the chosen-edge allowance, maximised over all times
    pos={x:i for i,(x,_) in enumerate(I['merged'])}
    for key,flat in I['streams'].items():
        N=sum(p['size'] for p in flat); Pj=len(flat); al=N/M
        start=sorted((pos[p['contact']],p['early']) for p in flat)
        lam=sum(p['early'] for p in flat)-Pj/2
        nodes={x for p in flat for x,_ in p['seq']}
        c=e=xj=0; A=[];B=[];tt=[]
        k=0
        for x in range(M+1):
            if x>0 and I['merged'][x-1][0] in nodes: xj+=1
            while k<len(start) and start[k][0]<x: c+=1; e+=start[k][1]; k+=1
            assert abs(xj-al*x)<1, "merge"
            g=e-c/2; t=c-x*Pj/M
            A.append(g+t/2); B.append(g-t/2); tt.append(t)
        up=max(A)-lam+max(B)-min(tt); lo=min(A)-lam+min(B)-max(tt)
        if key=='B':
            assert -r-12-1e-9<=lo and up<=3*r+8+1e-9, ("stream B",lo,up,r)
            stats['B']=max(stats.get('B',-99),up-3*r,-lo-r)
        else:
            assert -4<lo and up<4, ("small stream",key,lo,up)
            stats['s']=max(stats.get('s',0),up,-lo)
    # D over time
    D=0
    for v in sorted(range(n),key=lambda v:I['time'][v]):
        D+=1 if I['side'][v]==0 else -1
        assert abs(D)<=Ds, "D*"
    if n<sig+Ds+2: return
    lengths=sorted(abs(label[v]-label[I['par'][v]]) for v in range(1,n))
    longer=[0]*(n+1)
    for l in lengths: longer[l]+=1
    Em =sig+kap/2*(Ds+2)+5*s0+r+12
    Ep =max(h+kap*sig/2,sig/2)+s0*(s0+1)/2+kap/2*(Ds+2)+5*s0+3*r+12
    Em2=sig+kap/2*(Ds-1)+4*s0+r+12
    Ep2=max(h-1+s0*(s0-1)/2+kap/2*(sig+Ds), sig/2+kap/2*Ds)+4*s0+3*r+8
    assert Em2<=Em and Ep2<=Ep
    N=0
    for t in range(n-1,-1,-1):
        e=N-(n-1-t)
        assert -Em2-1e-9<=e<=Ep2+1e-9, ("error",n,h,s0,t,e,Em2,Ep2)
        stats['ratio']=max(stats.get('ratio',0), e/Ep2, -e/Em2)
        N+=longer[t]
    dev=max(abs(l-(i+1)) for i,l in enumerate(lengths))
    assert dev<=max(Em2,Ep2)
    stats['full']=stats.get('full',0)+1

def fromparents(ps):
    n=len(ps)+1; adj=[[] for _ in range(n)]
    for i,p in enumerate(ps,1): adj[i].append(p); adj[p].append(i)
    return n,adj

def rooted_trees(n):
    """all rooted trees as level sequences (Beyer-Hedetniemi)"""
    L=list(range(n))
    while True:
        last={}; ps=[]
        for i,l in enumerate(L):
            if i: ps.append(last[l-1])
            last[l]=i
        yield ps
        p=n-1
        while p>0 and L[p]==1: p-=1
        if p==0: return
        q=p-1
        while L[q]!=L[p]-1: q-=1
        for i in range(p,n): L[i]=L[i-(p-q)]

def family(name,n,rng):
    if name=='path': return [i-1 for i in range(1,n)]
    if name=='star': return [0]*(n-1)
    if name=='random': return [rng.randrange(i) for i in range(1,n)]
    if name=='binary': return [(i-1)//2 for i in range(1,n)]
    if name=='caterpillar':
        ps=[];spine=0
        for i in range(1,n):
            if rng.random()<0.3: ps.append(spine); spine=i
            else: ps.append(spine)
        return ps
    q=max(2,int(math.sqrt(n/2)))
    ps=[]; i=1; hub=0; used=0
    while i<n:
        if name=='blobs': size=q
        elif name=='mixed': size=rng.choice([1,1,2,3,q//2+1,q,q])
        else: size=rng.randint(1,q)
        size=min(size,n-i); root=i
        ps.append(hub)
        for j in range(1,size):
            if name=='mixed' and rng.random()<0.5: ps.append(root)
            else: ps.append(root+rng.randrange(j))
        i+=size; used+=1
        if name=='hubs' and used%5==0 and i<n: ps.append(hub); hub=i; i+=1
    return ps
FAM=['path','star','random','binary','caterpillar','blobs','mixed','hubs']

def mode_small():
    stats={}; rng=random.Random(1); random.seed(1); c=0; trees=0
    for n in range(3,12):
        for ps in rooted_trees(n):
            trees+=1; nn,adj=fromparents(ps)
            for h in range(1,n):
                for s0 in range(0,min(h,3)+1):
                    check(nn,adj,h,s0,stats); c+=1
    print('rooted trees 3..11:',trees,'numberings:',c,stats)
    stats={}; c=0
    for it in range(20000):
        n=rng.randint(12,200)
        nn,adj=fromparents(family(rng.choice(FAM),n,rng))
        h=rng.randint(1,min(n-1,rng.choice([4,12,40,n-1]))); s0=rng.randint(0,min(h,6))
        check(nn,adj,h,s0,stats); c+=1
    print('random 12..200:',c,stats)

def mode_big():
    rng=random.Random(2); random.seed(2)
    for n in (1000,10000,100000):
        h=math.isqrt(n//2)
        while 2*h*h<n: h+=1
        s0=math.ceil((2*h)**(1/3))-1
        claim=1.25*math.sqrt(2*n)+3*n**(1/3)+8*n**(1/6)+20
        for f in FAM:
            nn,adj=fromparents(family(f,n,rng)); stats={}
            check(nn,adj,h,s0,stats)
            lab,I=recipe(nn,adj,h,s0)
            ps=I['par']
            ls=sorted(abs(lab[v]-lab[ps[v]]) for v in range(1,nn))
            dev=max(abs(l-i-1) for i,l in enumerate(ls))
            assert dev<=claim
            print(n,f,'h',h,'s0',s0,'sigma',I['sig'],'pieces',I['P'],'deviation',dev,'theorem',round(claim),flush=True)
        for _ in range(12):
            nn,adj=fromparents(family(rng.choice(FAM),n,rng))
            check(nn,adj,rng.randint(2,4*h),rng.randint(0,2),{})
    print('big: all hold')

def mode_controls():
    rng=random.Random(3); random.seed(3); n=100000; h=224; s0=7
    claim=1.25*math.sqrt(2*n)+3*n**(1/3)+8*n**(1/6)+20
    def hubtree(sizes,leaves):
        # one centre; stars of the given sizes hung by their middle, and single leaves
        ps=[]; i=1
        for z in sizes:
            ps.append(0); root=i; i+=1
            for j in range(1,z): ps.append(root); i+=1
        ps+= [0]*leaves
        return fromparents(ps)
    def devtree(t,bad):
        nn,adj=t; lab,I=recipe(nn,adj,h,s0,bad=bad); ps=I['par']
        ls=sorted(abs(lab[v]-lab[ps[v]]) for v in range(1,nn))
        return max(abs(l-i-1) for i,l in enumerate(ls))
    trees={'stars+leaves':hubtree([h]*300,30000),'two star sizes+leaves':hubtree([h,h//2]*300,100000)}
    ok=True
    for bad in ('nomerge','allearly','away'):
        d={}
        for name,t in trees.items():
            good=devtree(t,None); assert good<=claim
            d[name]=(good,devtree(t,bad))
        broke=max(v[1] for v in d.values())>claim
        print('control',bad,'(recipe, broken):',d,'theorem',round(claim),'-> FAILS as it should' if broke else '-> did not break'); ok&=broke
    # colour rule reversed: the colour claim must break on some small piece
    broke=0
    for it in range(200):
        nn,adj=fromparents(family('random',60,rng))
        lab,I=recipe(nn,adj,20,0,bad='ahead')
        sd=I['side']
        for p in I['pieces']:
            comp=set(p[2]); c0=None; col={p[0]:1}; q=[p[0]]
            for x in q:
                for w in adj[x]:
                    if w in comp and w not in col: col[w]=-col[x]; q.append(w)
            d=lo=hi=0
            for x in sorted(comp,key=lambda v:I['time'][v]): d+=col[x]; lo=min(lo,d); hi=max(hi,d)
            b=d
            broke+= not (min(0,b)-2<=lo and hi<=max(0,b)+2)
    print('control ahead: colour claim broken on',broke,'pieces'); ok&=broke>0
    assert ok,"a control did not fail"

def mode_numbers():
    def E(n,h,s0):
        sig=n/(h+1); Ds=h+s0*(s0+5)/2+3; r=h/(s0+1)
        Em=sig+(Ds+2)/2+5*s0+r+12
        Ep=max(h+sig/2,sig/2)+s0*(s0+1)/2+(Ds+2)/2+5*s0+3*r+12
        return max(Em,Ep)
    def H(n):
        h=math.isqrt(n//2)
        while 2*h*h<n: h+=1
        return h
    best=lambda n:min(E(n,H(n),s) for s in range(0,min(H(n),60)+1))
    four=lambda n:E(n,H(n),min(H(n),math.ceil((2*H(n))**(1/3))-1))
    closed=lambda n:1.25*math.sqrt(2*n)+3*n**(1/3)+8*n**(1/6)+20
    for name,f in (('section 3, best s0',best),('section 3, s0 of section 4',four),('formula of Theorem 3',closed)):
        a=max(n for n in range(3,40001) if f(n)>=math.sqrt(10*n)+3)
        b=max(n for n in range(3,40001) if f(n)>=4*math.sqrt(n))
        print(f'{name}: last n not below sqrt(10n)+3 = {a}; below 4 sqrt(n): {b}; at 10^6: {f(10**6):.1f}')
    for n in range(362,40001):
        h=H(n); s=min(range(0,min(h,60)+1),key=lambda s:E(n,h,s))
        assert n>=n/(h+1)+h+s*(s+5)/2+3+2, "bound of section 3 used outside its range"
    for n in range(3,60001):
        assert four(n)<=closed(n) or closed(n)>=n-2
    for n in range(3,61): assert closed(n)>=n-2
    print('closed form covers section 4 for n to 60,000; theorem vacuous to n=60')

{'small':mode_small,'big':mode_big,'controls':mode_controls,'numbers':mode_numbers}[sys.argv[1]]()
