import json,sys
from lib import *
base='/home/user/graceful/src/attack2/explore/stems3/'
tot=0;fail=0
Mextra=int(sys.argv[1]) if len(sys.argv)>1 else 40
cov={}
for f in ['A3','A4','A3q1']:
    for line in open(base+'certs_%s.jsonl'%f):
        d=json.loads(line)
        J,A,q,tau,beta=d['J'],d['A'],d['q'],d['tau'],d['beta']
        stems=[(c[0],[tuple(x) for x in c[1]],c[2]) for c in d['core']]
        h=hyp_check(J,A,q,tau,beta,stems)
        if h: print('HYPFAIL',f,J,A,q,h); fail+=1; continue
        for M in range(q,q+Mextra+1):
            e,m=build(J,A,q,tau,beta,stems,M)
            r=direct_check(e,m,J,A,M)
            tot+=1
            if r: print('FAIL',f,J,M,r); fail+=1
        cov.setdefault((f,A,q),[]).append(J)
print('checked',tot,'trees; failures',fail)
for k,v in cov.items(): print(k,'J in',sorted(set(v)))
