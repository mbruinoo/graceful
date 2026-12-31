# NO_STARS.md: is there a law for the rest of the tree behind the tip?  Finite-volume linear program (masses per cell are exact).
# unit = 3^K.  low number x, high number M-y, "sum" z = x+y = M - length.  usage: leafShare T R mode(leaf|same) h(1/subdivision) [stars]
import numpy as np,sys,time
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,hstack,csr_matrix
lam=float(sys.argv[1]);T0=int(sys.argv[2]);R0=int(sys.argv[3]);mode=sys.argv[4];h=int(sys.argv[5]); stars=len(sys.argv)<7
Lu=[4,15,30]+list(range(17,28)); Hu=[7,20]+list(range(8,20))
T,R=T0*h,R0*h; N=T+2*R+6
def free(U):
    e=np.ones(N)
    if not stars: return e
    fine=3**9*h
    for lev in range(0,9):          # block of level -lev: [x/3^lev, (x+1)/3^lev), in cells of size 1/h
        for x in U:
            a,b=x*h/3**lev,(x+1)*h/3**lev
            for q in range(int(a),min(N,int(np.ceil(b-1e-12)))): e[q]-=max(0,min(b,q+1)-max(a,q))
    return np.where(e<1e-9,0,e)
fr={'L':free(Lu),'H':free(Hu)}
def beta(s): z=s/h; return (0 if z<36 else .5 if z<39 else 1.) if stars else 1.
idx={}; r,c,d,b,lab=[],[],[],[],[]
def v(*k): return idx.setdefault(k,len(idx))
def row(it,rhs,name):
    m=len(b)
    for k,x in it: r.append(m);c.append(k);d.append(x)
    b.append(rhs);lab.append(name)
kinds=['c','l1','l2']; B=max(R,46*h if stars else R)
def K(kind,tri,i,j):                 # tri 0: sum cell i+j ; tri 1: sum cell i+j+1 ; value = mass
    if i+j>=T: return v(kind,'w',i-j) if abs(i-j)<=R else None
    return v(kind,tri,i,j) if abs(i-j)<=B and fr['L'][i]>0 and fr['H'][j]>0 else None
far=(T+R)//2+3; rho=lam/(1-lam); s0=36*h if stars else 0
for s in range(s0,T+2):
    it=[(q,.5) for tri in (0,1) for i in range(0,s-tri+1) for k in kinds for q in [K(k,tri,i,s-tri-i)] if q is not None]
    row(it,1. if stars or s>0 else .5,('sum',s))   # K is beta-free: mass of the cell = beta*K
for S in 'LH':
    for i in range(far):
        L={k:[] for k in kinds}
        for j in range(N):
            a,bb=(i,j) if S=='L' else (j,i)
            if a>=N or bb>=N: continue
            for tri in (0,1):
                be=beta(a+bb+tri)
                if be:
                    for k in kinds:
                        q=K(k,tri,a,bb)
                        if q is not None:L[k].append((q,.5*be))
        ci=v('dens',S,i); par,lf=('l1','l2') if S=='L' else ('l2','l1')
        row(L['c']+[(ci,-2.)],0.,(S,i,'c')); row(L[par]+[(ci,-rho)],0.,(S,i,'p')); row(L[lf]+[(ci,1.)],fr[S][i],(S,i,'leaf'))
        if mode=='same': row([(ci,1.)],(1-lam)*fr[S][i],(S,i,'same'))
m=len(b);A=coo_matrix((d,(r,c)),shape=(m,len(idx))).tocsr();t0=time.time();n=len(idx)
g=np.array([1. if k[0]!='dens' and (abs(k[2])<=R*.7 if k[1]=='w' else abs(k[2]-k[3])<=R*.7) else 0. for k in idx])/h   # margin: every kernel value inside the band is at least mu/h
mu=A@g
res=linprog(np.r_[np.zeros(n),-1.],A_eq=hstack([A,csr_matrix(mu.reshape(-1,1))]).tocsr(),b_eq=b,method='highs-ipm',options=dict(time_limit=170))
print(f"leaves {lam} T={T0} R={R0} cells 1/{h} {mode}{'' if stars else ' NO TIP'}: {'FEASIBLE margin %.5f, largest value %.2f/h'%(res.x[-1],res.x[:n].max()*h) if res.status==0 else 'status %d %s'%(res.status,res.message[:60])} ({n} unknowns, {time.time()-t0:.0f}s)")
if res.status==0 and mode=='leaf' and stars: print('   share of leaves among the free numbers, low side:',' '.join(f"{i//h}:{1-res.x[idx[('dens','L',i)]]/fr['L'][i]:.2f}" for i in [x*h for x in (0,1,5,12,16,28,35,40,50,60)] if fr['L'][i]>0))
