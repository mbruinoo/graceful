"""mkcert.py k v0 N out : integer certificate from the LP dual. Checked by certcheck.cpp, which trusts nothing here."""
import sys,numpy as np
from fluid import solve
k,v0,N=map(int,sys.argv[1:4]); f,hg,_,_=solve(N,k,v0)
if hg is None: print(k,v0,N,"feasible, no certificate"); sys.exit()
SC=10**6; h=np.round(-hg[0]*SC).astype(int); g=np.maximum(0,np.round(-hg[1]*SC)).astype(int)
h=h+3   # absorbs rounding (h, g each off by at most 1/2 per bracket) and LP tolerance
open(sys.argv[4],'w').write(f"{k} {v0} {N}\n"+' '.join(map(str,h))+'\n'+' '.join(map(str,g))+'\n')
