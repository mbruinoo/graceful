import random,time
from upper import *
for seed in (int(a) for a in __import__("sys").argv[1:] or (0,1,2,3)):
    rng=random.Random(seed); t=time.time()
    u,w=27,729; D=5
    grow1=[(rng.choice([3,4,5]) if seed else 3+seed, rng.randrange(2)) for _ in range(3)]
    grow2=[(rng.choice([3,4,5]), rng.randrange(2)) for _ in range(3)]
    if seed==1: grow1=[(4,1)]*3; grow2=[(4,1)]*3   # case X, d even
    if seed==2: grow1=[(5,1)]*3; grow2=[(3,0)]*3
    others=[('51',3,0,1,27),('51',5,2,0,9),('52',3,5,1,9),('52',5,5,0,3),('51',4,2,1,1)]
    s=[0,1,80,53][seed]
    a=build(False,u,w,D,0,rng,grow1,others,s)
    fixed_without_s=None
    b=build(True,u,w,D,1,rng,grow2,[],0)
    for name,(pt,sp,comps,extra) in (('first',a),('second',b)):
        arcs=sum(1 for c in comps.values() if sum(z in set(pt.row) for z in c)==2 and not any(pt.spec.get(pt.fd(z)) for z in c[:1]))
        print(seed,name,"ok: edges",pt.F,"stages",pt.stages,"special nodes",len(sp),"arcs",arcs,"longest piece",max(len(c)-1 for c in comps.values()),"5.3 edges-2s mod w:",(extra-2*s*(name=='first'))%w,flush=True)
    print("time",time.time()-t,flush=True)
