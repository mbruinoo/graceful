import numpy as np, sys, time
from build import build
def lay(H,seed,kind):
    rng=np.random.default_rng(seed); hubs=[]
    for i in range(H):
        a=int(rng.integers(4,9)); b=int(rng.integers(16,33))
        na=int(rng.integers(3,7)) if rng.random()<.85 else 0
        nb=int(rng.integers(3,7)) if rng.random()<.85 else 0
        h=[a]*na+[b]*nb+[0]*int(rng.integers(0,4))
        hubs.append(h)
    return hubs
def show(name,hubs,**kw):
    t=time.time()
    try: r=build(hubs,**kw)
    except Exception as ex: print(name,kw,"RAISED",type(ex).__name__,ex,flush=True); return
    print(name,kw,"n=%d err=%d sqrt-n=%d"%(r['n'],r['err'],r['n']**.5),"fams",r['fams'],"W",r['W'],"theta %.2f %.2f"%tuple(r['theta']),
      "id %.1e dev5 %.1f zero %d res %.0e leafsum %.1e"%(r['identity'],r['dev5'],r['zero'],r['res'],r['leafsum']),"%.0fs"%(time.time()-t),flush=True)
def mixed(H,seed,sizes=(1,16),kids=(2,8),zero=3):
    rng=np.random.default_rng(seed)
    return [[int(rng.integers(*sizes)) for _ in range(int(rng.integers(*kids)))]+[0]*int(rng.integers(0,zero)) for i in range(H)]
