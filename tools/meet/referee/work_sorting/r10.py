import sys
from weave import *
def run(name,S,H,k,cfg):
    print(name,end=': ',flush=True)
    try: build(S,H,k,dict(cfg,thm=10,mode=cfg.get('mode','keep')))
    except NoPlan as e: print('NO PLAN',e,flush=True)
def two3(par): return [(0,1,par[0]),(0,2,par[1]),(0,3,par[2]),(1,4,par[3]),(1,5,par[4])]
exec(open(sys.argv[1]).read())
