import sys, time
sys.dont_write_bytecode = True
from exh import search
from ww import valid, split_ok
# sanity: blocks found are valid; Lemma N for small m
for m in range(0, 6):
    for k in range(1, 2*m + 4):
        t=time.time(); r = search(m, k)
        if r is not None: assert valid(m, r)
        print(m, k, 'SAT' if r else 'UNSAT', round(time.time()-t,2), flush=True)
