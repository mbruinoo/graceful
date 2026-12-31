"""Referee C on notes/proofs/below_half_B_31dec.md: the construction, written from the page alone.
build(par, ...) cuts, orders, solves the plan (sections 4-7), rounds it simply (NOT Lemma 5), numbers the tree, and
compares each step with what the page promises when measured quantities stand in for the constants."""
import numpy as np, sys, math
EPS=1e-9
GOLD=(5**.5-1)/2

# ---------- Lemmas 3 and 4 as algorithms
def order_lemma(V):
    """Lemma 3. rows sum to 0, |entries|<=1. returns an order."""
    N,d=V.shape; idx=list(range(N)); a=np.full(N,max(N-d,0)/N); tail=[]
    while len(idx)>d:
        k=len(idx); t=k-1-d
        b=a[idx]*(t/(k-d)); A=np.vstack([V[idx].T,np.ones(k)])
        while True:                       # walk to a vertex
            fr=np.where((b>EPS)&(b<1-EPS))[0]
            if len(fr)<=d+1: break
            fr=fr[:d+2]
            u=np.linalg.svd(A[:,fr])[2][-1]
            with np.errstate(divide='ignore',invalid='ignore'):
                st=np.where(u>1e-14,(1-b[fr])/u,np.where(u<-1e-14,-b[fr]/u,np.inf))
            j=np.argmin(st); b[fr]+=st[j]*u; b[fr[j]]=round(b[fr[j]])
        b=np.clip(b,0,1); j=int(np.argmin(b))
        assert b[j]<1e-6,("no zero coordinate",b[j])
        for q,i in enumerate(idx): a[i]=b[q]
        tail.append(idx.pop(j))
    return idx+tail[::-1]
def sign_lemma(V):
    """Lemma 4. signs with partial sums <=2d."""
    N,d=V.shape; x=np.zeros(N); free=[]
    for k in range(N):
        free.append(k)
        if len(free)==d+1:
            u=np.linalg.svd(V[free].T)[2][-1]
            with np.errstate(divide='ignore'):
                st=np.where(u>1e-14,(1-x[free])/u,np.where(u<-1e-14,(-1-x[free])/u,np.inf))
            j=np.argmin(st); x[free]+=st[j]*u; x[free[j]]=np.sign(x[free[j]]); free.pop(j)
    for f in free: x[f]=1 if x[f]>=0 else -1
    return x

# ---------- section 6
class Row:
    def __init__(s,r,w,M=4000):
        t=np.linspace(0,w,M+1); dt=w/M; Y=np.zeros(M+1)
        f=lambda t,y:2*(.5+r*(1-t/w)+r*y)/(1-2*t)      # -Y'
        for i in range(M,0,-1):
            a,y=t[i],Y[i]; k1=f(a,y);k2=f(a-dt/2,y+dt/2*k1);k3=f(a-dt/2,y+dt/2*k2);k4=f(a-dt,y+dt*k3)
            Y[i-1]=y+dt/6*(k1+2*k2+2*k3+k4)
        v=1+r*(1-t/w)+r*Y                              # v/v_m on [0,w]
        c=np.concatenate([[0],np.cumsum((v[1:]+v[:-1])/2*dt)])
        tot=2*c[-1]+1-2*w
        s.w=w; s.vm=1/tot; s.Y0=Y[0]; s.vmin=1/tot; s.r=r
        s.T=np.concatenate([t,1-t[::-1]]); s.Vv=np.concatenate([c/tot,1-c[::-1]/tot])
        s.v0=v
    def V(s,t): return np.interp(t,s.T,s.Vv)
    def inv(s,v): return np.interp(v,s.Vv,s.T)
    def pairs(s,ea,eb):
        """pi(I_a x I_b) for low cut points ea, high cut points eb (0..1)."""
        w=s.w; out={}
        ta,tb=s.inv(ea),s.inv(eb)
        def run(lo,hi,fa,fb,brk,wt):
            b=np.unique(np.clip(np.concatenate([[lo,hi]]+brk),lo,hi)); m=(b[1:]+b[:-1])/2; W=wt(b)
            ia=np.clip(np.searchsorted(ta,fa(m),'right')-1,0,len(ta)-2); ib=np.clip(np.searchsorted(tb,fb(m),'right')-1,0,len(tb)-2)
            for p,q,x in zip(ia,ib,W):
                if x>0: out[(p,q)]=out.get((p,q),0)+x
        half=lambda b:s.vm/2*np.diff(b)
        end=lambda b:np.maximum(np.diff(s.V(b))-s.vm/2*np.diff(b),0)
        run(0,1-w,lambda t:t,lambda t:t+w,[ta,tb-w],half)
        run(0,1-w,lambda t:t+w,lambda t:t,[ta-w,tb],half)
        run(0,w,lambda t:t,lambda t:1-t,[ta,1-tb],end)
        run(0,w,lambda t:1-t,lambda t:t,[1-ta,tb],end)
        return out

# ---------- Lemma 2: the maximum, by damped Newton
def fill(S,lo,hi,W,g,z=None):
    lo=np.asarray(lo,int);hi=np.asarray(hi,int);W=np.asarray(W,float)
    z=np.array(g,float)*(1+W.sum()/g.sum()) if z is None else z.copy()
    def F(z):
        c=np.concatenate([[0],np.cumsum(z)]); return (W*np.log(c[hi]-c[lo])).sum()+(g*np.log(z)).sum()-z.sum()
    f=F(z)
    for it in range(200):
        c=np.concatenate([[0],np.cumsum(z)]); Z=c[hi]-c[lo]
        r=np.zeros(S+1); np.add.at(r,lo,W/Z); np.add.at(r,hi,-W/Z); r=np.cumsum(r)[:S]
        G=z*(g/z+r-1)                         # gradient in log z
        if np.abs(G).max()<1e-10*(1+z.max()): break
        H=np.zeros((S+1,S+1)); q=W/Z**2
        np.add.at(H,(lo,lo),q);np.add.at(H,(hi,hi),q);np.add.at(H,(lo,hi),-q);np.add.at(H,(hi,lo),-q)
        H=np.cumsum(np.cumsum(H,0),1)[:S,:S]
        A=H*z[:,None]*z[None,:]; A[np.diag_indices(S)]+=g   # minus Hessian in z, scaled (positive definite)
        s=np.linalg.solve(A,G); a=min(1,.7/max(1e-300,np.abs(s).max()))
        while True:
            z2=z*(1+a*s); f2=F(z2)
            if f2>=f-1e-9*abs(f) or a<1e-9: break
            a/=2
        z,f=z2,f2
    return z,r,np.abs(G).max()

def build(par,X,h,eta=0.0,w=None,theta=.12,rich=1.0,mode='row',same_end=False,evenrow=True,seed=0):
    """par[v]<v, par[0]=-1. mode 'solo': Theorem 2 (every piece solo). mode 'row': sections 5-9."""
    n=len(par); ch=[[] for _ in range(n)]
    for v in range(1,n): ch[par[v]].append(v)
    # cut
    rem=np.ones(n,int); inU=np.zeros(n,bool); sz=np.zeros(n,int)
    for v in range(n-1,-1,-1):
        s=1+sum(sz[c] for c in ch[v]);
        if s>X: inU[v]=True; s=0
        sz[v]=s
    U=[v for v in range(n) if inU[v]]
    top=np.arange(n); csz=np.zeros(n,int)
    for v in range(1,n):
        if not inU[v] and not inU[par[v]]: top[v]=top[par[v]]
    for v in range(n):
        if not inU[v]: csz[top[v]]+=1
    sub=np.zeros(n,int)
    for v in range(n-1,-1,-1):
        if not inU[v]: sub[v]=1+sum(sub[c] for c in ch[v] if not inU[c])
    def nodes(b):                      # branch, contact first
        o=[b]
        for x in o: o+= [c for c in ch[x] if not inU[c]]
        return o
    depth=np.zeros(n,int)
    for v in range(1,n): depth[v]=depth[par[v]]+1
    def stat(b):
        o=nodes(b); e=sum(1 if (depth[x]-depth[b])%2==0 else -1 for x in o); return len(o),e
    # pieces
    tops=[v for v in range(n) if not inU[v] and top[v]==v]
    pieces=[]; Ubr=[]; orphan=None
    for t in tops:
        if csz[t]<h:
            if par[t]<0: orphan=t
            else: Ubr.append((par[t],t))
        else: pieces.append(t)
    P=[]
    for t in pieces:
        br=[]
        st=[t]; sp=[]
        while st:                     # depth first, parents first
            v=st.pop(); sp.append(v)
            for c in ch[v]:
                if inU[c]: continue
                if sub[c]>=h: st.append(c)
                else: br.append((v,c))
        k=math.ceil(eta*len(br)-1e-12); loc={}
        br.sort(key=lambda x:-sub[x[1]])
        for v,c in br[:k]: loc.setdefault(v,[]).append(c)
        li={}
        for v,c in br[k:]: li.setdefault(v,[]).append(c)
        steps=[]
        for v in sp:
            steps.append(v)
            for c in loc.get(v,[]): steps+=nodes(c)
        P.append(dict(top=t,steps=steps,li=li,nl=k,C=sum(map(len,li.values())),L=sum(sub[c] for v in li for c in li[v])))
    # rich pieces
    A=[];B=list(range(len(P))); bare=False
    if mode=='solo': A,B=B,[]
    else:
        while B:
            C=sum(P[i]['C'] for i in B)
            m=max(B,key=lambda i:P[i]['C'])
            if C==0 or P[m]['C']<=rich*C: break
            A.append(m);B.remove(m)
    par2=lambda v,t:(depth[v]-depth[t])%2      # 0 = colour of the top
    info=dict(n=n,U=len(U),rich=len(A),row=len(B))
    flip={i:1 for i in range(len(P))}          # +1: top node high
    if B and evenrow:
        def feat(i):
            p=P[i];t=p['top'];q=np.zeros(5);q[0]=1
            q[1]=sum(1 if par2(v,t)==0 else -1 for v in p['steps'])
            for v in p['li']:
                s=-1 if par2(v,t)==0 else 1     # low hub +, when top is high
                for c in p['li'][v]:
                    m,e=stat(c); q[2]+=s;q[3]+=s*m;q[4]+=s*e
            return q
        M=np.array([[len(P[i]['steps']),P[i]['L'],P[i]['C']] for i in B],float); M/=np.maximum(M.max(0),1); M-=M.mean(0)
        o=order_lemma(M); info['lemma3']=np.abs(np.cumsum(M[o],0)).max(); B=[B[j] for j in o]
        f=np.array([feat(i) for i in B]); f/=np.maximum(np.abs(f).max(0),1)
        s=sign_lemma(f); info['lemma4']=np.abs(np.cumsum(f*s[:,None],0)).max()
        for i,x in zip(B,s): flip[i]=int(x)
    # steps
    node=list(U); end=[-1]*len(U); isrow=[]
    hubs=[]                                    # (step, end(+1 high), [branches], kind)
    first={}
    for grp,kind in ((A,'solo'),(B,'row')):
        for i in grp:
            p=P[i]; first[i]=len(node); base=len(node)
            for j,v in enumerate(p['steps']):
                e=flip[i] if par2(v,p['top'])==0 else -flip[i]
                node.append(v); end.append(e)
                if v in p['li']: hubs.append((base+j,e,p['li'][v],kind,v))
    S=len(node); nU=len(U); info['steps']=S
    startU=nU
    if startU>=S: startU=S-1; info['degenerate']=1      # star: no step after U (hole in section 4), box moved to the last node of U
    byU={}
    for u,c in Ubr: byU.setdefault(u,[]).append(c)
    if orphan is not None:
        byU.setdefault(U[0] if U else None,[]).append(orphan)
    for u in byU: hubs.append((startU,-1,byU[u],'U',u))
    c=np.array([len(x[2]) for x in hubs],float); st=[[stat(b) for b in x[2]] for x in hubs]
    m=np.array([np.mean([q[0] for q in x]) for x in st]); nu=np.array([np.mean([q[1] for q in x]) for x in st])
    end=np.array(end); H=len(hubs); pos=np.array([x[0] for x in hubs],int); he=np.array([x[1] for x in hubs])
    kind=np.array([x[3] for x in hubs])
    Rk=np.where(kind=='row')[0]; low=[a for a in Rk if he[a]<0]; high=[a for a in Rk if he[a]>0]
    r0=first[B[0]] if B else S
    x=[];pa=[];pb=[]
    if len(low) and len(high):
        Sr=S-r0; r=(c[Rk]*m[Rk]).sum()/Sr; R=Row(r,w); info['r']=r
        Cl,Ch=c[low].sum(),c[high].sum()
        el=np.concatenate([[0],np.cumsum(c[low])/Cl]);eh=np.concatenate([[0],np.cumsum(c[high])/Ch]); el[-1]=eh[-1]=1
        for (p,q),val in R.pairs(el,eh).items():
            if pos[low[p]]==pos[high[q]]: continue
            pa.append(low[p]);pb.append(high[q]);x.append((1-2*theta)*min(Cl,Ch)*val)
        info['C_low/C_high']=Cl/Ch; info['pairboxes']=len(x)
    else: theta=.5; R=None                    # no pair boxes: everything solo
    pa=np.array(pa,int);pb=np.array(pb,int);x=np.array(x,float);nb=len(x)
    lo=np.minimum(pos[pa],pos[pb]);hi=np.maximum(pos[pa],pos[pb])
    Xs=int(min(max(len(P[i]['steps']) for i in B),max(1,(S-r0)//4))) if B else 1
    slo=pos.copy(); lastX=np.zeros(H,bool)
    if nb:
        for a in Rk:
            if pos[a]>=S-Xs: slo[a]=S-Xs; lastX[a]=True
    shi=np.full(H,S)
    ell=np.where(kind=='row',2*theta*c,c) if nb else c.copy()
    g=np.ones(S); rho=np.zeros(S); z=None
    BL=np.concatenate([lo,slo]);BH=np.concatenate([hi,shi]); ma,mb=m[pa],m[pb];na,nbn=nu[pa],nu[pb]
    def spread(l,h_,v):
        q=np.zeros(S+1);np.add.at(q,l,v);np.add.at(q,h_,-v);return np.cumsum(q)[:S]
    res=0;its=0
    for its in range(1,60):
        g=1+rho; W=np.concatenate([x*(ma+mb),ell*m])
        z,rate,gr=fill(S,BL,BH,W,g,z)
        y=np.concatenate([[0],np.cumsum(z)]);Z=y[hi]-y[lo];kap=2*x/Z;ks=ell/(y[S]-y[slo])
        Bi=1-spread(lo,hi,kap*(na+nbn)/2)-spread(slo,shi,ks*nu)
        dm=spread(lo,hi,kap*(ma-mb));dn=spread(lo,hi,kap*(na-nbn))
        d=(end+z*dn/2)/Bi
        D=np.concatenate([[0],np.cumsum(d)]);Q=(y+D)/2;Pp=(y-D)/2
        used=np.zeros(H);np.add.at(used,pa,kap*(Q[hi]-Q[lo]));np.add.at(used,pb,kap*(Pp[hi]-Pp[lo]))
        el2=np.where(kind=='row',c-used,c) if nb else ell
        rho2=d*dm/2
        res=max(np.abs(el2-ell).max() if H else 0,np.abs(rho2-rho).max())
        ell,rho=el2,rho2
        info['maxDD']=np.abs((D[hi]-D[lo])/Z).max() if nb else 0
        if H and (ell.min()<0 or rho.min()<=-1): info['noplan']='rest %.3g rho %.3g'%(ell.min(),rho.min()); return info
        if res<1e-9: break
    q=np.diff(Q);p=np.diff(Pp)
    info.update(its=its,resid=res,sumz_minus_n=y[S]-n,minpq=min(q.min(),p.min()),maxz=z.max(),R=n/max(1,S-r0),
        D=np.abs(D).max(),max_dm=np.abs(dm).max(),max_dn=np.abs(dn).max(),
        rest=(float((ell[Rk]/c[Rk]).min()),float((ell[Rk]/c[Rk]).max())) if nb else None)
    # laws of each hub's contacts: mass per step to the high end and to the low end
    mh=np.zeros((H,S));ml=np.zeros((H,S))
    for j in range(nb):
        s_=slice(lo[j],hi[j]); mh[pa[j],s_]+=kap[j]*q[s_]; ml[pb[j],s_]+=kap[j]*p[s_]
    given=lastX
    gh=np.zeros_like(mh);gl=np.zeros_like(ml)
    for a in range(H):
        s_=slice(slo[a],S)
        (gh if given[a] else mh)[a,s_]+=ks[a]*q[s_]; (gl if given[a] else ml)[a,s_]+=ks[a]*p[s_]
    num=np.where(he<0,Pp[pos],Q[pos])           # planned number at its own end
    if nU: num[kind=='U']=y[startU]
    if same_end: num[Rk]=np.where(he[Rk]>0,Pp[pos[Rk]],num[Rk])   # control: wrong end's count used
    # planned slot law versus planned tag law
    Ks=np.linspace(0,n,2*n+1)
    def cum(seg):                                # segments (from,to,mass)
        a,b,v=map(np.concatenate,zip(*seg)); f,t=np.minimum(a,b),np.maximum(a,b); k=v>0; f,t,v=f[k],t[k],v[k]
        de=v/np.maximum(t-f,1e-12); pts=np.concatenate([f,np.maximum(t,f+1e-12)]);dl=np.concatenate([de,-de]);o=np.argsort(pts,kind='stable')
        pts,dl=pts[o],dl[o];sl=np.cumsum(dl);cv=np.concatenate([[0],np.cumsum(sl[:-1]*np.diff(pts))])
        C=np.interp(Ks,pts,cv,left=0); return C,2*np.diff(C).max()
    if H:
        sg=[];tg=[]
        for a in range(H):
            if he[a]<0: sH=(num[a]+Q[:-1],num[a]+Q[1:]); sL=(n-Pp[:-1]+num[a],n-Pp[1:]+num[a])
            else:       sL=(num[a]+Pp[:-1],num[a]+Pp[1:]); sH=(n-Q[:-1]+num[a],n-Q[1:]+num[a])
            sg+=[(sH[0],sH[1],mh[a]),(sL[0],sL[1],ml[a])]; tg.append((y[:-1],y[1:],mh[a]+ml[a]))
        cs,dens=cum(sg);ct,_=cum(tg); info['lawgap']=np.abs(cs-ct).max(); info['density']=dens
    # simple rounding: strata of each hub's law, golden-ratio offsets
    ev=[]; off=seed*.317
    for a in range(H):
        H1,L1=mh[a]+gh[a],ml[a]+gl[a]; cu=np.concatenate([[0],np.cumsum(H1+L1)]); k=len(hubs[a][2]); off=(off+GOLD)%1
        for j in range(k):
            u=(j+off)/k*cu[-1]; i=min(max(np.searchsorted(cu,u,'right')-1,0),S-1)
            while H1[i]+L1[i]<=0: i-=1
            u=min(max(u-cu[i],0),H1[i]+L1[i])
            # alternate the order of the two ends inside a step
            if u<H1[i]: e,fr=1,u/H1[i]
            else: e,fr=-1,(u-H1[i])/max(L1[i],1e-300)
            fr=min(max(fr,0),1-1e-12)
            yy=y[i]+fr*z[i]; own=he[a]; pn=Q[i]+fr*q[i] if e>0 else Pp[i]+fr*p[i]
            ps=num[a]+pn if e!=own else n-pn+num[a]
            ev.append([i,yy,-1,e,a,ps])
    ev.sort(key=lambda t:(t[0],t[1]))
    left=[{} for x in hubs]; sd=dd=0.       # which branch of the hub goes where: keep nodes and colours near the mean
    memo={b:t for a in range(H) for b,t in zip(hubs[a][2],st[a])}
    for a in range(H):
        for b in hubs[a][2]: left[a].setdefault(memo[b],[]).append(b)
    for t in ev:
        a=t[4]; b=min(left[a],key=lambda b:(sd+b[0]-m[a])**2+(dd+t[3]*(b[1]-nu[a]))**2)
        sd+=b[0]-m[a]; dd+=t[3]*(b[1]-nu[a]); t[2]=left[a][b].pop()
        if not left[a][b]: del left[a][b]
    lab=np.full(n,-1);tim=np.full(n,-1);cL=cH=0;k=0;T=0
    def put(v,e):
        nonlocal cL,cH,T
        if e>0: lab[v]=n-1-cH;cH+=1
        else: lab[v]=cL;cL+=1
        tim[v]=T;T+=1
    dev=0;brmap={}
    for i in range(S):
        dev=max(dev,abs(T-y[i]),abs(cH-Q[i])); put(node[i],end[i])
        while k<len(ev) and ev[k][0]==i:
            _,yy,b,e,a,ps=ev[k];k+=1; brmap[b]=(yy,ps,a)
            for v in nodes(b): put(v,e if (depth[v]-depth[b])%2==0 else -e)
    assert T==n and sorted(lab)==list(range(n)),"not a numbering"
    v=np.arange(1,n);pr=np.array(par)[1:];L=np.abs(lab[v]-lab[pr]);slot=n-1-L;tag=tim[v]
    cnt=lambda s:np.concatenate([[0],np.cumsum(np.bincount(s,minlength=n))])[:n]
    allK=np.arange(n)
    err=np.abs(cnt(slot)-allK).max()
    # classes of edges
    cl=np.zeros(n,int)            # 0 = G, 1 given up, 2 contact, 3 U to row
    for u in U: cl[u]=1
    rowt={P[i]['top'] for i in B}
    for i in range(len(P)):
        t=P[i]['top']
        if par[t]>=0: cl[t]=3 if t in rowt else 1
    for b,(yy,ps,a) in brmap.items(): cl[b]=1 if given[a] or b==orphan else 2
    cl=cl[1:]
    G=cl==0; assert (tim[pr][G]<tag[G]).all()
    o=np.zeros(n+2,int);np.add.at(o,tim[pr][G]+1,1);np.add.at(o,tag[G]+1,-1);op=np.cumsum(o).max()
    gap=lambda M:np.abs(cnt(slot[M])-cnt(tag[M])).max() if M.any() else 0
    # every G edge: slot and tag separated only while open
    assert ((slot[G]>=tim[pr][G])&(slot[G]<=tag[G])).all(),"Lemma 1 fails"
    gu=int((cl==1).sum());g2=gap(cl==2);g3=gap(cl==3)
    assert err<=1+gu+op+g2+g3,"count fails"
    info.update(err=int(err),given=gu,open=int(op),contacts=int(g2),Urow=int(g3),bound=int(1+gu+op+g2+g3),
                distinct=len(set(L)),dev=dev,sqrt=err/math.sqrt(n))
    # Consequence of section 3 with measured rho
    M=[b for b in brmap if cl[b-1]==2]
    if M:
        ys=np.array([brmap[b][0] for b in M]);ps=np.array([brmap[b][1] for b in M]);ta=tim[M];sl=slot[np.array(M)-1]
        d1=np.abs(ta-ys).max();d2=np.abs(sl-ps).max()
        F=lambda s:np.searchsorted(np.sort(s),Ks,'left')
        r1=np.abs(F(ys)-ct).max();r2=np.abs(F(ps)-cs).max()
        b=r1+r2+info['density']*(d1+d2)+info['lawgap']+2
        info.update(rho_t=r1,rho_s=r2,shift_t=d1,shift_s=d2,contact_bound=b)
        assert g2<=b+1e-6,("consequence fails",g2,b)
    if B:                                   # (10)
        ts=np.array([tim[P[i]['top']] for i in B]);info['(10) pieces']=np.abs(np.arange(len(B))-len(B)*ts/n).max()
    return info
