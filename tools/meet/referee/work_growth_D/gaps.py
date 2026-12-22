"""Referee D: sharper use of B's step 3.  Each slot is at least as far from its perfect point as from the NEAREST point of P_k, so on a path
sum over c of dist(c, N*P_k)^2 <= N(N+1)/2.  Exact largest N passing, scanned to a tail bound, for k = 1..7."""
from misc import Qset
from fractions import Fraction as F
import numpy as np
def S(P,N):
    X=N*P; c=np.arange(1,N+1); j=np.clip(np.searchsorted(X,c),1,len(X)-1)
    return float((np.minimum(abs(c-X[j]),abs(c-X[j-1]))**2).sum())
for k in range(1,6):
    P=sorted(Qset(k)); I=float(4*P[0]**3+sum((b-a)**3 for a,b in zip(P,P[1:])))/12    # integral of dist^2 over [0,1]; the last point is 1
    r=float(max([P[0]]+[(b-a)/2 for a,b in zip(P,P[1:])]))   # reach; |d/dt dist^2| <= 2rN, so |sum - I N^3| <= r N^2
    T=int((0.5+r+.01)/I)+50; X=np.array([float(p) for p in P])  # beyond T: I N^3 - r N^2 > N(N+1)/2
    last=max(N for N in range(1,T) if S(X,N)<=N*(N+1)/2*(1+1e-9))
    print(k,"Q",len(P),"sum of squares ~",round(I,8),"N^3 against",round(1/12/len(P)**2,8),"N^3; scanned to N =",T,"; every path fails from n =",last+2,flush=True)
