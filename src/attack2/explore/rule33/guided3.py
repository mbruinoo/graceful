# guided3.py -- rule-33 SAT (../../f33sat/f33sat.py) for S(K,2,M): centre label fixed, some hub labels REQUIRED,
# every hub label in REQUIRED or in the window [LO,HI].  Labels 0..m.
# usage: guided3.py K M CENTRE "required hubs" LO HI      env TIMEOUT
import sys, os
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..','..','f33sat'))
import f33sat
from pysat.solvers import Cadical153
K,M,C=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); REQ=list(map(int,sys.argv[4].split())); LO,HI=int(sys.argv[5]),int(sys.argv[6])
n,E=f33sat.tree(['stems',K,2,M]); m=n-1
mids=[1+s*(2+M) for s in range(K)]; hubs=[v+1 for v in mids]
X=lambda v,l: 1+v*n+l
extra=[[X(0,C)]]
for v in hubs: extra+= [[-X(v,l)] for l in range(n) if l not in REQ and not LO<=l<=HI]
for l in REQ: extra.append([X(v,l) for v in hubs])
class Guided(Cadical153):
    def __init__(s,*a,**k):
        super().__init__(*a,**k)
        for c in extra: s.add_clause(c)
f33sat.Cadical153=Guided
r,lab=f33sat.solve(n,E,True,float(os.environ.get('TIMEOUT','0')) or None,sym=True)
if r:
    f33sat.check(n,E,lab,True); print('FOUND stems %d 2 %d n=%d labels %s'%(K,M,n,' '.join(map(str,lab))),flush=True)
else: print('NONE' if r is False else 'UNDECIDED','stems',K,2,M,sys.argv[3:],flush=True)
