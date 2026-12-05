import json,random
from lib import *
base='/home/user/graceful/src/attack2/explore/stems3/'
random.seed(1)
rej=0;tot=0;hyp_only=0
for f in ['A3','A4','A3q1']:
  for line in open(base+'certs_%s.jsonl'%f):
    d=json.loads(line); J,A,q,tau,beta=d['J'],d['A'],d['q'],d['tau'],d['beta']
    st=[(c[0],[tuple(x) for x in c[1]],c[2]) for c in d['core']]
    for _ in range(5):
        i,j=random.sample(range(J),2)
        s2=list(st); s2[i]=(st[i][0],st[i][1],st[j][2]); s2[j]=(st[j][0],st[j][1],st[i][2])
        h=hyp_check(J,A,q,tau,beta,s2)
        M=q+3
        e,m=build(J,A,q,tau,beta,s2,M); r=direct_check(e,m,J,A,M)
        tot+=1
        if h and r: rej+=1
        elif h and not r: print('hyp rejects but tree fine',f,J)
        elif not h and r: print('SOUNDNESS BUG')
print('delta-swap controls',tot,'both reject',rej)
# (O) violation control: swap path c1<->c3 in A3 certs when K/T/B stay (T set unchanged, K changes) -> expect rejection by both
