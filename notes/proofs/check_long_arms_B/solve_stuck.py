"""the three requests the labeller gave up on in the sweeps, solved with more attempts"""
import random,time
from common import *
import pieces
def attempt(word,p,q,seed):
    random.seed(seed); pieces._cache.clear()
    try: return pieces.stretch_lab(word,p,q,depth=1)
    except pieces.Stuck: return None
for w,p,q in [("00312120033100310032213100200100130033002002113313103",4,31),
              ("0100113321101001032103121312113",19,32),("1200202032202002002100220032222",15,33)]:
    word=list(map(int,w)); nodes,edges,sp=build_stretch(word,0); c=counts(nodes,colouring(nodes,edges,0))
    t=time.time()
    for seed in range(400):
        random.seed(seed); pieces._cache.clear()
        try: r=pieces.stretch_lab(word,p,q)
        except pieces.Stuck: r=None
        if r: check_alpha(nodes,edges,r); assert r[sp[0]]==p and r[sp[-1]]==q; print('solved',len(nodes),'nodes',c,p,q,'seed',seed,f'{time.time()-t:.0f}s',flush=True); break
        if time.time()-t>150: print('NOT solved',len(nodes),c,p,q); break
