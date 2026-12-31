"""planted: a few hubs own a whole kind of kid (and of grandkid), so throwing them out spoils the kid families."""
import random,time
from lemma1 import *
def build(seed,depth,hubs,special):
    rng=random.Random(seed); ch={}; n=[0]
    def new(spec):
        v=n[0]; n[0]+=1; ch[v]=[new(c) for c in spec(rng)]; return v
    leaf=lambda r:[]
    def node(lo,hi,sub): return lambda r:[sub]*r.randint(lo,hi)
    gk=node(1,2,leaf)
    roots=[]
    for i in range(hubs):
        if i<special:
            sk = node(8,10,node(6,7,leaf)) if depth==4 else node(6,7,leaf)
            roots.append(new(node(40,50,sk)))
        else:
            k = node(1,2,gk) if depth==4 else gk
            roots.append(new(node(2,4,k)))
    return ch,roots,n[0]
t0=time.time()
for depth,hubs,special,T in ((3,120,2,12),(3,200,3,16),(3,300,4,16),(4,120,2,12),(4,200,3,16),(4,300,3,20)):
    for seed in range(2):
        if time.time()-t0>130: raise SystemExit
        ch,roots,n=build(seed,depth,hubs,special); t=time.time()
        a=Sim(ch,roots,T,8.0,4.0); res=a.run(maxit=100); fam,w=check(a)
        b=Sim(ch,roots,T,8.0,4.0,repair=False); b.run(); f2,w2=check(b)
        sp=sum(1 for k,F in b.order if F and b.core[k][1] and b.spoiled(k,F))
        print(f"depth={depth} hubs={hubs} special={special} seed={seed} n={n} (repairs,Vchanged)={res} cores={a.ncores} Z={a.Z} stuck={a.stuck} fams={fam} worst/(L*S)={w/4:.2f} | no repair: spoiled={sp} worst/(L*S)={w2/4:.2f} {time.time()-t:.1f}s",flush=True)
