import sys,random
from weave import *
def run(name,S,k,cfg):
    H=len(S)-1
    print(name,end=': ',flush=True)
    try: build(S,H,k,cfg)
    except NoPlan as e: print('NO PLAN',e,flush=True)
def wts(m,kind,seed=0):
    r=random.Random(seed)
    if kind=='eq': return [1]*m
    w=[r.uniform(1,5) for _ in range(m)];w[0]=1;w[1]=5;r.shuffle(w);return w
exec(open(sys.argv[1]).read())
