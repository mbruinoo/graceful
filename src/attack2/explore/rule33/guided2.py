# guided2.py -- rule-33 SAT (../../f33sat/f33sat.py) for S(K,2,M) with the centre label and the SET of hub labels fixed,
# and optionally the set of mid labels.  Labels 0..m.  Negative numbers count from the top: -k means m-k.
# usage: guided2.py K M CENTRE "h1 h2 ..." ["mid1 mid2 ..."]      env TIMEOUT
import sys, os
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..','..','f33sat'))
import f33sat
from pysat.solvers import Cadical153
K,M=int(sys.argv[1]),int(sys.argv[2]); n,E=f33sat.tree(['stems',K,2,M]); m=n-1
fix=lambda s: [ (m+int(x)) if (x.startswith('-')) else int(x) for x in s.split()]
C=fix(sys.argv[3])[0]; HS=set(fix(sys.argv[4])); MS=set(fix(sys.argv[5])) if len(sys.argv)>5 else None
mids=[1+s*(2+M) for s in range(K)]; hubs=[v+1 for v in mids]
X=lambda v,l: 1+v*n+l
extra=[[X(0,C)]]
for v in hubs: extra+= [[-X(v,l)] for l in range(n) if l not in HS]
if MS:
    for v in mids: extra+= [[-X(v,l)] for l in range(n) if l not in MS]
class Guided(Cadical153):
    def __init__(s,*a,**k):
        super().__init__(*a,**k)
        for c in extra: s.add_clause(c)
f33sat.Cadical153=Guided
r,lab=f33sat.solve(n,E,True,float(os.environ.get('TIMEOUT','0')) or None,sym=True)
if r:
    f33sat.check(n,E,lab,True); print('FOUND stems %d 2 %d n=%d labels %s'%(K,M,n,' '.join(map(str,lab))),flush=True)
else: print('NONE' if r is False else 'UNDECIDED','stems',K,2,M,sys.argv[3:],flush=True)
