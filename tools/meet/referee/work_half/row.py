"""Referee A: the row mechanism of BELOW_HALF.md sections 3, 6, 7, from the text, small parameters.
Mechanism only: says nothing about Theorem 1's bound.   python3 row.py"""
import numpy as np, math
W=0.06; TH=0.08

def lemma5(r,w,G=4000):
    # v/v_m on [0,w]: 1 + r(1-t/w) + rY,  -Y' = 2(1/2 + r(1-t/w)+rY)/(1-2t), Y(w)=0
    t=np.linspace(0,w,G); Y=np.zeros(G)
    for i in range(G-1,0,-1):
        Y[i-1]=Y[i]+(t[i]-t[i-1])*2*(.5+r*(1-t[i]/w)+r*Y[i])/(1-2*t[i])
    return t,Y

def model(r,w):
    t0,Y=lemma5(r,w)
    def v(t):
        e=np.minimum(t,1-t)
        return np.where(e<w,1+r*(1-e/w)+r*np.interp(e,t0,Y),1.0)
    g=np.linspace(0,1,200001); vv=v(g); V=np.concatenate([[0],np.cumsum((vv[1:]+vv[:-1])/2)]); V/=V[-1]
    return g,V,v

def build(n_p,L,order,seed,U=0):
    rng=np.random.default_rng(seed)
    pieces=[]
    for i in range(n_p):
        hubs=[]
        for pos in sorted(rng.choice(L,size=int(rng.integers(1,3)),replace=False)):
            k=int(rng.choice([1,1,3,6])); c=int(rng.integers(2,L//k+2))
            hubs.append((int(pos),c,k))
        pieces.append(hubs)
    def vec(h,s):
        steps=sum((1 if (s+j)%2 else -1) for j in range(L)); a=np.zeros(5)
        a[0]=steps
        for pos,c,k in h:
            sign=-1 if (s+pos)%2 else 1       # + at low hubs
            a[1]+=sign*c; a[2]+=sign*c*k; a[3]+=sign*c*(2-k)
        a[4]=1 if s else -1
        tot=np.array([sum(c for _,c,_ in h),sum(c*k for _,c,k in h)],float)
        return a,tot
    if order=="even":
        T=np.array([vec(h,0)[1] for h in pieces]); avg=T.mean(0); left=set(range(n_p)); run=np.zeros(5); run2=np.zeros(2); seq=[]
        scale=np.array([L,L,L*2,L*2,1.0]); sc2=np.array([L,L*2.0])
        while left:
            best=None
            for i in left:
                e2=np.sum(((run2+T[i]-avg)/sc2)**2)
                for s in (0,1):
                    key=e2+np.sum(((run+vec(pieces[i],s)[0])/scale)**2)
                    if best is None or key<best[0]: best=(key,i,s)
            _,i,s=best; left.remove(i); run+=vec(pieces[i],s)[0]; run2+=T[i]-avg; seq.append((pieces[i],s))
    else:   # uneven control: sorted by branch size
        ps=sorted(pieces,key=lambda h:(h[0][2],h[0][1])); seq=[(h,int(rng.integers(2))) for h in ps]
    return seq

def solve(seq,L,U,mode,w=W,th=TH,seed=0,verbose=False):
    side=[0]; hubs=[]          # step 0 = root (the set U), low
    for h,s in seq:
        base=len(side)
        side+= [ (s+j)%2 for j in range(L)]
        for pos,c,k in h: hubs.append(dict(s=base+pos,c=c,m=k,nu=2-k,low=(s+pos)%2==0))
    S=len(side); light=sum(a['c']*a['m'] for a in hubs); r=light/(S-1); n=S+light+U
    low=[a for a in hubs if a['low']]; high=[a for a in hubs if not a['low']]
    Cl=sum(a['c'] for a in low); Ch=sum(a['c'] for a in high)
    boxes=[]                   # (i0,i1,kind,a,b,x)
    if mode=="row":
        g,V,v=model(r,w)
        cuml=np.cumsum([0]+[a['c'] for a in low])/Cl; cumh=np.cumsum([0]+[a['c'] for a in high])/Ch
        X={}
        for ia,a in enumerate(low):
            K=300
            us=cuml[ia]+(cuml[ia+1]-cuml[ia])*(np.arange(K)+.5)/K
            t=np.interp(us,V,g); e=np.minimum(t,1-t); vt=v(t); mir=t>.5
            prts=[]
            mid=e>=w
            prts.append((t[mid]+w, .5*np.ones(mid.sum()))); prts.append((t[mid]-w,.5*np.ones(mid.sum())))
            z=~mid; inward=np.where(mir[z],t[z]-w,t[z]+w)
            prts.append((inward, .5/vt[z])); prts.append((1-t[z], 1-.5/vt[z]))
            meas=(cuml[ia+1]-cuml[ia])/K
            for tp,pr in prts:
                if len(tp)==0: continue
                vp=np.interp(np.clip(tp,0,1),g,V)
                ib=np.clip(np.searchsorted(cumh,vp,side='right')-1,0,len(high)-1)
                acc=np.bincount(ib,weights=pr*meas,minlength=len(high))
                for j in np.nonzero(acc)[0]: X[(ia,j)]=X.get((ia,j),0)+acc[j]
        for (ia,j),val in X.items():
            a,b=low[ia],high[j]; x=(1-2*th)*min(Cl,Ch)*val
            i0,i1=sorted((a['s'],b['s']))
            if i1-i0<1: i1=i0+1
            boxes.append((i0,i1,'pair',a,b,x))
    Xs=max(2,int(w*S/3))
    restb={}
    for a in hubs:
        i0=min(a['s'],S-Xs); restb[id(a)]=(i0,S,a['s']>S-Xs)
    sg=np.where(np.array(side)==1,1.0,-1.0)
    ell={id(a):(3*th*a['c'] if mode=="row" else a['c']) for a in hubs}
    rho=np.zeros(S); z=np.full(S,n/S); z[0]=1
    I0=[b[0] for b in boxes]+[restb[id(a)][0] for a in hubs]+[1]
    I1=[b[1] for b in boxes]+[S]*len(hubs)+[S]
    I0=np.array(I0); I1=np.array(I1)
    for outer in range(600):
        wt=np.array([b[5]*(b[3]['m']+b[4]['m']) for b in boxes]+[ell[id(a)]*a['m'] for a in hubs]+[U])
        gg=1+rho
        for it in range(4000):
            Z=np.concatenate([[0],np.cumsum(z)]); ZJ=Z[I1]-Z[I0]
            dif=np.bincount(I0,weights=wt/ZJ,minlength=S+1)-np.bincount(I1,weights=wt/ZJ,minlength=S+1)
            rate=np.cumsum(dif)[:S]; zn=gg+z*rate
            err=np.max(np.abs(zn-z)/zn); z=zn
            if err<1e-12: break
        Z=np.concatenate([[0],np.cumsum(z)]); ZJ=Z[I1]-Z[I0]
        ma=[(b[3]['m'],b[4]['m'],b[3]['nu'],b[4]['nu']) for b in boxes]+[(a['m'],a['m'],a['nu'],a['nu']) for a in hubs]+[(1,1,1,1)]
        ma=np.array(ma,float)
        cont=np.array([2*b[5] for b in boxes]+[ell[id(a)] for a in hubs]+[U],float)
        kap=cont/ZJ
        def cover(c):
            d=np.bincount(I0,weights=c,minlength=S+1)-np.bincount(I1,weights=c,minlength=S+1); return np.cumsum(d)[:S]
        sm=cover(kap*(ma[:,2]+ma[:,3])/2); E=cover(kap*(ma[:,2]-ma[:,3])); Em=cover(kap*(ma[:,0]-ma[:,1]))
        B=1-sm; d=(sg+z*E/2)/B
        D=np.concatenate([[0],np.cumsum(d)]); P=(Z-D)/2; Q=(Z+D)/2
        change=0
        if mode=="row":
            used={id(a):0.0 for a in hubs}
            for j,b in enumerate(boxes):
                i0,i1,_,a,bb,x=b
                used[id(a)]+=kap[j]*(Q[i1]-Q[i0]); used[id(bb)]+=kap[j]*(P[i1]-P[i0])
            for a in hubs:
                new=a['c']-used[id(a)]; a['raw']=new/a['c']; new=max(new,0.0); change=max(change,abs(new-ell[id(a)])/a['c']); ell[id(a)]=.5*ell[id(a)]+.5*new
        newrho=d*Em/2; change=max(change,np.max(np.abs(newrho-rho))); rho=np.maximum(.5*rho+.5*newrho,-.5)
        if change<1e-10: break
    p=(z-d)/2; q=(z+d)/2
    info=dict(n=n,S=S,r=r,it=outer,resid=change,minpq=min(p.min(),q.min()),zmax=z.max()/(n/S),E=np.abs(E).max(),Em=np.abs(Em).max(),
              D=np.abs(D).max(),ellmin=min(a.get("raw",1) for a in hubs) if mode=="row" else 1,
              sumz=Z[-1], eq1=np.max(np.abs(z-(1+z*cover(kap*(ma[:,0]+ma[:,1])/2)+d*Em/2))))
    return dict(seq=seq,hubs=hubs,boxes=boxes,restb=restb,ell=ell,kap=kap,z=z,Z=Z,P=P,Q=Q,p=p,q=q,side=side,n=n,S=S,U=U,mode=mode,info=info,I0=I0,I1=I1)

def hublaws(R):
    """per hub: list of (step, side, contacts) ; side 1 = high"""
    law={id(a):[] for a in R['hubs']}; z,p,q=R['z'],R['p'],R['q']
    def add(a,i0,i1,kap,sides,give):
        for sd in sides:
            f=(q if sd else p)[i0:i1]*kap
            law[id(a)].append((np.arange(i0,i1),sd,f,give))
    nb=len(R['boxes'])
    for j,(i0,i1,_,a,b,x) in enumerate(R['boxes']):
        add(a,i0,i1,R['kap'][j],[1],False); add(b,i0,i1,R['kap'][j],[0],False)
    for k,a in enumerate(R['hubs']):
        i0,i1,give=R['restb'][id(a)]; add(a,i0,i1,R['kap'][nb+k],[0,1],give)
    return law

def laws_equal(R,law):
    """max over thresholds of |#planned slots<y - #tags<y| over contacts not given up (root leaves included)"""
    n=R['n']; G=np.linspace(0,n,4001); sl=np.zeros_like(G); tg=np.zeros_like(G); P,Q,Z=R['P'],R['Q'],R['Z']
    def spread(acc,lo,hi,mass):
        lo,hi=np.minimum(lo,hi),np.maximum(lo,hi)
        for l,h,m in zip(lo,hi,mass):
            acc+=m*np.clip((G-l)/max(h-l,1e-12),0,1)
    def hubc(s,low,segs):
        num=P[s] if low else Q[s]
        for steps,sd,mass,give in segs:
            if give: continue
            spread(tg,Z[steps],Z[steps+1],mass)
            hubhigh=not low
            if sd!=hubhigh:   # low-high edge: slot = p+q
                X=Q if sd else P
                spread(sl,num+X[steps],num+X[steps+1],mass)
            else:
                X=Q if sd else P
                spread(sl,n-(X[steps+1]-num),n-(X[steps]-num),mass)
    for a in R['hubs']: hubc(a['s'],a['low'],law[id(a)])
    if R['U']:
        kap=R['kap'][-1]; st=np.arange(1,R['S'])
        hubc(1,True,[(st,0,kap*R['p'][1:],False),(st,1,kap*R['q'][1:],False)])   # planned as if root's number were P(1)
    return np.max(np.abs(sl-tg)), tg[-1]

def realise(R,law,rng,at_hub=False):
    """number a real tree; returns its error max |#(len>t)-(n-1-t)|"""
    n=R['n']; Z=R['Z']; ev=[]; side=R['side']; node=0; spine=[]
    for i in range(R['S']): ev.append((Z[i],0,len(spine),'sp',i)); spine.append(None)
    for h,a in enumerate(R['hubs']):
        segs=law[id(a)]; c=a['c']
        if at_hub:
            for j in range(c): ev.append((Z[a['s']]+.5,1,j,'br',(a,0 if not a['low'] else 1)))
            continue
        for sd in (0,1):   # stratified quantiles of the plan
            times=[];mass=[]
            for steps,s,m,give in segs:
                if s==sd: times+=list(steps); mass+=list(m)
            if not times: continue
            o=np.argsort(times,kind='stable'); times=np.array(times)[o]; mass=np.maximum(np.array(mass)[o],0); tot=mass.sum()
            a.setdefault('q',{})[sd]=(times,mass,tot)
        t1=a['q'].get(1,(None,None,0))[2]; t0=a['q'].get(0,(None,None,0))[2]
        n1=int(math.floor(c*t1/(t0+t1)+rng.random())); 
        for sd,k in ((1,n1),(0,c-n1)):
            if k==0: continue
            times,mass,tot=a['q'][sd]; cm=np.concatenate([[0],np.cumsum(mass)])
            us=(np.arange(k)+rng.random())*tot/k
            idx=np.clip(np.searchsorted(cm,us,side='right')-1,0,len(times)-1)
            for u,i in zip(us,idx):
                st=times[i]; y=Z[st]+(u-cm[i])/max(mass[i],1e-12)*R['z'][st]
                ev.append((y,1,int(rng.integers(1<<30)),'br',(a,sd)))
        a.pop('q',None)
    if R['U']:
        P,Q=R['P'],R['Q']
        for j in range(R['U']):
            y=Z[1]+(j+.5)*(n-Z[1])/R['U']; ev.append((y,1,j,'br',(None,int(rng.integers(2)))))
    ev.sort(key=lambda e:e[:3])
    low=0;high=0
    def put(sd):
        nonlocal low,high
        if sd: high+=1; return n-high
        low+=1; return low-1
    num=[None]*R['S']; br=[]
    for e in ev:
        if e[3]=='sp': num[e[4]]=put(side[e[4]])
        else:
            a,sd=e[4]; k=a['m'] if a else 1
            c=put(sd); leaves=[put(1-sd) for _ in range(k-1)]; br.append((a,c,leaves))
    assert low+high==n
    lens=[]
    base=1
    for h,s in R['seq']:
        L=(R['S']-1)//len(R['seq'])
        lens.append(abs(num[0]-num[base]))
        lens+=[abs(num[base+j]-num[base+j+1]) for j in range(L-1)]; base+=L
    for a,c,leaves in br:
        lens.append(abs(c-num[a['s'] if a else 0])); lens+=[abs(c-l) for l in leaves]
    assert len(lens)==n-1
    hist=np.bincount(lens,minlength=n+1)
    longer=np.concatenate([np.cumsum(hist[::-1])[::-1][1:],[0]])[:n]
    return int(np.max(np.abs(longer-(n-1-np.arange(n)))))

if __name__=="__main__":
    print("Lemma 5: min v_m(1+r)/beta, min v/v_m, max v/((1+r)v_m), min V' over (r,w) with w,rw<=1/8")
    a=[9,0,9,9]
    for r in (0,.1,1,3,10,100,1000):
        for w in (.125,.05,.01,.001,.0001):
            if r*w>.125: continue
            t,Y=lemma5(r,w,20000); v=1+r*(1-t/w)+r*Y
            I=1+2*np.sum((v[1:]+v[:-1]-2)/2*np.diff(t))
            a=[min(a[0],(1+r)/(1+r+r*Y[0])),max(a[1],v.max()/(1+r)),min(a[2],v.min()),min(a[3],1/I)]
    print("  v_m(1+r)/beta>=%.3f  v/((1+r)v_m)<=%.3f  v/v_m>=%.3f  V'>=%.3f"%tuple(a))
    for N,L,U in ((60,12,0),(60,12,300),(200,14,0),(500,16,2000),(1500,16,0)):
        for order in ("even","sorted"):
            seq=build(N,L,order,7,U)
            R=solve(seq,L,U,"row"); law=hublaws(R); I=R['info']
            used=max(abs(sum(m.sum() for _,_,m,_ in law[id(a)])-a['c']) for a in R['hubs'])
            dl,tot=laws_equal(R,law) if N<=500 else (float('nan'),0)
            rng=np.random.default_rng(1)
            e_row=realise(R,law,rng)
            F=solve(seq,L,U,"solo"); e_solo=realise(F,hublaws(F),rng); e_hub=realise(R,law,rng,at_hub=True)
            n=R['n']
            print(f"N={N:5d} L={L} U={U} {order:6s} n={n:7d} sqrt={n**.5:5.0f} | resid {I['resid']:.0e} eq1 {I['eq1']:.0e} used-up err {used:.0e} "
                  f"min p,q {I['minpq']:.2f} zmax/(n/S) {I['zmax']:.2f} ellmin/c {I['ellmin']:+.3f} |k(m-m)| {I['Em']:.3f} |D| {I['D']:.0f} "
                  f"| slot-tag law gap {dl:.2e} (of {tot:.0f}) | real error: row {e_row}, solo(steady) {e_solo}, at hub {e_hub}",flush=True)
