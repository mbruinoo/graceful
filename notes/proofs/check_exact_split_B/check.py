"""Reader B's check of exact_split_B_31dec.md, written from that page (sections 1-3), not from the writer's or
the referee's programs. Every inequality of section 3 is tested with its stated constant; the rounding error rho
is replaced by the one measured in the run. python3 check.py small | rand COUNT SEED | big N | control"""
import sys, os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import math, random, itertools
import numpy as np

def cut(par, lv):
    """section 3, 'Cut'. nodes are numbered parents first. returns list inU and the final threshold w"""
    N=len(par); L=sum(lv); n=N+L; lam=math.log2(n)
    if N<=lam: return [True]*N,0.0,1
    X=math.sqrt(N); E=math.sqrt(N/lam); inU=[False]*N; C=L; r=0; nodecuts=0
    while True:
        r+=1; w=C/E; nd=[0]*N; lf=[0]*N; leafcuts=0
        for v in reversed(range(N)):
            if inU[v]: continue
            nd[v]+=1; lf[v]+=lv[v]
            if nd[v]>X or lf[v]>w:
                inU[v]=True
                if nd[v]>X: nodecuts+=1
                else: leafcuts+=1
            elif par[v] is not None and not inU[par[v]]:
                nd[par[v]]+=nd[v]; lf[par[v]]+=lf[v]
        assert leafcuts<=E+1e-9
        new=sum(l for l,u in zip(lv,inU) if not u)
        if new==0: w=0.0; break
        if 2*new>=C: break
        C=new
    assert nodecuts<=N/X+1e-9 and r<=lam+1
    assert sum(inU)<=N/X+E*(lam+1)+1e-9
    if new: assert w<=2*new/E+1e-9
    return inU,w,r

def order(V):
    """Lemma 3 as an algorithm: rows of V sum to 0, entries at most 1"""
    N,d=V.shape; live=list(range(N)); al=np.full(N,(N-d)/N) if N>d else None; tail=[]
    while len(live)>d:
        k=len(live); al[live]*=(k-1-d)/(k-d)
        while True:
            z=[i for i in live if al[i]<1e-9]
            if z: break
            fr=[i for i in live if al[i]<1-1e-9][:d+2]
            assert len(fr)==d+2
            A=np.vstack([V[fr].T,np.ones(len(fr))]); h=np.linalg.svd(A)[2][-1]
            t=min(((1-al[i])/x if x>0 else -al[i]/x) for i,x in zip(fr,h) if abs(x)>1e-12)
            al[fr]+=t*h
        live.remove(z[0]); tail.append(z[0])
    return live+tail[::-1]

def signs(V):
    """Lemma 4 as an algorithm"""
    N,d=V.shape; x=np.zeros(N); fr=[]
    for k in range(N):
        fr.append(k)
        while len(fr)>d:
            h=np.linalg.svd(V[fr].T)[2][-1]
            t=min(((1-x[i])/c if c>0 else (-1-x[i])/c) for i,c in zip(fr,h) if abs(c)>1e-12)
            x[fr]+=t*h
            for i in list(fr):
                if abs(x[i])>1-1e-9: x[i]=round(x[i]); fr.remove(i)
    return np.where(x>=0,1,-1)

def filling(S,bx):
    """Lemma 2: the z of the boxes bx = {(i,j): weight}, steps i..j-1. Newton in z with step control"""
    if not bx: return np.ones(S)
    I=np.array([b[0] for b in bx]); J=np.array([b[1] for b in bx]); W=np.array(list(bx.values()),float)
    z=np.full(S,1+W.sum()/S)
    val=lambda z:(W*np.log((lambda c:c[J]-c[I])(np.r_[0,np.cumsum(z)]))).sum()+np.log(z).sum()-z.sum()
    for it in range(500):
        c=np.r_[0,np.cumsum(z)]; Z=c[J]-c[I]
        r=np.zeros(S+1); np.add.at(r,I,W/Z); np.add.at(r,J,-W/Z); rate=np.cumsum(r)[:S]
        g=1/z+rate-1
        if np.abs(g*z).max()<1e-9*max(1,z.max()): return z
        H=np.zeros((S+1,S+1)); q=W/Z**2
        np.add.at(H,(I,I),q); np.add.at(H,(J,J),q); np.add.at(H,(I,J),-q); np.add.at(H,(J,I),-q)
        H=np.cumsum(np.cumsum(H,0),1)[:S,:S]; H=H*z[:,None]*z[None,:]+np.eye(S)
        st=np.linalg.solve(H,g*z); t=1.0
        if st.min()<0: t=min(1,-.9/st.min())
        v=val(z)
        while val(z*(1+t*st))<v-1e-10*abs(v) and t>1e-9: t/=2
        z=z*(1+t*st)
    raise RuntimeError('no convergence')

worst={}
def le(name,a,b):
    """assert a<=b and remember the largest ratio"""
    if a>b+1e-6*max(1,abs(b)): raise AssertionError((name,a,b))
    if b>0: worst[name]=max(worst.get(name,0),a/b)

def run(par,lv,choose='even',seed=0,control=None):
    rng=np.random.default_rng(seed); N=len(par); L=sum(lv); n=N+L; lam=math.log2(n); X=math.sqrt(N); Y=math.sqrt(N*lam)
    inU,w,rounds=cut(par,lv); u=sum(inU); S=N-u; n1=n-u
    kids=[[] for _ in par]
    for v in range(1,N): kids[par[v]].append(v)
    # pieces: lists (node, colour relative to the top node)
    P=[]
    for v in range(N):
        if inU[v] or (v and not inU[par[v]]): continue
        q=[(v,1)]
        for x,c in q: q+= [(y,-c) for y in kids[x] if not inU[y]]
        P.append(q)
    k=len(P); C=sum(lv[x] for p in P for x,_ in p); cU=L-C; w1=w or 1.0
    for p in P: le('piece nodes',len(p),X); le('piece leaves',sum(lv[x] for x,_ in p),w)
    if k:
        V=np.array([[len(p)/X,sum(lv[x] for x,_ in p)/w1] for p in P]); V=V-V.mean(0)
        od=order(V) if control!='order' else sorted(range(k),key=lambda i:-V[i,1])
        P=[P[i] for i in od]
        if control is None: le('order',np.abs(np.cumsum(V[od],0)).max(),2)
        sv=np.array([[float(p[0][0]!=0),sum(c for _,c in p)/X,sum(c*lv[x] for x,c in p)/w1] for p in P])
        sg=signs(sv) if control!='signs' else np.ones(k)
        if control is None: le('signs',np.abs(np.cumsum(sv*np.array(sg)[:,None],0)).max(),6)
    step=[]; first=[]
    for i in range(k):
        first.append(len(step))
        step+=[(x,int(c*sg[i])) for x,c in P[i]]
    # step-order matching of the two lines
    lows=[[i,lv[x]] for i,(x,c) in enumerate(step) if c>0 and lv[x]]; highs=[[i,lv[x]] for i,(x,c) in enumerate(step) if c<0 and lv[x]]
    if control=='match': highs=highs[::-1]
    G=[]; a=b=0                      # G: (hub step, partner step, amount) shared
    while a<len(lows) and b<len(highs):
        m=min(lows[a][1],highs[b][1]); G.append((lows[a][0],highs[b][0],m)); lows[a][1]-=m; highs[b][1]-=m
        a+=lows[a][1]==0; b+=highs[b][1]==0
    lone=[(i,m) for i,m in lows[a:]+highs[b:]]
    bx={}
    for i,j,m in G: q=(min(i,j),max(i,j)); bx[q]=bx.get(q,0)+2*m
    for i,m in lone: bx[(i,S)]=bx.get((i,S),0)+m
    if S and cU: bx[(0,S)]=bx.get((0,S),0)+cU
    z=filling(S,bx) if S else np.zeros(0)
    T=np.r_[0,np.cumsum(z)]                                    # T[i] = start of step i, times 0..n1
    if S: assert abs(T[-1]-n1)<1e-6*n1; T*=n1/T[-1]
    # (3): low minus high leaves; (5): the planned amount identity
    A=np.zeros(S+1); B=np.zeros(S+1); D=np.zeros(S+1)
    for i,(x,c) in enumerate(step): A[i+1]=A[i]+lv[x]*(c>0); B[i+1]=B[i]+lv[x]*(c<0); D[i+1]=D[i]+c
    dev=(1-cU/n1)*T-np.arange(S+1)-A-B if S else np.zeros(1)
    X8=0
    if S:
        X8=(2*X+8*w)/((S+C)/k); st=T[first]; off=np.abs(st-np.arange(k)*n1/k).max()*k/n1
        if control is None:
            le('steps low-high',np.abs(D).max(),7*X); le('leaves low-high',np.abs(A-B).max(),7*w)
            le('identity at piece starts',np.abs(dev[first]).max(),6*w+1e-6*n1); le('identity',np.abs(dev).max(),7*w+1e-6*n1)
            le('pieces begin evenly',off,X8); le('Delta',X8,2*X+16*Y)
        else: worst['c:'+control+' start']=max(worst.get('c:'+control+' start',0),off/X8)
    # stretches: (planned number place of hub 's', from, to, amount going low, amount going high, hub node, hub colour)
    Q=[]
    for i,j,m in G:
        lo,hi=sorted((T[i],T[j])); Q.append((T[i],lo,hi,0,m,step[i][0],1)); Q.append((T[j],lo,hi,m,0,step[j][0],-1))
    for i,m in lone: Q.append((T[i],T[i],n1,m/2,m/2,step[i][0],step[i][1]))
    for v in range(N):
        if inU[v] and lv[v]: Q.append((0.0,0.0,n1,lv[v]/2,lv[v]/2,v,1))
    # planned slots and tags have one law (each side computed from its own formula)
    xs=np.arange(n+1.0); sS=[]; sT=[]; sL=[]
    for s,p,q,ml,mh,v,c in Q:
        sT.append((u+p,u+q,ml+mh)); sL.append((u+p,u+q,ml))
        for m,side in ((ml,1),(mh,-1)):
            if m==0: continue
            if side!=c: sS.append((u+(s+p)/2,u+(s+q)/2,m))        # low with high: slot = sum of the two places
            else: sS.append((n-(q-s)/2,n-(p-s)/2,m))              # same end: slot n - length
    FS,FT,FL=amount(sS,xs),amount(sT,xs),amount(sL,xs)
    if control is None or control in('order','signs'): le('laws equal (1e-6 n)',np.abs(FS-FT).max(),1e-6*n)
    # rounding: one time and one end for every leaf
    lt=[];ls=[];lh=[];sl=[];group={}
    for e in Q: group.setdefault((e[0],e[1],e[2],e[5],e[6]),[0,0]); group[(e[0],e[1],e[2],e[5],e[6])][0]+=e[3]; group[(e[0],e[1],e[2],e[5],e[6])][1]+=e[4]
    for (s,p,q,v,c),(ml,mh) in group.items():
        m=round(ml+mh); assert abs(m-ml-mh)<1e-6
        if choose=='even':
            t=p+(q-p)*(np.arange(m)+rng.random())/m
            if 0<ml<m: f=(np.arange(m)+rng.integers(2))%2; lowflag=f
            else: lowflag=np.full(m,1 if ml else 0)
        else:
            t=p+(q-p)*rng.random(m); lowflag=(rng.random(m)<ml/m)
        side=np.where(lowflag>0,1,-1); lt.append(t); ls.append(side); lh.append(np.full(m,v))
        sl.append(np.where(side!=c,u+(s+t)/2,n-1-(t-s)/2))
    lt=np.concatenate(lt); ls=np.concatenate(ls); lh=np.concatenate(lh); sl=np.concatenate(sl); assert len(lt)==L
    pre=lambda a,x:np.searchsorted(np.sort(a),x)
    rho=max(np.abs(pre(lt+u,xs)-FT).max(),np.abs(pre(lt[ls>0]+u,xs)-FL).max(),np.abs(pre(lt[ls<0]+u,xs)-FT+FL).max(),np.abs(pre(sl,xs)-FS).max())+1
    # numbering
    ev=[(T[i],0,i) for i in range(S)]+[(lt[i],1,i) for i in range(L)]; ev.sort()
    num=np.full(N,-1); num[[v for v in range(N) if inU[v]]]=np.arange(u); when=np.full(N,-1); when[num>=0]=num[num>=0]
    lnum=np.zeros(L,int); lwhen=np.zeros(L,int); p=u; q=0; now=u
    d0=3.5*X+rho+2
    for t,kd,i in ev:
        c=ls[i] if kd else step[i][1]
        if c>0: val=p; p+=1; place=val-u
        else: val=n-1-q; q+=1; place=q-1
        if control is None:
            le('real number',abs(place-t/2),d0); le('real time',abs(now-u-t),rho+2)
        if kd: lnum[i]=val; lwhen[i]=now
        else: num[step[i][0]]=val; when[step[i][0]]=now
        now+=1
    al=np.concatenate([num,lnum]); assert np.array_equal(np.sort(al),np.arange(n))
    # count
    ks=np.arange(n+1)
    cnt=lambda s:np.r_[0,np.cumsum(np.bincount(np.asarray(s,int),minlength=n+1))][:n+1]     # #values < K, K=0..n
    ln=np.abs(lnum-num[lh]); slot=n-1-ln
    leafterm=np.abs(cnt(slot)-cnt(lwhen)).max()
    v=np.arange(1,N); pa=np.array(par[1:],int); iU=np.array(inU)
    kind=np.where(iU[v],0,np.where(iU[pa],1,2)) if N>1 else np.zeros(0,int)
    es=n-1-np.abs(num[v]-num[pa]) if N>1 else np.zeros(0,int)
    co=kind==1; contact=np.abs(cnt(es[co])-cnt(when[v][co])).max() if N>1 else 0
    inn=kind==2; op=0
    if inn.any():
        a1=when[pa[inn]]; b1=when[v[inn]]; assert (a1<b1).all(); op=(cnt(a1)-cnt(b1)).max()
        assert (num[pa[inn]]<num[v[inn]]).tolist()==[bool(x) for x in (num[pa[inn]]-u<p-u)] # opposite ends
    allsl=np.concatenate([slot,es]); err=np.abs(cnt(allsl)-ks)[:n].max()
    if control is None:
        le('open',op,X); le('leaf edges',leafterm,5*rho+u+7*X+10); le('contact edges',contact,3.5*X+2*rho+u+2.5*X8+19)
        le('count',err,1+op+(kind==0).sum()+leafterm+contact)
        le('final with measured rho',err,43*Y+19.5*X+3*Y/lam+7*rho+30)
    return dict(n=n,N=N,u=u,k=k,S=S,rounds=rounds,rho=rho,err=int(err),scale=Y+(lam+2)**2,leaf=leafterm,contact=contact)

def amount(segs,xs):
    """amount below each x of a sum of even stretches (from, to, amount)"""
    p,q,m=np.array(segs,float).T; r=m/(q-p); at=np.r_[p,q]; sl=np.r_[r,-r]; o=np.argsort(at,kind='stable'); at=at[o]; sl=sl[o]
    A=np.r_[0,np.cumsum(sl)]; B=np.r_[0,np.cumsum(sl*at)]; i=np.searchsorted(at,xs); return A[i]*xs-B[i]

def shape(N,kind,rng):
    r=max(1,math.isqrt(N))
    f={'star':lambda v:0,'path':lambda v:v-1,'random':lambda v:rng.randrange(v),'legs2':lambda v:0 if v%2 else v-1,
       'stars':lambda v:0 if v<=r else 1+v%r,'binary':lambda v:(v-1)//2,'recent':lambda v:rng.randrange(max(0,v-3),v)}[kind]
    return [None]+[f(v) for v in range(1,N)]
def leaves(par,law,rng):
    N=len(par); has=set(par[1:])
    f={'one':lambda v:1,'ten':lambda v:10,'skew':lambda v:int(rng.random()**-1.3) if rng.random()<.8 else 0,
       'geom':lambda v:int(1.0+20000*0.5**(v/ (1+N/14))),'geomfast':lambda v:int(20000*0.5**v),'few':lambda v:200 if rng.random()<.05 else 0,
       'onehub':lambda v:5*N if v==N//2 else 0}[law]
    l=[min(f(v),20000) for v in range(N)]
    if law=='geom' : rng.shuffle(l)
    return [max(l[v],0 if v in has and (v or par.count(0)>1) else 1) for v in range(N)]

def small():
    """every rooted inner tree on 1..5 non-leaves with 0..3 leaves at each node"""
    c=s0=0
    for N in range(1,6):
        for ps in itertools.product(*[range(v) for v in range(1,N)]):
            par=[None]+list(ps); kids=[par.count(v) for v in range(N)]
            for lv in itertools.product(range(4),repeat=N):
                if any(kids[v]+lv[v]+(v>0)<2 for v in range(N)): continue
                r=run(par,list(lv),['even','rand'][c%2],c); c+=1; s0+=r['S']==0
    print('all rooted inner trees of 1..5 nodes, 0..3 leaves each:',c,'numberings, of them without steps',s0)
SH=('star','path','random','legs2','stars','binary','recent'); LAW=('one','ten','skew','geom','geomfast','few','onehub')
def rand(count,seed):
    rng=random.Random(seed); s0=big_s0=0
    for it in range(count):
        N=rng.randint(2,40); par=shape(N,rng.choice(SH),rng); lv=leaves(par,rng.choice(LAW),rng)
        r=run(par,lv,rng.choice(['even','rand']),it); s0+=r['S']==0; big_s0+=r['S']==0 and N>math.log2(r['n'])
    print('random, 2..40 inner nodes:',count,'numberings, without steps',s0,'(of these with N > log2 n:',big_s0,')')
def big(N,control=None,laws=LAW):
    rng=random.Random(N); out=[]
    for kd in SH:
        for law in laws:
            par=shape(N,kd,rng); lv=leaves(par,law,rng)
            r=run(par,lv,'even',N,control); out.append((r['err']/math.sqrt(N),r['err']/r['scale'],kd,law,r))
            if control is None and N<900: run(par,lv,'rand',N)
    return out
if __name__=='__main__':
    m=sys.argv[1]
    if m=='small': small()
    if m=='rand': rand(int(sys.argv[2]),int(sys.argv[3]))
    if m=='big':
        N=int(sys.argv[2]); o=big(N); x=max(o,key=lambda y:y[0])
        print('N',N,':',len(o),'trees, n',min(y[4]['n'] for y in o),'to',max(y[4]['n'] for y in o),'; worst error',x[4]['err'],'= %.2f sqrt N'%x[0],x[2],x[3],
              '; largest error/(sqrt(N log n)+(log n+2)^2) %.3f'%max(y[1] for y in o),'; pieces up to',max(y[4]['k'] for y in o))
    if m=='control':
        N=300; laws=('ten','skew','geom'); base={(x[2],x[3]):x[4] for x in big(N,'none',laws)}
        for c in ('order','signs','match'):
            o=big(N,c,laws); x=max(o,key=lambda y:y[0]); b=base[(x[2],x[3])]
            print('N 300 without',c,': worst error',x[4]['err'],'(',x[2],x[3],'), full plan there',b['err'],'; at least twice as bad on',sum(y[4]['err']>=2*base[(y[2],y[3])]['err'] for y in o),'of',len(o))
    if worst: print('  largest measured/stated:',', '.join('%s %.2f'%(k,v) for k,v in worst.items()))
