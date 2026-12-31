"""Sections 5.1 and 6.3: zero modes of the quadratic form on the core for random sets of numbers, and forgetting of the walk.
Ordinary stage (eps->0 limit units, e points for each eps*s): expected 3 (inner) and 4 (leaf).  Last stage up to the middle: 1 and 2; the same band stopped before the middle: 3 and 4.
Second line: second eigenvalue of two steps of the walk with constant kernel; expected bounded away from 1."""
import numpy as np
R=np.random.default_rng(5)
def form(systems,n):
    M=np.zeros((n,n))
    for blk in systems:
        for p in blk:
            for q in blk: np.add.at(M,(p,q),1.)
    d=np.diag(M).copy();k=d>0;M=M[np.ix_(k,k)]/np.sqrt(np.outer(d[k],d[k]));e=np.linalg.eigvalsh(M);z=int((e<1e-10).sum());return z,e[z]
def show(name,X,Y,x,y,z,nx,nz,real):
    inner=form([(x,y+(0 if real else nx),z+(1 if real else 2)*nx)],2*nx+nz+1)
    if real: leaf=form([(x,nx+y,2*nx+z),(y,nx+x,2*nx+z)],2*nx+nz+1)                 # parents, leaves, lengths
    else: leaf=form([(x,nx+y,4*nx+z),(2*nx+y,3*nx+x,4*nx+z)],4*nx+nz+1)
    print('%s: inner %d zero modes (next %.1e), leaf %d (next %.1e)'%((name,)+inner+leaf),end='; ')
def second(x,y,nx,real):
    A=np.zeros((nx,nx));A[x,y]=1
    if real: A=A+A.T
    k=A.sum(1)>0;l=A.sum(0)>0;A=A[np.ix_(k,l)];A=A/np.sqrt(np.outer(A.sum(1),A.sum(0)));s=np.linalg.svd(A,compute_uv=False);print('second eigenvalue of two steps %.3f'%(s[1]**2))
for e in(10,20,40):
    u=np.arange(int(-.8*e),int(5.8*e)+1);n=len(u);X,Y=np.meshgrid(np.arange(n),np.arange(n),indexing='ij');Z=u[X]+u[Y]
    pl,ph=R.random(n)<.7,R.random(n)<.7;ok=(Z>=0)&(Z<10*e)&(np.abs(X-Y)<=1.8*e)&pl[X]&ph[Y];x,y=X[ok],Y[ok]
    show('ordinary, %d numbers a unit'%e,X,Y,x,y,Z[ok],n,10*e,False);second(x,y,n,False)
for N in(150,300,600):
    x=np.arange(N+1);X,Y=np.meshgrid(x,x,indexing='ij');p=R.random(N+1)<.7;w=N/12;s=N/5
    for top in(N,.7*N):
        L=Y-X;ok=(L>=1)&(N-L>=s)&(N-L<=top)&(np.abs(X+Y-N)<=1.8*w)&p[X]&p[Y];a,b=X[ok],Y[ok]
        show('last, N=%d, places up to %d'%(N,top),X,Y,a,b,L[ok],N+1,N+1,True);second(a,b,N+1,True)
