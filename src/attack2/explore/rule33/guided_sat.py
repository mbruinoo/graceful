# guided_sat.py -- ../../f33sat/f33sat.py (rule 33 SAT search), with the label domains of some vertices restricted
# in the spirit of README section 20 (centre near an end, mids near the other end, hubs low).
# usage: guided_sat.py K A M CENTRE MIDLO MIDHI HUBLO HUBHI     (labels 0..m; ranges inclusive; -1 = no restriction)
# env TIMEOUT seconds.  A FOUND is re-checked by f33sat.check (lib.replay + verify_rule.obeys 33).
import sys, os
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..','..','f33sat'))
import f33sat
from pysat.solvers import Cadical153
K,A,M,C,mlo,mhi,hlo,hhi=map(int,sys.argv[1:9]); assert A==2
n,E=f33sat.tree(['stems',K,A,M]); m=n-1
mids=[1+s*(A+M) for s in range(K)]; hubs=[v+1 for v in mids]
X=lambda v,l: 1+v*n+l             # f33sat numbering: x[v][l] are the first n*n variables
extra=[]
if C>=0: extra.append([X(0,C)])
if mlo>=0:
    for v in mids:
        for l in range(n):
            if not mlo<=l<=mhi: extra.append([-X(v,l)])
if hlo>=0:
    for v in hubs:
        for l in range(n):
            if not hlo<=l<=hhi: extra.append([-X(v,l)])
class Guided(Cadical153):
    def __init__(s,*a,**k):
        super().__init__(*a,**k)
        for c in extra: s.add_clause(c)
f33sat.Cadical153=Guided
to=float(os.environ.get('TIMEOUT','0')) or None
r,lab=f33sat.solve(n,E,True,to,sym=True)
if r:
    f33sat.check(n,E,lab,True); print('FOUND stems %d %d %d n=%d labels %s'%(K,A,M,n,' '.join(map(str,lab))),flush=True)
else: print('NONE' if r is False else 'UNDECIDED','stems',K,A,M,'guide',sys.argv[4:9],flush=True)
