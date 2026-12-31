"""MIDDLE.md section 3: the counts with three loose sets.  Coins as written; prints how many elements must be moved (random size, about sqrt n) and theta.  A main-leaf count is then drawn.
Expected before the run: moved about 1000 or less for n = 10^6 (first version of the page: 18,530 off), theta about tau1/lambda."""
import numpy as np
R=np.random.default_rng(7)
for n,lam,tau,t1 in((10**6,1/16,.02,.005),(10**6,1/4,.05,.01),(4*10**6,1/16,.02,.005)):
    q0=int(.003*n);ns=n-2*q0;s=int(.005*n);x=np.arange(n);free=(x>s/2)&(x<n-s/2);inN=(x>=q0)&(x<q0+ns);y=x-q0
    g=np.where(inN,np.minimum(y,ns//2)+np.minimum(ns-1-y,ns//2),0);l=np.arange(1,n-s);G=np.where(l<=ns//2,2*(ns-l),0)
    YR=free&(R.random(n)<tau*g/ns);DR=R.random(len(l))<tau*G/ns
    a=free&~YR;Y1=a&(R.random(n)<t1);b=(l<=.9*ns)&~DR;D1=b&(R.random(len(l))<t1*(free.sum()-tau*g.sum()/ns)/((l<=.9*ns).sum()-tau*G.sum()/ns))
    F,L=free.sum(),len(l);nW=int(lam*L);M=L-nW;m=F-nW
    dx=(a&~Y1).sum()-m;dz=((~DR)&~D1).sum()-M;nL=min(dx,dz);th=1-nL/(nW-tau*g.sum()/ns)
    print('n=%d lambda=%.3f: |X|-m=%d, |Z|-M=%d, moved %d; theta=%.4f (tau1/lambda=%.4f); loose numbers %d, lengths %d, leaves expected %d'%(n,lam,dx,dz,abs(dx-dz),th,t1/lam,Y1.sum(),D1.sum(),th*(nW-tau*g.sum()/ns)))
