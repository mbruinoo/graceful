import sys,random,time
from attack import *
T0=time.time()
kinds=['star','path','random','spider2','stars','broom','binary']; laws=['equal','pareto','scales','zero_most','sorted']
for mode in ['normal','reversed','nosigns','noorder']:
    M={}; cnt=0; S0=0
    for N in (8,30,100,300):
        for kind in kinds:
            for law in laws:
                for sd,avg in ((1,2),(2,20)):
                    if time.time()-T0>600: break
                    rng=random.Random(N*sd+len(law)); par=tree(N,kind,rng); lv=counts(par,law,rng,avg)
                    r=run(par,lv,mode,sd); cnt+=1
                    if r.get('S0'): S0+=1; continue
                    for key in ('diff_leaf','diff_node','cross','lone','ident','start','ctbal','err','K','rounds','Delta_ok'):
                        if key!='ident' or r['om']>0: M[key]=max(M.get(key,0),r[key])
    print(mode,'runs',cnt,'S=0:',S0,{k:round(float(v),2) for k,v in M.items()},flush=True)
