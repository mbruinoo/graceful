"""Lemma 1's repair process on small trees, small thresholds in place of n^eps0 (T), n^(2 beta) (L), n^beta (S).
List position = key in tree order; cores are cached, a re-coring of key k forgets all later cores; thrown stays out."""
import numpy as np, random, sys
def build(seed,depth,hubs):
    rng=random.Random(seed); ch={}; n=[0]
    def new(d):
        v=n[0]; n[0]+=1
        if d==0: k=0
        elif d==depth: k=None
        else:
            r=rng.random()
            k = 0 if r<0.15 else (rng.randint(1,3) if r<0.94 else rng.randint(12,30))
        ch[v]=[new(d-1) for _ in range(k)]
        return v
    roots=[]
    for i in range(hubs):
        v=n[0]; n[0]+=1
        k=rng.randint(1,4) if rng.random()<0.93 else rng.randint(20,40)
        ch[v]=[new(depth-2) for _ in range(k)]; roots.append(v)
    return ch,roots,n[0]
class Sim:
    def __init__(s,ch,roots,T,Lf,S,repair=True):
        s.ch,s.roots,s.T,s.Lf,s.S,s.repair=ch,roots,T,Lf,S,repair
        s.core={}; s.thrown={}; s.ncores=0
    def mat(s,F,V):
        M=np.array([V[v] for v in F],float); sc=np.abs(M).max(0); sc[sc==0]=1
        return M/sc
    def lev(s,M):
        U,sv,_=np.linalg.svd(M,full_matrices=False); r=int((sv>1e-9*sv[0]).sum())
        return (U[:,:r]**2).sum(1), r
    def coring(s,F,V):
        F=list(F); P=len(F); s.ncores+=1; out=[]
        while F:
            h,r=s.lev(s.mat(F,V)); L=s.Lf*r; i=int(h.argmax())
            if h[i]<=L/P+1e-12: break
            out.append(F.pop(i))
        return F,out
    def series(s,key,P):
        """returns list of (key,F) for the rounds of this series, in order; fills s.order, s.V"""
        fams=[]; cur=list(P); i=0; dead=set()
        while cur:
            k=key+(i,)
            if len(cur)<s.T: s.Z+=len(cur); break
            kids=[c for v in cur for c in s.ch[v]]
            sub=s.series(k,kids)
            V={}
            cl=dict(s.order); sub=[(sk,cl[sk]) for sk,_ in sub]
            subsets=[set(F) for _,F in sub]
            for v in cur:
                vec=[1.0]
                for (sk,F),Fs in zip(sub,subsets):
                    if not F: continue
                    d=len(s.V[sk][F[0]])
                    A=np.zeros((d,d))
                    for c in s.ch[v]:
                        if c in Fs: A+=np.outer(s.V[sk][c],s.V[sk][c])
                    vec+=list(A[np.triu_indices(d)])
                V[v]=vec
            th=s.thrown.setdefault(k,set())
            if k in s.core:
                base,res=s.core[k]
                F=[v for v in res if v in V and v not in th]
            else:
                F,out=s.coring([v for v in cur if v not in th],V) if any(v not in th for v in cur) else ([],[])
                th|=set(out); s.core[k]=(len(cur),list(F))
            s.V[k]=V; s.order.append((k,F)); s.Psize[k]=len(cur)
            fams.append((k,F))
            gone=set(); stack=[c for v in cur if v in th for c in s.ch[v]]
            while stack:
                c=stack.pop(); gone.add(c); stack+=s.ch[c]
            if gone:
                for idx,(kk,FF) in enumerate(s.order):
                    if len(kk)>len(k) and kk[:len(k)]==k: s.order[idx]=(kk,[v for v in FF if v not in gone])
            nxt=[v for v in cur if v in th]; i+=1
            if len(nxt)==len(cur) or i>12: s.Z+=len(nxt); s.stuck+=1; break
            cur=nxt
        return fams
    def state(s):
        s.order=[]; s.V={}; s.Z=0; s.Psize={}; s.stuck=0
        s.series((),s.roots)
    def spoiled(s,k,F):
        base,res=s.core[k]
        V=s.V[k]; R=[v for v in res if v in V]
        if len(F)==len(R): return False
        if not F: return True
        sc=np.abs(np.array([V[v] for v in R],float)).max(0); sc[sc==0]=1
        A=np.array([V[v] for v in R],float)/sc; B=np.array([V[v] for v in F],float)/sc
        U,sv,Wt=np.linalg.svd(A,full_matrices=False); r=int((sv>1e-9*sv[0]).sum())
        C=B@Wt[:r].T/sv[:r]
        lo=np.linalg.svd(C,compute_uv=False)
        low=lo[r-1]**2 if len(lo)>=r else 0.0
        return low<1/s.S
    def run(s,maxit=400):
        s.state(); it=0; broke=0; prev=None
        while s.repair:
            bad=None
            for pos,(k,F) in enumerate(s.order):
                if k in s.core and s.core[k][1] and s.spoiled(k,F): bad=(k,F); break
            if bad is None: break
            it+=1
            if it>maxit: return None
            k,F=bad; V=s.V[k]
            before=[(kk,tuple((v,tuple(s.V[kk][v])) for v in FF)) for kk,FF in s.order[:s.order.index(bad)]]
            if len(F)<s.T//2: newF=[]; 
            else:
                newF,out=s.coring(F,V); s.thrown[k]|=set(out)
            s.core[k]=(s.core[k][0],list(newF))
            for kk in list(s.core):
                if kk!=k and order_after(kk,k): del s.core[kk]
            s.state()
            # earlier families: their V must not change (they may only lose nodes)
            now={kk:{v:tuple(s.V[kk][v]) for v in FF} for kk,FF in s.order}
            for kk,items in before:
                for v,vec in items:
                    if kk in now and v in now[kk] and now[kk][v]!=vec: broke+=1
        return it,broke
def order_after(a,b):
    """post-order: child series of round i (longer keys with prefix) come before round i"""
    if a==b: return False
    n=min(len(a),len(b))
    for x,y in zip(a[:n],b[:n]):
        if x!=y: return x>y
    return len(a)<len(b)
def check(s):
    worst=0; fam=0
    for k,F in s.order:
        if not F: continue
        fam+=1
        h,r=s.lev(s.mat(F,s.V[k])); worst=max(worst,h.max()*len(F)/(s.Lf*r))
    return fam,worst
if __name__=="__main__":
    import time; t=time.time()
    for depth,hubs in ((3,150),(3,400),(4,150),(4,300)):
        for seed in range(4):
            if time.time()-t>150: sys.exit()
            ch,roots,n=build(seed,depth,hubs)
            a=Sim(ch,roots,12,2.0,4.0); res=a.run(); fam,w=check(a)
            b=Sim(ch,roots,12,2.0,4.0,repair=False); b.run(); f2,w2=check(b)
            sp=sum(1 for k,F in b.order if F and b.spoiled(k,F))
            print(f"depth={depth} hubs={hubs} seed={seed} n={n} fams={fam} repairs,Vchanged={res} cores={a.ncores} Z={a.Z} worst/(bound L*S=4)={w:.2f} | no repair: spoiled={sp} worst={w2:.2f}",flush=True)
