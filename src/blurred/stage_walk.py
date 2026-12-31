"""STAGE.md 4.2: how fast the walk along a piece forgets its start.  A random stage: numbers present with share U (limit picture eps -> 0, in units of eps*s around s/2:
numbers u in [-1,6], places v in [0,10), v = u+u'), each place present with probability 0.95.  Prints the second singular value of the walk low -> high (one step).
Expected before the run: a constant below 1, the same for all sizes."""
import numpy as np
R=np.random.default_rng(3)
for n in (30,60,120,240):              # numbers per unit
    u=np.arange(-n,6*n+1)/n;U=np.minimum(1,np.minimum((u+1)/2,(6-u)/2)+.05)
    L=u[R.random(len(u))<U];H=u[R.random(len(u))<U];ok=R.random(10*n+1)<.95
    v=np.rint((L[:,None]+H[None,:])*n).astype(int);W=((v>=0)&(v<10*n)&(np.abs(L[:,None]-H[None,:])<=2)).astype(float)
    W*=ok[np.clip(v,0,10*n)];W=W[W.sum(1)>0][:,W.sum(0)>0]
    s=np.linalg.svd(W/np.sqrt(np.outer(W.sum(1),W.sum(0))),compute_uv=False);print('numbers per unit %4d: singular values %.4f %.4f %.4f'%(n,*s[:3]))
