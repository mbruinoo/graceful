"""PENDANT.md part 7: a window of 3 stages for one node with 4 neighbours and two leafy ends, w=3^k, found by a solver.
usage: window_small.py k seconds outfile most_joins"""
import sys,json
from ortools.sat.python import cp_model
k=int(sys.argv[1]);w=3**k;q=(w-1)//2
r=[-1,2,-1];D=[w-1,w-1,w];W=[w,w-2,w,w];o=[q,q-1,q]
m=cp_model.CpModel();J=[];x=[{} for _ in r]
R=lambda n:range(n)
S=[{} for _ in r]
for i in range(3):
    for p in R(W[i]):
        for t in R(W[i+1]):
            if o[i]<=p+t<o[i]+D[i]: v=m.NewBoolVar('');x[i][p,t]=v;S[i].setdefault(p+t,[]).append(v)
    for s,l in S[i].items(): m.AddExactlyOne(l)
    assert len(S[i])==D[i]
for i in range(4):
    for p in R(W[i]):
        up=[v for (a,b),v in x[i-1].items() if b==p] if i else []; dn=[v for (a,b),v in x[i].items() if a==p] if i<3 else []
        sp=i<3 and p==o[i]
        if i==0: m.Add(sum(dn)==(0 if sp else 1))
        elif i==3: m.Add(sum(up)==1)
        elif sp: m.Add(sum(up)==1);m.Add(sum(dn)==1+r[i])
        else: j=m.NewBoolVar('');J.append(j);m.Add(sum(up)+sum(dn)==2);m.Add(sum(up)<=1+j)
m.Add(sum(J)<=int(sys.argv[4]))
s=cp_model.CpSolver();s.parameters.max_time_in_seconds=float(sys.argv[2]);s.parameters.num_workers=1
st=s.Solve(m);print(k,s.StatusName(st))
if st in(2,4): json.dump([[e for e,v in x[i].items() if s.Value(v)] for i in range(3)],open(sys.argv[3],'w'))
