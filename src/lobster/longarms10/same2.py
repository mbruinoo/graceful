from same import *
import time
def run2(q, r, mirror, seed, H, pool, keep):
    for o in run(q, r, mirror, seed, H, pool, keep): pass
    return run(q, r, mirror, seed, H, pool, keep)
for seed in (1,2,3):
    print('seed',seed,'q 1/3 w .002 mirror 0 H 10 pool 60 keep 20', *run(1/3,.002,False,seed,10,60,20), flush=True)
    print('seed',seed,'q 1/8 w .002 mirror 0 H 10', *run(1/8,.002,False,seed,10,60,20), flush=True)
