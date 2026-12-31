import time,sys
from lemma1 import *
t0=time.time()
for depth,hubs,T in ((3,60,8),(3,120,12),(3,250,20),(4,60,10),(4,120,16)):
    for seed in range(4):
        if time.time()-t0>140: sys.exit()
        ch,roots,n=build(seed,depth,hubs); t=time.time()
        a=Sim(ch,roots,T,8.0,4.0); a.Z=0
        a.state(); dims=max(len(v) for V in a.V.values() for v in V.values()) if a.V else 0
        print(f"depth={depth} hubs={hubs} T={T} seed={seed} n={n} fams={sum(1 for k,F in a.order if F)} maxdim={dims} first pass {time.time()-t:.1f}s",flush=True)
        a=Sim(ch,roots,T,8.0,4.0); res=a.run(maxit=100); fam,w=check(a)
        b=Sim(ch,roots,T,8.0,4.0,repair=False); b.run(); f2,w2=check(b)
        sp=sum(1 for k,F in b.order if F and b.spoiled(k,F))
        print(f"   repairs,Vchanged={res} cores={a.ncores} Z={a.Z}/{n} stuck={a.stuck} thrown={sum(map(len,a.thrown.values()))} fams={fam} worst/(L*S)={w/4:.2f} | no repair: spoiled={sp} worst/(L*S)={w2/4:.2f}  {time.time()-t:.1f}s",flush=True)
