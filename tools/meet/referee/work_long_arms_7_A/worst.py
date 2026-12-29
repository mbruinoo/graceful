# Referee A: worst-margin corner of c10 at n = 210,000, colour imbalance near Theorem A's n/2000.
import random, time, cert
from build import *
inner,_=cert.load(); best=(9,)
for cell,T in random.Random(3).sample(inner,len(inner)):
    for p in cell:
        r=cert.solve(T,cert.sh(p[0],p[1]),p[2])
        if r[0]<best[0]: best=(r[0],T,p)
    if best[0]<0.0015626: break
mu,T,p=best; L=209999; rng=random.Random(11); t0=time.time()
n,E,D,mu=build(T,cert.sh(p[0],p[1]),p[2],L,3,0.94,rng)
print('corner',p,'margin %.6f n=%d E=%d (n/2000=%d) Delta=%.1f: built and tested, %.0f s'%(mu,n,E,n//2000,D,time.time()-t0))
