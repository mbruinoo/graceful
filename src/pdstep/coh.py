# coh.py N KINDS [seconds]: a coherent system to size N: one PD line per pair (T, v), every chosen line stepping back (KINDS of steps) to a chosen line, as few bases as possible.
# Stars, and paths (v of degree 2) unless KINDS has a 2, are free bases, but still get one line each. CP-SAT; prints the bases it needs, and the proven lower bound on their number.
import sys
from ortools.sat.python import cp_model
N=int(sys.argv[1]);K=sys.argv[2];sec=float(sys.argv[3]) if len(sys.argv)>3 else 60
M=cp_model.CpModel();X={};B={};name={};T={}
for m in range(4,N+1):
    t=[l.split() for l in open(f'out/t{m}.txt')]; per={}
    R=[l.split() for l in open(f'out/g{m}.txt')]
    for i in range(len(R)): X[m,i]=M.NewBoolVar('')
    for i,w in enumerate(R):
        ti=int(w[0]);x=X[m,i];per.setdefault(ti,[]).append((x,[X[int(a),int(b)] for a,b,k in (e.split(':') for e in w[2:]) if k in K]))
    for ti,L in per.items():
        s,D=t[ti][:2];D=int(D);free=(D==2 and '2' not in K) or D==m-1
        M.AddExactlyOne([x for x,_ in L])
        if free: continue
        b=B[m,ti]=M.NewBoolVar('');name[m,ti]=s
        for x,p in L: M.AddBoolOr([x.Not(),b]+p)
M.Minimize(sum(B.values()))
S=cp_model.CpSolver();S.parameters.max_time_in_seconds=sec;S.parameters.num_workers=int(__import__('os').environ.get('W','2'))
r=S.Solve(M);print('N',N,'kinds',K,S.StatusName(r),'pairs',len(T) or sum(1 for _ in B),'bases',S.ObjectiveValue(),'bound',S.BestObjectiveBound(),'time %.0f'%S.WallTime())
c={}
for k,b in B.items():
    if S.Value(b): c.setdefault(k[0],[]).append(name[k])
for m in c: print(' ',m,len(c[m]),*c[m][:8])
