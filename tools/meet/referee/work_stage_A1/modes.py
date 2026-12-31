# own check of STAGE Lemma 2: nullity and first non-zero eigenvalue on the CORE I, with places missing and numbers added
import numpy as np, sys
def run(s,eps,mode,miss,add,seed,core=True):
    R=np.random.default_rng(seed); k=10*eps; w=eps/20
    lo,hi=(.5-eps+4*w, (1+k)*(.5+eps)-4*w) if core else (.5-eps,(1+k)*(.5+eps))
    t=np.arange(int(np.ceil(lo*s)),int(hi*s)+1)
    def pick():
        m=R.random(len(t))<.4
        ex=np.where(~m)[0]; m[R.choice(ex,min(len(ex),int(add*s)),replace=False)]=True
        return t[m]
    L,H=pick(),pick(); Z=np.arange(s,int((1+k)*s)); Z=Z[R.random(len(Z))>=miss*s/len(Z)]; zi={z:i for i,z in enumerate(Z)}
    X,Y=np.meshgrid(L,H,indexing='ij'); ok=(np.abs(X-Y)<=2*(eps-2*w)*(X+Y))&np.isin(X+Y,Z)
    a,b=np.nonzero(ok); zz=np.searchsorted(Z,X[a,b]+Y[a,b])
    nl,nh,nz=len(L),len(H),len(Z)
    blocks=[(0,nl)] if mode=='inner' else [(0,nl),(nl+nh,nl+nh+nl)]
    n=(nl+nh)*len(blocks)+nz; zoff=(nl+nh)*len(blocks)
    M=np.zeros((n,n))
    for o,(u,v) in enumerate(blocks):
        o=o*(nl+nh); V=[o+a,o+nl+b,zoff+zz]
        for p in V:
            for q in V: np.add.at(M,(p,q),1)
    M/=s
    ev=np.linalg.eigvalsh(M); nul=int((ev<1e-9).sum())
    print(f"s={s} eps={eps} {mode} core={core} miss={miss} add={add}: min degree {int(round(M.diagonal().min()*s))}, nullity {nul}, next eigenvalues (unnormalised, /s scaled) {ev[nul]:.2e} {ev[nul+1]:.2e}",flush=True)
for s in (400,800,1600):
    for mode in ('inner','leaf'):
        if s==1600 and mode=='leaf': continue
        run(s,.05,mode,0,0,1)
for mode in ('inner','leaf'):
    run(800,.05,mode,.003,.003,2); run(800,.05,mode,.01,.02,3)
