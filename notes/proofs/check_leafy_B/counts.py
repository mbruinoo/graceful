"""Section 10.  The coins of the reserve as MIDDLE.md section 3 writes them, and with the factor 1/chi(x) of the clean proof.
A parent never sits on a number of Y_R or Y_1.  So the sum in the finish's (S1) at a number y, and the number of reserve leaves, miss a share of about tau.
Expected before the run: page: (S1) about 1-0.8*tau at numbers and lengths, reserve leaves fewer than |Y_R| by about 0.6*tau^2*n;  mended: 1 and equal, up to random error."""
import numpy as np
R=np.random.default_rng(1)
def one(n,tau,t1):
    H=(n-1)//2;x=np.arange(n);g=np.minimum(x,H)+np.minimum(n-1-x,H);l=np.arange(n);G=np.where((l>=1)&(l<=H),2*(n-l),0)
    YR=R.random(n)<tau*g/n;Y1=~YR&(R.random(n)<t1);DR=R.random(n)<tau*G/n;X=~YR&~Y1
    chi=(1-tau*g/n)*(1-t1);out=[]
    for a in(tau*g/n*X,tau*g/n/chi*X):                      # expected number of reserve leaves on x at the start
        sy=[];sl=[]
        for y in R.choice(np.nonzero(YR)[0],150):
            d=np.abs(x-y);k=DR[d]&(d>0);sy.append((a[k]*n*n/(tau**2*g[k]*g[y]*G[d[k]])).sum())
        for q in R.choice(np.nonzero(DR)[0],150):
            i=x[:n-q];j=i+q;sl.append(((a[i]*YR[j]+a[j]*YR[i])*n*n/(tau**2*g[i]*g[j]*G[q])).sum())
        out.append((np.mean(sy),np.mean(sl),YR.sum()-a.sum()))
    return out
for n,tau,t1 in((400000,.2,.002),(400000,.1,.002),(4000000,.1,.0005)):
    p,m=one(n,tau,t1)
    print('n=%d tau=%.2f tau1=%.4f (tau1*n=%d): page: S1 numbers %.3f lengths %.3f, |Y_R|-E|A_R| = %d | mended: %.3f %.3f, %d'%((n,tau,t1,t1*n)+p+m))
