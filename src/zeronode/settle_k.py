"""Exact answer (CP-SAT) for the "H" lines of klong. python3 settle_k.py file... [-t seconds] : prints NO / UNKNOWN lines and counts by non-leaf nodes."""
import sys,collections
from ortools.sat.python import cp_model
def answer(n,par,fix,sec):
    m=cp_model.CpModel(); f=[m.NewIntVar(0,n-1,'') for _ in range(n)]; L=[m.NewIntVar(1,n-1,'') for _ in par]
    m.AddAllDifferent(f); m.AddAllDifferent(L)
    for i,(p,l) in enumerate(zip(par,L)): m.AddAbsEquality(l,f[i+1]-f[p])
    for v,x in fix: m.Add(f[v]==x)
    s=cp_model.CpSolver(); s.parameters.num_workers=4; s.parameters.max_time_in_seconds=sec; r=s.Solve(m)
    return 'NO' if r==cp_model.INFEASIBLE else 'YES' if r in (cp_model.OPTIMAL,cp_model.FEASIBLE) else 'UNKNOWN'
if __name__=='__main__':
    sec=30; a=sys.argv[1:]
    if '-t' in a: i=a.index('-t'); sec=float(a[i+1]); del a[i:i+2]
    c=collections.Counter()
    for fn in a:
        for l in open(fn):
            if l[0]!='H': continue
            h,p,fx=l.split('|'); n=int(h.split()[1]); nl=int(h.split()[2])
            r=answer(n,list(map(int,p.split())),[tuple(map(int,x.split('='))) for x in fx.split()],sec)
            c[(nl,r)]+=1
            if r!='YES': print(r,l.strip(),flush=True)
    print('by (non-leaf nodes, answer):',dict(sorted(c.items())))
