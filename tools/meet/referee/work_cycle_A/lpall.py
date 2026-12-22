"""Certified lower bounds of the overflow for many N at once.  usage: lpall.py k N1 N2 secs_each   (exact mode)"""
import sys; from lp2 import *
k,a,b,s=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4])
for N in range(a,b+1):
    lo,hi,d,it,nc,t=solve(k,N,"exact",s); print(k,N+1,round(lo,4),round(hi,4),"PROVED none" if lo>1e-3 else "feasible" if hi<1e-4 else "undecided",flush=True)
