import sys,numpy as np
from fluid import solve
k,N=map(int,sys.argv[1:3]); f,hg,_,_=solve(N,k,2)
h,g=-hg[0],-hg[1]   # sum over a cycle h(x)+g(p) >= 0 ; overflow = -(sum h + sum cap g)
print("k",k,"N",N,f); idx=np.linspace(1,N,41).astype(int)
print("x",*idx); print("h",*[round(h[i-1],2) for i in idx]); print("g",*[round(g[i],2) for i in idx]); print("h+g",*[round(h[i-1]+g[i],2) for i in idx])
