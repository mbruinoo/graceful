import sys,time
from mincore import *
amax=int(sys.argv[1]); Lmax=int(sys.argv[2]); Lmin=int(sys.argv[3]) if len(sys.argv)>3 else 0
for a in range(1,amax+1):
  for b in range(a,amax+1):
    for L in range(Lmin,Lmax+1):
      t=time.time()
      r=min_core(a,b,L,verbose=False)
      c,(sd,full)=r
      print(a,b,L,"n=%d"%(3+a+b+L),"core",c,"seed",sd if c>2 else '', "%.1fs"%(time.time()-t),flush=True)
