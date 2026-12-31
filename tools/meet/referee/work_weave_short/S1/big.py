from l11 import *
def bigF(flip):
    # branch node of degree 1001: 991 long stretches, 10 short legs of 2 edges to leaves inside the cluster
    E,n,ext=spider([2]*10,991)
    Fc=F(); Fc.cluster(E,n,ext,0)
    for i in range(990): Fc.cluster([],1,{0:1},flip)
    return Fc
import sys
flip=int(sys.argv[1]); c=int(sys.argv[2]); seed=int(sys.argv[3])
Fc=bigF(flip); Fc.check()
t=time.time()
try:
    info=run(Fc,seed,c=c)
    print("OK   K=%d c=%d flip=%d maxdeg %d"%(K,c,flip,max(Fc.deg(v) for v in range(Fc.n))),info,round(time.time()-t,1))
except Exception as e:
    print("FAIL K=%d c=%d flip=%d"%(K,c,flip),type(e).__name__,str(e.args)[:200],round(time.time()-t,1))
