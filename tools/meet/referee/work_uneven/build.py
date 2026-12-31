# referee A: UNEVEN sections 3-5 written from the text, end to end (greedy order/signs, random drafts).
import numpy as np, math, sys

def order_signs(U, M):
    m=len(U); mu=U.mean(0); r=U.shape[1]
    feat=np.hstack([U-mu,(np.einsum('ij,ik->ijk',U,U)-np.eye(r)).reshape(m,-1)])
    left=np.ones(m,bool); acc=np.zeros(feat.shape[1]); order=[]
    n2=(feat**2).sum(1)
    for _ in range(m):
        c=2*feat@acc+n2; c[~left]=np.inf; i=int(c.argmin()); order.append(i); left[i]=False; acc+=feat[i]
    G=[order[:M]]; rest=order[M:]; Q=len(rest)//(4*M)
    sf=np.hstack([U,np.einsum('ij,ik->ijk',U,U).reshape(m,-1)]); acc=np.zeros(sf.shape[1])
    for q in range(Q):
        plus=[]; minus=[]
        for i in rest[4*M*q:4*M*(q+1)]:
            if acc@sf[i]<=0: plus.append(i); acc+=sf[i]
            else: minus.append(i); acc-=sf[i]
        G+= [minus,plus]            # G_{2j-1}, G_{2j}
    return G, rest[4*M*Q:]

def fill(S, P, Qs, W):
    P=np.array(P); Qs=np.array(Qs); W=np.array(W,float)
    z=np.ones(S)*(1+W.sum()/S)
    def F(z):
        C=np.r_[0,np.cumsum(z)]; return (W*np.log(C[Qs]-C[P])).sum()+np.log(z).sum()-z.sum()
    for it in range(200):
        C=np.r_[0,np.cumsum(z)]; Z=C[Qs]-C[P]
        D=np.zeros(S+1); np.add.at(D,P,W/Z); np.add.at(D,Qs,-W/Z); grad=1/z+np.cumsum(D)[:S]-1
        if np.abs(grad*z).max()<1e-7: break
        H=np.zeros((S+1,S+1)); a=W/Z**2
        for (i,j,s) in ((P,P,1),(P,Qs,-1),(Qs,P,-1),(Qs,Qs,1)): np.add.at(H,(i,j),s*a)
        H=H.cumsum(0).cumsum(1)[:S,:S]; H[np.diag_indices(S)]+=1/z**2
        step=np.linalg.solve(H,grad); t=1.0; neg=step<0
        if neg.any(): t=min(1,0.95*(z[neg]/-step[neg]).min())
        f0=F(z)
        while t>1e-12 and F(z+t*step)<f0-1e-12*abs(f0): t/=2
        z=z+t*step
    return z, np.abs(grad*z).max()

def match(low, high, lam, shift, S):
    """low/high: list of (u0,u1,pos) tiling [0,lam_end]. returns boxes (p,q,c,kind,endlow)"""
    lm=min(lam); out=[]
    hp=[]                                   # high pieces pulled back to low coordinate u=v-shift mod lm
    for v0,v1,p in high:
        v1=min(v1,lm)
        if v1<=v0+1e-9: continue
        a=(v0-shift)%lm; L=v1-v0
        while L>1e-9:
            step=min(L,lm-a); hp.append((a,a+step,p)); L-=step; a=0.0
    hp.sort(); j=0
    for u0,u1,p in low:
        u1c=min(u1,lm)
        while j<len(hp) and hp[j][1]<=u0+1e-9: j+=1
        k=j
        while k<len(hp) and hp[k][0]<u1c-1e-9:
            c=min(u1c,hp[k][1])-max(u0,hp[k][0])
            if c>1e-9: out.append((p,hp[k][2],c))
            k+=1
    lone=[]
    for e,line in enumerate((low,high)):
        for u0,u1,p in line:
            c=u1-max(u0,lm)
            if c>1e-9: lone.append((e,p,c))
    return out,lone

def build(hubs, M, L0, shift_on=True, border_on=True, ordered=True, halfshare=False, filling=True, seed=0):
    rng=np.random.default_rng(seed); H=len(hubs); n=1+H+sum(len(h)+sum(h) for h in hubs)
    cls=lambda w: w.bit_length()
    ks=sorted({cls(w) for h in hubs for w in h}); d=1+2*len(ks)
    V=np.zeros((H,d)); V[:,0]=1
    for i,h in enumerate(hubs):
        for w in h:
            c=ks.index(cls(w)); V[i,1+2*c]+=1; V[i,2+2*c]+=w
    V=V[:,[j for j in range(d) if np.any(V[:,j])]]
    mass=np.array([1+len(h)+sum(h) for h in hubs])
    # families
    fams=[]; avail=list(range(H))
    while len(avail)>=16*M:
        S=list(avail); N=len(S)
        while True:
            A=V[S]; U=np.linalg.svd(A,full_matrices=False); r=(U[1]>U[1][0]*1e-9).sum(); lev=(U[0][:,:r]**2).sum(1)
            i=int(lev.argmax())
            if lev[i]<=L0/N or len(S)<=N//2: break
            S.pop(i)
        if len(S)<8*M: break
        fams.append(S); avail=[i for i in avail if i not in set(S)]
    Wh=list(avail); info={'theta':[1,0],'identity':0,'dev5':0,'zero':0,'res':0,'leafsum':0}
    plans=[]
    for S in fams:
        A=V[S]; U0,s,Vt=np.linalg.svd(A,full_matrices=False); r=(s>s[0]*1e-9).sum(); U=U0[:,:r]*math.sqrt(len(S))
        if ordered: G,rest=order_signs(U,M)
        else:
            o=list(np.argsort(mass[S])); Q=(len(o)-M)//(4*M); G=[o[:M]]
            for q in range(Q): c=o[M+4*M*q:M+4*M*(q+1)]; G+=[c[:2*M],c[2*M:]]
            rest=o[M+4*M*Q:]
        Wh+= [S[i] for i in rest]
        x=[]; theta=[]
        for b,g in enumerate(G):
            tot=A[g].sum(0)
            if b==0: th=np.ones(len(g))
            else:
                xb=tot-x[-1]; rhs=(xb@Vt[:r].T)/s[:r]*math.sqrt(len(S)) - U[g].sum(0)/2
                Gm=U[g].T@U[g]; eta=U[g]@np.linalg.solve(Gm,rhs); th=0.5+eta
                if halfshare: th=np.full(len(g),.5)
                info['theta']=[min(info['theta'][0],th.min()),max(info['theta'][1],th.max())]
            xb=(th[:,None]*A[g]).sum(0)
            if b and not halfshare: info['identity']=max(info['identity'],np.abs(((1-th)[:,None]*A[g]).sum(0)-x[-1]).max())
            x.append(xb); theta.append(th)
        plans.append(([[S[i] for i in g] for g in G],theta))
    U_n=1; shift=U_n+len(Wh); np_=n-shift
    nodes=[]        # (time, end, key)
    edges=[]; hubkey={}
    for i in Wh: hubkey[i]=('h',i)
    kidT={}; kidE={}; leafpieces={}
    def run_stretch(cls_k, ids, lines, lam, t0, t1, borders):
        # ids[e]: list of (kid,u0,u1) in line order clipped to the stretch; borders[e]=(kid at 0, kid at S)
        inter=[]
        for e in (0,1):
            for kid,u0,u1 in ids[e]:
                if kid not in borders[e]: inter.append((u0,e,kid))
        inter.sort(); S=len(inter)+1; pos={kid:j+1 for j,(u0,e,kid) in enumerate(inter)}
        lp=[[],[]]; own=[{}, {}]
        for e in (0,1):
            for kid,u0,u1 in ids[e]:
                p=0 if kid==borders[e][0] else S if kid==borders[e][1] else pos[kid]
                lp[e].append((u0,u1,p)); own[e][p]=kid
        sh=(2**cls_k) if shift_on else 0
        if min(lam)>1e-9: shared,lone=match(lp[0],lp[1],lam,sh,S)
        else: shared,lone=[],[(e,p,u1-u0) for e in (0,1) for u0,u1,p in lp[e]]
        P=[];Q=[];Wt=[]
        for p,q,c in shared:
            if p==q: info['zero']+=1; continue
            P.append(min(p,q));Q.append(max(p,q));Wt.append(2*c)
        for e,p,c in lone:
            if p>=S: info['zero']+=1; continue
            P.append(p);Q.append(S);Wt.append(c)
        if filling and P: z,res=fill(S,P,Q,Wt); info['res']=max(info['res'],res)
        else: z=np.ones(S)*1.0
        C=np.r_[0,np.cumsum(z)]; tm=t0+(t1-t0)*C/C[-1]
        for u0,e,kid in inter: kidT[kid]=tm[pos[kid]]
        for p,q,c in shared:
            if p==q: continue
            a,b=sorted((tm[p],tm[q]))
            leafpieces.setdefault(own[0][p],[]).append((a,b,c,1))     # low kid's leaves go high
            leafpieces.setdefault(own[1][q],[]).append((a,b,c,0))
        for e,p,c in lone:
            leafpieces.setdefault(own[e][p],[]).append((tm[p],t1,c/2,0))
            leafpieces.setdefault(own[e][p],[]).append((tm[p],t1,c/2,1))
    def families():
        for G,theta in plans:
            yield G,theta
    for fi,(G,theta) in enumerate(list(families())+[(None,None)]):
        if G is None:
            members=Wh; x=None
            if not Wh: break
            tau=[0.0,float(np_)]; B=0
        else:
            B=len(G)-1
            xm=[sum(t*mass[i] for i,t in zip(g,th)) for g,th in zip(G,theta)]
            ml=sum(mass[i] for g in G for i in g); tau=[0.0]
            for b in range(B+1): tau.append(tau[-1]+(2 if b<B else 1)*xm[b]*np_/ml)
            if not halfshare: assert abs(tau[-1]-np_)<1e-6*n, (tau[-1],np_)
            tau=[t*np_/tau[-1] for t in tau]
            for b,g in enumerate(G):
                for i in g: hubkey[i]=('h',i); nodes.append((tau[b],b%2,('h',i))); edges.append((('h',i),'root'))
            members=[i for g in G for i in g]
        for c in ks:
            kids=[]     # (t,end,kid,w,stretch)
            if G is None:
                lst=[(i,j) for i in members for j,w in enumerate(hubs[i]) if cls(w)==c]
                rng.shuffle(lst)
                for r,(i,j) in enumerate(lst):
                    t=np_*(r+rng.random())/len(lst); kids.append((t,int(rng.integers(2)) if False else r&1,('k',i,j),hubs[i][j],0)); edges.append((('k',i,j),('h',i)))
            else:
                bins={}
                for b,g in enumerate(G):
                    order=list(range(len(g))); rng.shuffle(order)
                    acc=rng.random(); ebit=0
                    for a in order:
                        i=g[a]; th=theta[b][a]
                        js=[j for j,w in enumerate(hubs[i]) if cls(w)==c]; rng.shuffle(js)
                        for j in js:
                            edges.append((('k',i,j),('h',i)))
                            acc+=th; fwd=acc>=1
                            if fwd: acc-=1
                            st=b if fwd else b-1
                            if st==B: ebit^=1; end=ebit
                            else: end=1-b%2
                            bins.setdefault((st,end),[]).append(('k',i,j))
                for (st,end),lst in bins.items():
                    rng.shuffle(lst)
                    for r,kid in enumerate(lst):
                        t=tau[st]+(tau[st+1]-tau[st])*(r+rng.random())/len(lst)
                        kids.append((t,end,kid,hubs[kid[1]][kid[2]],st))
            kids.sort()
            for t,e,kid,w,st in kids: kidT[kid]=t; kidE[kid]=e
            if c==0: continue
            line=[[],[]]; tot=[0,0]
            for t,e,kid,w,st in kids: line[e].append((kid,tot[e],tot[e]+w)); tot[e]+=w
            if G is None: Lam=[0.0]
            else:
                Lam=[0.0]
                for b in range(B):
                    Lam.append(Lam[-1]+sum(theta[b][a]*sum(w for w in hubs[i] if cls(w)==c) for a,i in enumerate(G[b])))
            nb=len(Lam)
            seg=[[[],[]] for _ in range(nb)]; bord=[[[None,None] for e in (0,1)] for _ in range(nb)]
            import bisect
            for e in (0,1):
                for kid,u0,u1 in line[e]:
                    b0=bisect.bisect_right(Lam,u0+1e-9)-1; b1=bisect.bisect_left(Lam,u1-1e-9)-1
                    if b1>b0:
                        assert b1==b0+1 or info.__setitem__('twoL',1), "two Lambda in one kid"
                        if border_on:
                            kidT[kid]=tau[b1]; bord[b0][e][1]=kid; bord[b1][e][0]=kid
                    for b in range(b0,b1+1):
                        a=max(u0,Lam[b]); z=min(u1,Lam[b+1]) if b+1<nb else u1
                        seg[b][e].append((kid,a-Lam[b],z-Lam[b]))
            for b in range(nb):
                if not seg[b][0] and not seg[b][1]: continue
                lam=[max([u1 for _,_,u1 in seg[b][e]],default=0.0) for e in (0,1)]
                bb=bord[b] if border_on else [[None,None],[None,None]]
                if G is None: run_stretch(c,seg[b],None,lam,0.0,float(np_),bb)
                else: run_stretch(c,seg[b],None,lam,tau[b],tau[b+1],bb)
            # statement (5): count of kids with T<y against plan, per end
            for e in (0,1):
                Ts=sorted(kidT[k] for k,_,_ in line[e])
                if not Ts: continue
                if G is None: xs=[0,len(kids)/2]
                else:
                    xs=[0]
                    for b in range(B+1):
                        f=sum(theta[b][a]*sum(1 for w in hubs[i] if cls(w)==c) for a,i in enumerate(G[b]))
                        xs.append(xs[-1]+(f if b<B else f/2))
                pl=np.interp(Ts,tau,xs)
                info['dev5']=max(info['dev5'],np.abs(pl-np.arange(len(Ts))).max())
    # class 0 kids and everything to nodes
    for kid,t in kidT.items(): nodes.append((t,kidE[kid],kid))
    for i,h in enumerate(hubs):
        for j,w in enumerate(h):
            if w==0: continue
            kid=('k',i,j); pcs=leafpieces.get(kid,[])
            s=sum(p[2] for p in pcs); info['leafsum']=max(info['leafsum'],abs(s-w))
            order=rng.permutation(len(pcs)); cum=np.cumsum([pcs[a][2] for a in order]); off=rng.random()
            for l in range(w):
                a,b,c,e=pcs[order[min(len(pcs)-1,int(np.searchsorted(cum,l+off)))]]
                nodes.append((a+(b-a)*rng.random(),e,('l',i,j,l))); edges.append((('l',i,j,l),kid))
    num={}; lo=0; hi=n-1
    num['root']=lo; lo+=1
    for i in Wh: num[('h',i)]=lo; lo+=1; edges.append((('h',i),'root'))
    nodes.sort(key=lambda q:q[0])
    for t,e,key in nodes:
        if e==0: num[key]=lo; lo+=1
        else: num[key]=hi; hi-=1
    assert len(num)==n and lo==hi+1 and len(edges)==n-1, (len(num),n,len(edges))
    ln=np.sort([abs(num[a]-num[b]) for a,b in edges]); err=np.abs(ln-np.arange(1,n)).max()
    info.update(n=n,err=int(err),fams=[len(f) for f in fams],W=len(Wh),groups=[len(p[0]) for p in plans])
    return info
