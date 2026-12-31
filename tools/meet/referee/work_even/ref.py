"""Referee A's own program for src/blurred/EVEN_BRANCHES.md, written from the text.
python3 ref.py            all checks and controls
Rounding modes: proof (Beck-Fiala threshold = largest column l1 norm), tight (hold as many sums as possible),
coin (random choices). Every later inequality is checked with the MEASURED E, so it is not empty at small n."""
import os, sys, math, random, itertools
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[v]="1"
import numpy as np
EPS=1e-6

def structure(par,h,order="small"):
    n=len(par); size=[1]*n; ch=[[] for _ in range(n)]; dep=[0]*n
    for v in range(n-1,0,-1): size[par[v]]+=size[v]
    for v in range(1,n): ch[par[v]].append(v); dep[v]=dep[par[v]]+1
    spine=[]; d=0
    st=[0]
    while st:
        v=st.pop(); spine.append(v)
        hv=[c for c in ch[v] if size[c]>=h]; d=max(d,len(hv))
        st+=sorted(hv,key=lambda c:size[c],reverse=(order=="small"))   # stack: last pushed is visited first
    br=[]
    for i,v in enumerate(spine):
        for c in ch[v]:
            if size[c]<h:
                l=[c]
                for x in l: l+=ch[x]
                a=sum((dep[x]-dep[c])%2==0 for x in l)
                br.append((i,l,a,len(l)-a))
    return spine,br,dep,d

class Plan:
    def __init__(s,par,h,order="small",half=False):
        s.par=par; s.h=h; n=s.n=len(par)
        s.spine,s.br,s.dep,s.d=structure(par,h,order); S=s.S=len(s.spine)
        at=[[] for _ in range(S)]
        for b in s.br: at[b[0]].append(b)
        y=0.0; w=0.0; A=B=0.0; Y=[0.0]; P=[0.0]
        rest=sum(len(b[1]) for b in s.br)
        for i in range(S):
            for _,l,a,bb in at[i]:
                A+=a/(n-y); B+=bb/(n-y); rest-=len(l)
            rho=A+B; v=1-rho
            assert v*(n-y) >= S-i-EPS, ("fit",v*(n-y),S-i)
            assert abs((S-i)+rest+rho*(n-y)-(n-y))<1e-5
            sl=v if s.dep[s.spine[i]]%2==0 else 0.0     # convention (not in the text): unit [i,i+1] has v_i's colour
            sh=v-sl; den=sl+sh+2*B
            pi=(sl+B)/den if den>1e-12 else .5
            if half: pi=.5
            assert -EPS<=pi<=1+EPS
            if not half: assert abs(pi-(sl+pi*A+(1-pi)*B))<1e-9
            dy=(1/v) if i<S-1 else n-y
            if i==S-1: s.endw=w+v*dy
            y+=dy; w+=1; Y.append(y); P.append(P[-1]+pi*dy)
        assert abs(y-n)<1e-6 and abs(s.endw-S)<1e-6, (y,n,s.endw,S)
        s.lastrho=rho
        s.Y=np.array(Y); s.P=np.array(P)
        s.sv=[Y[b[0]] for b in s.br]
        for i in range(S): assert n-Y[i]>=1-EPS
        ell=[len(x) for x in at]; m=[sum(len(b[1]) for b in x) for x in at]
        assert sum(ell[i]/(n-Y[i]) for i in range(S)) <= sum(m[i]/(n-Y[i]) for i in range(S))+EPS <= 1+2*EPS
        col=np.array([s.dep[v]%2==0 for v in s.spine],float)
        s.cl=np.concatenate([[0],np.cumsum(col)])
    def Pf(s,y): return np.interp(y,s.Y,s.P)
    def Qf(s,y): return np.asarray(y)-s.Pf(y)
    def spinelow(s,y):
        w=np.interp(y,s.Y,np.arange(s.S+1.0))
        return float(np.interp(w,np.arange(s.S+1.0),s.cl))

def cls(b): return len(b[1]).bit_length()-1

def cum(pl,k,lo,hi,side,u):
    """(i),(ii),(iii),(iv) cumulative at u for branch k with tag law on [lo,hi], side None/'L'/'H'"""
    i,l,a,b=pl.br[k]; n=pl.n; si=pl.sv[k]; j=cls(pl.br[k]); z=2.0**(j+1)
    c=np.clip(u,lo,hi); P=pl.Pf; Q=pl.Qf
    mL=P(c)-P(lo); mH=(c-lo)-mL; tL=P(hi)-P(lo); tH=(hi-lo)-tL
    if side is None: fL=fH=1/(hi-lo)
    elif side=='L': fL,fH=1/tL,0
    else: fL,fH=0,1/tH
    tag=fL*mL+fH*mH
    low=(a*fL*mL+b*fH*mH)/z
    def interval(x0,x1): return np.minimum(np.maximum(u-x0,0),x1-x0)
    if pl.dep[pl.spine[i]]%2==0:
        ln=fL*interval(P(lo)-P(si),P(hi)-P(si))+fH*interval(n-P(si)-Q(hi), n-P(si)-Q(lo))
    else:
        ln=fH*interval(Q(lo)-Q(si),Q(hi)-Q(si))+fL*interval(n-Q(si)-P(hi), n-Q(si)-P(lo))
    return [len(l)/z*tag, low, tag, ln]

def beck_fiala(V,x,bound,tight=False):
    x=x.astype(float).copy(); aV=np.abs(V)
    assert (aV.sum(0)<=bound+1e-7).all()
    x0=x.copy()
    while True:
        fl=np.where((x>1e-9)&(x<1-1e-9))[0]
        if len(fl)==0: break
        w=aV[:,fl].sum(1); act=np.where(w>bound+1e-9)[0]
        assert len(act)<len(fl), "lemma: active < floating"
        if tight:
            nz=np.where(w>1e-12)[0]; act=nz[np.argsort(-w[nz],kind="stable")][:len(fl)-1]
        if len(act):
            _,_,vt=np.linalg.svd(V[np.ix_(act,fl)],full_matrices=True); z=vt[-1]
        else: z=np.zeros(len(fl)); z[0]=1
        t=np.full(len(fl),np.inf)
        p=z>1e-12; t[p]=(1-x[fl][p])/z[p]
        q=z<-1e-12; t[q]=-x[fl][q]/z[q]
        x[fl]+=t.min()*z
        x[np.abs(x)<1e-8]=0; x[np.abs(x-1)<1e-8]=1
    x=np.round(x)
    if not tight: assert (np.abs(V@(x-x0))<=bound+1e-6).all(), "Beck-Fiala bound"
    return x

def signs(pl,mode,rnd):
    n=pl.n; m=len(pl.br); M=max(1,math.ceil(math.log2(n))); N=2**M
    u=np.arange(N+1.0); J=1+max([cls(b) for b in pl.br],default=0)
    nco=2*J+2
    def vec(k,law):
        r=cum(pl,k,*law,u); j=cls(pl.br[k]); o=np.zeros((nco,N+1))
        o[j]=r[0]; o[J+j]=r[1]; o[2*J]=r[2]; o[2*J+1]=r[3]
        return o
    def dyad(c): return np.concatenate([np.diff(c[:,::2**k],axis=1).ravel() for k in range(M+1)])
    lo=[pl.sv[k] for k in range(m)]; hi=[float(n)]*m; side=[None]*m
    cur=plan=sum((vec(k,(lo[k],hi[k],None)) for k in range(m)),np.zeros((nco,N+1)))
    maxB=0; BF=8*(M+1)
    for r in range(M+1):
        opts=[]; p=np.zeros(m)
        for k in range(m):
            if r<M:
                mid=(lo[k]+hi[k])/2; opts.append(((lo[k],mid,None),(mid,hi[k],None))); p[k]=.5
            else:
                q=(pl.Pf(hi[k])-pl.Pf(lo[k]))/(hi[k]-lo[k]); q=0 if q<1e-9 else 1 if q>1-1e-9 else q
                opts.append(((lo[k],hi[k],'L'),(lo[k],hi[k],'H'))); p[k]=q
        if mode=="coin": e=np.array([1. if rnd.random()<p[k] else 0 for k in range(m)])
        elif m:
            cols=[]
            for k in range(m):
                if p[k] in (0,1): cols.append(dyad(np.zeros((nco,N+1)))); continue
                v0=vec(k,opts[k][0]); v1=vec(k,opts[k][1]); D=v0-v1
                assert np.abs(p[k]*v0+(1-p[k])*v1-vec(k,(lo[k],hi[k],None))).max()<1e-6, "mixture"
                assert (np.abs(np.diff(D,axis=1)).sum(1)<=2+1e-6).all(), "TV"
                cols.append(dyad(D))
            V=np.array(cols).T
            V=V[np.abs(V).sum(1)>1e-12]
            norm=np.abs(V).sum(0).max() if len(V) else 0
            assert norm<=BF+1e-6, "column norm > 8(M+1)"
            maxB=max(maxB,norm)
            e=beck_fiala(V,p,max(norm,1e-9),mode=="tight")
        else: e=p
        ch=[opts[k][0] if e[k]>.5 else opts[k][1] for k in range(m)]
        for k in range(m): lo[k],hi[k],side[k]=ch[k]
        new=sum((vec(k,ch[k]) for k in range(m)),np.zeros((nco,N+1)))
        if mode=="proof" and m: assert np.abs(new-cur).max()<=BF*(M+1)+1e-5, "per round"
        cur=new
    for k in range(m):
        assert hi[k]-lo[k]<=1+EPS and lo[k]>=pl.sv[k]-EPS
    E=np.abs(cur-plan).max() if m else 0
    if mode=="proof": assert E<=8*(M+1)**3+1e-4
    return lo,[sd=='L' for sd in side],dict(M=M,E=E,maxB=maxB,BF=BF)

def check(par,h,mode,rnd,order="small",half=False):
    pl=Plan(par,h,order,half); n=pl.n; S=pl.S; br=pl.br; m=len(br)
    lo,low,st=signs(pl,mode,rnd)
    P=lambda y: float(pl.Pf(y))
    sv=pl.sv; lam=[]
    for k,(i,l,a,b) in enumerate(br):
        s=sv[k]; y=lo[k]
        if pl.dep[pl.spine[i]]%2==0: lam.append(P(y)-P(s) if low[k] else n-P(s)-(y-P(y)))
        else: lam.append(n-(s-P(s))-P(y) if low[k] else (y-P(y))-(s-P(s)))
    def lowint(k,y):
        i,l,a,b=br[k]; s=sv[k]
        return (a*(P(y)-P(s))+b*((y-P(y))-(s-P(s))))/(n-s) if y>s else 0.0
    if not half:    # lemma: P = fluid spine low + expected light low
        for y in sorted(set(list(pl.Y)+[rnd.random()*n for _ in range(20)])):
            tot=sum(lowint(k,y) for k in range(m))
            assert abs(tot-(P(y)-pl.spinelow(y)))<1e-5, ("P consistency",y)
    J=sorted({cls(b) for b in br})
    def dev(vals,planf,pts):
        worst=0.0
        vals=sorted(vals); xs=np.array([v[0] for v in vals]); cs=np.concatenate([[0],np.cumsum([v[1] for v in vals])])
        for y in pts:
            p=planf(y)
            for c in (cs[np.searchsorted(xs,y-1e-9,"left")], cs[np.searchsorted(xs,y+1e-9,"right")]):
                worst=max(worst,abs(c-p))
        return worst
    pts=sorted(set(lo))+[n]
    Er=0.0
    for j in J:
        ks=[k for k in range(m) if cls(br[k])==j]; z=2**(j+1)
        f1=lambda y:sum(len(br[k][1])*max(0,y-sv[k])/(n-sv[k]) for k in ks)/z
        f2=lambda y:sum(lowint(k,y) for k in ks)/z
        Er=max(Er,dev([(lo[k],len(br[k][1])/z) for k in ks],f1,pts),
                  dev([(lo[k],(br[k][2] if low[k] else br[k][3])/z) for k in ks],f2,pts))
    C=lambda u: sum(min(1,max(0,u)/(n-s)) for s in sv)
    if m:
        Er=max(Er,dev([(lo[k],1) for k in range(m)],lambda y:sum(max(0,y-s)/(n-s) for s in sv),pts),
                  dev([(float(x),1) for x in lam],C,sorted(set(float(x) for x in lam))))
    if not half: assert Er<=st["E"]+2+1e-4, ("real-u",Er,st["E"])
    delta=sum(2**(j+1)*Er for j in J)+1
    assert delta<=4*h*Er+1+EPS
    items=[(pl.Y[i],0,i) for i in range(S)]+[(lo[k],1,k) for k in range(m)]
    items.sort()
    x=[None]*n; L=0; R=n-1; time=[None]*n; T=0; isl=[None]*n; nodeslist=[]
    for y,kind,i in items:
        if kind==0: nodes=[(pl.spine[i],pl.dep[pl.spine[i]]%2==0)]
        else:
            l=br[i][1]; c=l[0]
            nodes=[(v,((pl.dep[v]-pl.dep[c])%2==0)==low[i]) for v in l]
        for v,isL in nodes:
            nodeslist.append((y,v))
            time[v]=T; T+=1; isl[v]=isL
            if isL: x[v]=L; L+=1
            else: x[v]=R; R-=1
    assert sorted(x)==list(range(n))
    for v in range(1,n): assert time[par[v]]<time[v], "parents first"
    wt=wl=wh=wlen=0.0
    for y,v in nodeslist:
        wt=max(wt,abs(time[v]-y))
        if isl[v]: wl=max(wl,abs(x[v]-P(y)))
        else: wh=max(wh,abs((n-1-x[v])-(y-P(y))))
    contacts=[br[k][1][0] for k in range(m)]
    for k,c in enumerate(contacts):
        wlen=max(wlen,abs(abs(x[c]-x[pl.spine[br[k][0]]])-lam[k]))
    if not half:
        assert wt<=delta+EPS,("t",wt,delta)
        assert wl<=delta+EPS,("low",wl,delta)
        assert wh<=2*delta+EPS,("high",wh,delta)
        assert wlen<=4*delta+2+EPS,("len",wlen,delta)
    kids=[0]*n
    for v in pl.spine[1:]: kids[par[v]]+=1
    cur=0; op=0
    for v in pl.spine:
        cur+=kids[v]-(1 if v else 0); op=max(op,cur)
    opb=pl.d*math.log2(n)
    if order=="small": assert op<=opb+EPS,("open",op,opb)
    cset=set(contacts); worst=0
    plen=[0]*n
    for v in range(1,n): plen[v]=abs(x[v]-x[par[v]])
    for t in (range(n) if n<=400 else range(0,n,3)):
        K=n-1-t; Xc=0; Nc=0; straddle=0
        for v in range(1,n):
            ln=plen[v]
            if v in cset: Nc+=ln>t
            else:
                if time[v]<K: assert ln>t
                if time[par[v]]>=K: assert ln<=t
                if time[par[v]]<K<=time[v]:
                    straddle+=1; Xc+=ln>t
        CK=sum(time[c]<K for c in contacts)
        e=sum(l>t for l in plen[1:])-K
        if K>=1: assert e==Xc-1+Nc-CK,("identity",t)
        else: assert e==0
        if order=="small": assert straddle<=opb+h+EPS
        worst=max(worst,abs(e))
    if not half and order=="small": assert worst<=opb+h+2*Er+5*delta+10,"final"
    if not half and order=="small": assert worst<=pl.d*math.log2(n)+176*h*(math.log2(n)+2)**3
    return dict(e=worst,E=st["E"],Er=Er,delta=delta,w=[round(float(a),1) for a in (wt,wl,wh,wlen)],d=pl.d,open=op,opb=opb,st=st,lastrho=pl.lastrho,n=n,S=S)

def rand(n,r): return [-1]+[r.randrange(v) for v in range(1,n)]
def path(n): return [-1]+list(range(n-1))
def star(n): return [-1]+[0]*(n-1)
def hubs(k,c,g,shape="path",r=None):
    par=[-1]; u=0
    for i in range(k):
        if i:
            par.append(u if shape=="path" else 0); u=len(par)-1
        cc=c if r is None else r.randrange(0,c+1)
        for _ in range(cc):
            p=u
            for _ in range(g if r is None else r.randint(1,g)): par.append(p); p=len(par)-1
    return par
def cater(n,r):
    par=[-1]; u=0
    while len(par)<n:
        if r.random()<.3: par.append(u); u=len(par)-1
        else: par.append(u)
    return par

def lemma_random(trials=400):
    rs=np.random.RandomState(1); worst=0
    for _ in range(trials):
        m=rs.randint(1,30); q=rs.randint(1,60)
        V=rs.randn(q,m)*(rs.rand(q,m)<rs.rand())
        nm=np.abs(V).sum(0).max()
        if nm==0: continue
        V/=nm; x=rs.rand(m)
        e=beck_fiala(V,x,1.0); worst=max(worst,np.abs(V@(e-x)).max())
    print("Beck-Fiala lemma on %d random real matrices: holds, worst |sum|/B = %.3f"%(trials,worst))

def pairs_tree(cs,order="pairs"):
    par=[-1]; hl=[]; u=None
    for j,c in enumerate(cs):
        for _ in range(2):
            if u is None: u=0
            else: par.append(u); u=len(par)-1
            hl.append(u)
    legs=[]
    for k,u in enumerate(hl):
        l=[]
        for _ in range(cs[k//2]):
            par.append(u); a=len(par)-1; par.append(a); l.append((a,a+1))
        legs.append(l)
    n=len(par); dep=[0]*n
    for v in range(1,n): dep[v]=dep[par[v]]+1
    x=[None]*n; L=0; R=n-1
    for j in range(len(cs)):
        A,B=hl[2*j],hl[2*j+1]; seq=[A]
        if order=="pairs":
            for a,b in zip(legs[2*j],legs[2*j+1]): seq+=a+b
            seq+=[B]
        else:
            for a in legs[2*j]: seq+=a
            seq+=[B]
            for b in legs[2*j+1]: seq+=b
        for v in seq:
            if dep[v]%2==0: x[v]=L; L+=1
            else: x[v]=R; R-=1
    assert sorted(x)==list(range(n))
    lens=[abs(x[v]-x[par[v]]) for v in range(1,n)]
    graceful=sorted(lens)==list(range(1,n))
    alpha=graceful and all((x[v]<L)!=(x[par[v]]<L) for v in range(1,n))
    cnt=[0]*(n+1)
    for l in lens: cnt[l]+=1
    above=0; err=0
    for t in range(n-1,-1,-1):
        err=max(err,abs(above-(n-1-t))); above+=cnt[t]
    return graceful,alpha,err,n

if __name__=="__main__":
    r=random.Random(7); lemma_random()
    cnt=0
    for k in (1,2,3):
        for cs in itertools.product(range(6),repeat=k):
            g,a,e,n=pairs_tree(list(cs)); assert g and a,cs; cnt+=1
    for _ in range(1500):
        cs=[r.randrange(0,30) for _ in range(r.randint(1,10))]
        g,a,e,n=pairs_tree(cs); assert g and a; cnt+=1
    print("side result: %d pair paths, all graceful with a threshold (alpha). control, one hub after the other, c=(10,10): graceful, alpha, error ="%cnt, pairs_tree([10,10],"bad")[:3],flush=True)
    for mode in ("proof","tight","coin"):
        c=0
        for n in range(2,8):
            for p in itertools.product(*[range(v) for v in range(1,n)]):
                for h in range(2,n+1): check([-1]+list(p),h,mode,r); c+=1
        print("all rooted parent lists n<=7, every h, mode",mode,":",c,"cases, all checks hold",flush=True)
    T=[("random",rand(n,r)) for n in (30,70,150,300) for _ in range(2)]
    T+=[("path",path(120)),("star",star(120)),("cater",cater(200,r)),("hubs legs2",hubs(10,8,2)),("hubs legs5",hubs(6,6,5)),
        ("star of hubs",hubs(14,7,2,"star")),("unequal hubs",hubs(14,24,3,r=r)),("unequal star",hubs(20,20,4,"star",r=r)),("one hub long legs",hubs(1,20,15))]
    for name,p in T:
        n=len(p)
        for h in sorted({2,3,6,17,max(2,math.isqrt(n)),n}):
            if h>n: continue
            for mode in ("proof","tight","coin"):
                o=check(p,h,mode,r)
                print(f"{name:18s} n={n:4d} h={h:4d} {mode:5s} d={o['d']:3d} |e|={o['e']:3d} E={o['E']:7.2f} E_real={o['Er']:7.2f} delta={o['delta']:8.1f} off(t,low,high,len)={o['w']} open={o['open']}<={o['opb']:.0f} BFnorm={o['st']['maxB']:.1f}/{o['st']['BF']} rho_end={o['lastrho']:.3f}",flush=True)
    print("CONTROLS")
    def trial(label,f):
        try: o=f(); print(label,"-> passed; |e|=",o['e'],"open",o['open'],"bound",round(o['opb'],1),"off(t,low,high,len)",o['w'],flush=True)
        except AssertionError as ex: print(label,"-> check fails:",str(ex)[:120],flush=True)
    broom=[-1]; u=0
    for i in range(60):
        broom.append(u); b=len(broom)-1; broom+=[b,b,b]; broom.append(u); u=len(broom)-1
    trial("largest child first (spine open edges)",lambda:check(broom,3,"coin",r,order="big"))
    trial("smallest child first, same tree",lambda:check(broom,3,"coin",r))
    big=hubs(30,6,5)
    trial("pi = 1/2 instead of the formula",lambda:check(big,6,"tight",r,half=True))
    trial("formula pi, same tree",lambda:check(big,6,"tight",r))
    fork=[-1]
    for i in range(150): fork.append(0); fork.append(len(fork)-1)      # spine nodes nearly all on one side
    trial("pi = 1/2, root with 150 paths of 2, h=2",lambda:check(fork,2,"tight",r,half=True))
    trial("formula pi, same tree",lambda:check(fork,2,"tight",r))
