"""Which debts can EVERY rest owe? Reads dumps of ./chain n file. Least number of debts so that each rest can owe one."""
import sys
import numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
S=sys.argv[1]
for n in map(int,sys.argv[2:]):
    by={}
    for l in open(f'{S}/d{n}'):
        p=l.split(); by.setdefault(int(p[0]),[]).append((tuple(map(int,p[1:4])),frozenset(p[4:])))
    for k in sorted(by):
        U=sorted(set().union(*[s for _,s in by[k]])); ix={u:i for i,u in enumerate(U)}
        best=max(by[k],key=lambda t:len(t[1])); 
        maxi=list({s for _,s in by[k]})
        A=np.zeros((len(U),len(maxi)))
        for j,s in enumerate(maxi):
            for u in s:A[ix[u],j]=1
        r=milp(np.ones(len(maxi)),constraints=LinearConstraint(A,1,np.inf),integrality=1,bounds=Bounds(0,1),options=dict(time_limit=15))
        M=[i for i in range(n) if best[0][0]>>i&1]
        print(f'n {n} k {k} rest {n-k-1} rests {len(U)} debts {len(by[k])} best debt: numbers {M} centre {best[0][1]} joint {best[0][2]} owed by {len(best[1])}; least cover {None if r.x is None else round(sum(r.x))} {"" if r.status==0 else "(upper bound)"}',flush=True)
