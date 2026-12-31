"""Referee A: EXACT_SPLIT.md Theorem B, written from the text. Cut in rounds, order (Grinberg-Sevastyanov), signs
(Barany-Grinberg), pieces, step-order matching, filling (own Newton), fluid plan checks, simple rounding, numbering.
modes (control): normal | reversed (match low line against reversed high line) | nosigns | noorder"""
import math, random, sys
import numpy as np
from scipy.optimize import linprog

def cut(par, lv, X, E):
    N=len(par); U=[False]*N; L=sum(lv); C=L; rounds=0; bynode=0; byleaf=0
    while True:
        om=C/E; rounds+=1; a=[0]*N; b=[0]*N
        for v in range(N-1,-1,-1):
            if U[v]: continue
            a[v]+=1; b[v]+=lv[v]
            if a[v]>X: U[v]=True; bynode+=1
            elif b[v]>om: U[v]=True; byleaf+=1
            elif v and not U[par[v]]: a[par[v]]+=a[v]; b[par[v]]+=b[v]
        C2=sum(lv[v] for v in range(N) if not U[v])
        if C2>=C/2 or C2==0: return U,C2,(om if C2 else 0),rounds,bynode,byleaf
        C=C2

def pieces_of(par,U):
    N=len(par); kids=[[] for _ in range(N)]
    for v in range(1,N): kids[par[v]].append(v)
    out=[]
    for v in range(N):
        if not U[v] and (v==0 or U[par[v]]):
            st=[(v,1)]; P=[]
            while st:
                x,c=st.pop(); P.append((x,c)); st+=[(y,-c) for y in kids[x] if not U[y]]
            out.append(P)
    return out

def gs_order(V):
    n,d=V.shape; act=list(range(n)); removed=[]; 
    while len(act)>d:
        k=len(act); A=np.vstack([V[act].T, np.ones(k)]); rhs=np.r_[np.zeros(d), k-1-d]
        r=linprog(np.random.rand(k),A_eq=A,b_eq=rhs,bounds=(0,1),method='highs-ds')
        assert r.status==0, r.message
        j=int(np.argmin(r.x)); assert r.x[j]<1e-7, r.x[j]
        removed.append(act.pop(j))
    return act+removed[::-1]

def bg_signs(V):
    n,d=V.shape; x=np.zeros(n); free=[]
    for i in range(n):
        free.append(i)
        while len(free)>0:
            A=V[free].T
            u,s,vt=np.linalg.svd(A,full_matrices=True); rank=int((s>1e-10).sum())
            if rank==len(free): break
            h=vt[-1]
            t=min(((1-x[j])/h[q] if h[q]>0 else (-1-x[j])/h[q]) for q,j in enumerate(free) if abs(h[q])>1e-12)
            for q,j in enumerate(free): x[j]+=t*h[q]
            for j in list(free):
                if abs(abs(x[j])-1)<1e-9: x[j]=round(x[j]); free.remove(j)
    return np.where(x>=0,1,-1)

def fill(S,boxes):
    a=np.array([b[0] for b in boxes]); b=np.array([b[1] for b in boxes]); w=np.array([b[2] for b in boxes],float)
    z=np.full(S,(S+w.sum())/S)
    def F(y):
        c=np.r_[0,np.cumsum(y)]; return (w*np.log(c[b]-c[a])).sum()+np.log(y).sum()-y.sum()
    for it in range(300):
        c=np.r_[0,np.cumsum(z)]; Z=c[b]-c[a]
        d=np.zeros(S+1); np.add.at(d,a,w/Z); np.add.at(d,b,-w/Z); g=np.cumsum(d)[:S]+1/z-1
        if np.abs(g*z).max()<1e-8: return z
        q=w/Z**2; H=np.zeros((S+1,S+1))
        for s1,s2,sg in ((a,a,1),(a,b,-1),(b,a,-1),(b,b,1)): np.add.at(H,(s1,s2),sg*q)
        H=H.cumsum(0).cumsum(1)[:S,:S]
        st=np.linalg.solve(H*np.outer(z,z)+np.eye(S), g*z)   # relative step
        t=min(1.0, 0.95/max(1e-300,-st.min())) if st.min()<0 else 1.0
        f0=F(z)
        while F(z*(1+t*st))<f0-1e-9 and t>1e-12: t/=2
        z=z*(1+t*st)
    raise RuntimeError('fill did not converge %g'%np.abs(g*z).max())

def run(par,lv,mode='normal',seed=0,number=True):
    rng=random.Random(seed); np.random.seed(seed)
    N=len(par); L=sum(lv); n=N+L; lg=math.log2(n)
    if N<=lg: U=[True]*N; C=0; om=0; X=max(1,N**.5); E=1; rounds=0; bn=bl=0
    else:
        X=N**.5; E=(N/lg)**.5; U,C,om,rounds,bn,bl=cut(par,lv,X,E)
    nU=sum(U); P=pieces_of(par,U); k=len(P); S=N-nU
    res=dict(N=N,n=n,U=nU,k=k,S=S,C=C,om=om,rounds=rounds)
    # point 2
    assert rounds<=lg+1, 'rounds'
    assert bn<=N/X+1e-9 and bl<=E*rounds+1e-9, 'cut count'
    if N>lg: assert nU<=N/X+E*(lg+1)+1e-9, 'U bound'
    for p in P:
        assert len(p)<=X and sum(lv[x] for x,_ in p)<=om+1e-9 and om<=2*C/E+1e-9, 'piece bound'
    if S==0: res['S0']=1; return res
    om1=max(om,1e-12)
    V=np.array([[len(p)/X, sum(lv[x] for x,_ in p)/om1] for p in P])
    order=gs_order(V-V.mean(0)) if mode!='noorder' else sorted(range(k),key=lambda j:-V[j,1])
    P=[P[j] for j in order]
    W=[]
    for p in P:
        top=p[0][0]; W.append([0 if top==0 else 1, sum(c for _,c in p)/X, sum(c*lv[x] for x,c in p)/om1])
    W=np.array(W,float); assert np.abs(W).max()<=1+1e-9
    sg=bg_signs(W) if mode!='nosigns' else np.ones(k)
    steps=[]; starts=[]
    for p,s in zip(P,sg):
        starts.append(len(steps)); steps+=[(x,int(c*s),j==0 and x!=0) for j,(x,c) in enumerate(p)]
    lo=[i for i,(x,c,_) in enumerate(steps) if c>0 for _ in range(lv[x])]
    hi=[i for i,(x,c,_) in enumerate(steps) if c<0 for _ in range(lv[x])]
    # point 1 quantities at every step boundary
    A=np.zeros(S+1); B=np.zeros(S+1); nod=np.zeros(S+1)
    for i,(x,c,_) in enumerate(steps):
        A[i+1]=A[i]+(lv[x] if c>0 else 0); B[i+1]=B[i]+(lv[x] if c<0 else 0); nod[i+1]=nod[i]+c
    res['diff_leaf']=float(np.abs(A-B).max()/om1); res['diff_node']=float(np.abs(nod).max()/X)
    if mode=='reversed': hi=hi[::-1]
    m=min(len(lo),len(hi)); match=list(zip(lo[:m],hi[:m])); lone=lo[m:]+hi[m:]
    cr=np.zeros(S+2)
    for a,b in match:
        a,b=sorted((a,b)); cr[a+1]+=1; cr[b+1]-=1
    cr=np.cumsum(cr)[:S+1]
    res['cross']=float(cr.max()/om1); res['lone']=len(lone)/om1
    cU=sum(lv[v] for v in range(N) if U[v]); n1=n-nU
    agg={}
    for a,b in match: J=(min(a,b),max(a,b)); agg[J]=agg.get(J,0)+2
    for i in lone: agg[(i,S)]=agg.get((i,S),0)+1
    if cU: agg[(0,S)]=agg.get((0,S),0)+cU
    boxes=[(a,b,w) for (a,b),w in agg.items() if b>a]
    z=fill(S,boxes) if boxes else np.ones(S)
    T=np.r_[0,np.cumsum(z)]; assert abs(T[-1]-n1)<1e-4*n1+1e-6, (T[-1],n1)
    i1=np.arange(S+1)  # (i-1) = number of steps before
    dev=(1-cU/n1)*T - i1 - (A+B)
    res['ident']=float(np.abs(dev).max()/om1) if om>0 else float(np.abs(dev).max())
    Delta=(X+om)/((S+C)/k)
    st=np.array([T[s] for s in starts]); res['start']=float(np.abs(st-np.arange(k)*n1/k).max()/(n1/k)/Delta)
    res['Delta_ok']=Delta<=X+2*N/E+1e-9
    ct=np.array([(s>0) for s,(p) in zip([steps[s][1] for s in starts],P) if p[0][0]!=0],float)
    res['ctbal']=float(np.abs(np.cumsum(2*ct-1)).max()) if len(ct) else 0
    if not number: return res
    # simple rounding: each leaf a time at a jittered quantile of its box, sides from the plan
    items=[(T[i],0,c,x,None) for i,(x,c,_) in enumerate(steps)]
    def leaf(t0,t1,side,h,q,c): items.append((t0+(t1-t0)*(q+rng.random())/c,1,side,None,h))
    groups={}
    for a,b in match:
        J=(min(a,b),max(a,b))
        for i,j in ((a,b),(b,a)):
            groups.setdefault((J,steps[i][0],-steps[i][1]),[]).append(1)
    for (J,h,sd),g in groups.items():
        for q in range(len(g)): leaf(T[J[0]],T[J[1]],sd,h,q,len(g))
    lg_={}
    for i in lone: lg_[i]=lg_.get(i,0)+1
    alt=1
    for i,c in lg_.items():
        for q in range(c): alt=-alt; leaf(T[i],n1,alt,steps[i][0],q,c)
    for v in range(N):
        if U[v]:
            for q in range(lv[v]): alt=-alt; leaf(0,n1,alt,v,q,lv[v])
    assert len(items)==n1
    items.sort(key=lambda t:(t[0],t[1]))
    lab=[None]*N; p=0; q=n-1; lf=[]
    for v in range(N):
        if U[v]: lab[v]=p; p+=1
    for t,kd,sd,x,h in items:
        if sd>0: val=p; p+=1
        else: val=q; q-=1
        if kd==0: lab[x]=val
        else: lf.append((val,h))
    assert p==q+1 and sorted(lab+[v for v,_ in lf])==list(range(n))
    c=np.zeros(n,int)
    for v in range(1,N): c[abs(lab[v]-lab[par[v]])]+=1
    for val,h in lf: c[abs(val-lab[h])]+=1
    assert c[0]==0 and c.sum()==n-1
    res['err']=int(np.abs(np.cumsum(c)-np.arange(n)).max())
    res['K']=res['err']/((N*lg)**.5+lg*lg)
    return res

def tree(N,kind,rng):
    s=max(1,int(N**.5))
    if kind=='star': return [None]+[0]*(N-1)
    if kind=='path': return [None]+list(range(N-1))
    if kind=='random': return [None]+[rng.randrange(v) for v in range(1,N)]
    if kind=='spider2': return [None]+[0 if i%2 else i-1 for i in range(1,N)]
    if kind=='stars': return [None]+[0 if i<=s else 1+(i%s) for i in range(1,N)]
    if kind=='broom': return [None]+[v-1 if v<N//2 else N//2-1 for v in range(1,N)]
    if kind=='binary': return [None]+[(v-1)//2 for v in range(1,N)]

def counts(par,law,rng,avg):
    N=len(par); ch=[0]*N
    for v in range(1,N): ch[par[v]]+=1
    if law=='equal': c=[avg]*N
    elif law=='pareto': c=[int(min(rng.paretovariate(.7),1000)*avg/3) for v in range(N)]
    elif law=='scales': c=[int(2**rng.uniform(0,math.log2(avg)+5))-1 for v in range(N)]
    elif law=='zero_most': c=[avg*40 if rng.random()<.03 else 0 for v in range(N)]
    elif law=='sorted': c=sorted(int(2**rng.uniform(0,math.log2(avg)+4)) for v in range(N))
    return [max(c[v],0 if ch[v] else 1) for v in range(N)]
