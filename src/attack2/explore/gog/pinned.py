import sys, itertools
from collections import defaultdict
sys.argv=[sys.argv[0],'0']
exec(open('levels.py').read().split("level={")[0])
def enc(A,v,p,u):
    return '('+('*' if v==u else '')+''.join(sorted(enc(A,w,v,u) for w in A[v] if w!=p))+')'
for m in range(3,int(sys.argv[2]) if len(sys.argv)>2 else 10):
    zero=set(); ok=set(); allx=set(); trip=set()
    for pos in all_graceful(m):
        A=defaultdict(list)
        for i,p in enumerate(pos): A[p].append(p+i+1); A[p+i+1].append(p)
        leaves=[v for v in range(m+1) if len(A[v])==1]
        for x in range(m+1):
            for u in leaves:
                if u!=x: trip.add(enc(A,x,-1,u))
        for u in leaves:
            if u!=0:
                k=enc(A,0,-1,u); zero.add(k)
                if remove(pos,{u}) is not None: ok.add(k)
    bad=sorted(zero-ok)
    print('m',m,'triples',len(trip),'with 0 possible at x',len(zero),'pinned-L ok',len(ok),'fail',len(bad),flush=True)
    for b in bad[:6]: print('    ',b)
