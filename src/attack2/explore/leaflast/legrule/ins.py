# Insert a leg of L vertices at the centre (label 0) of a graceful spider labelling, CP-SAT, gap-count model.
# State f: list of legs, each a list of labels from the centre outwards; labels 1..m used once; centre = 0.
# Variables: nj = number of new labels placed in old gap j (between old labels j and j+1; j = 0..m, gap m is above the top).
# Old label v -> v + sum_{j<v} nj.  New labels in gap j: p(j)+1 .. p(j)+nj.  Leg y[0..L-1], y[0] adjacent to centre.
import sys,random
from ortools.sat.python import cp_model
def zig(c): return [[(c-i//2) if i%2==0 else (i+1)//2 for i in range(c)]]
def check(f):
    lab=sorted(v for l in f for v in l); m=len(lab); assert lab==list(range(1,m+1)),lab
    ds=[]
    for l in f:
        prev=0
        for v in l: ds.append(abs(v-prev)); prev=v
    assert sorted(ds)==list(range(1,m+1)),sorted(ds); return True
def insert(f,L,TL=20,seed=0,maxblocks=None,minimize=False,gaps=None,extra=None,workers=2):
    m=sum(len(l) for l in f); M=m+L; md=cp_model.CpModel()
    n=[md.NewIntVar(0,L,'n%d'%j) for j in range(m+1)]; md.Add(sum(n)==L)
    if gaps is not None:
        for j in range(m+1):
            if j not in gaps: md.Add(n[j]==0)
    used=[md.NewBoolVar('') for j in range(m+1)]
    for j in range(m+1): md.Add(n[j]>=1).OnlyEnforceIf(used[j]); md.Add(n[j]==0).OnlyEnforceIf(used[j].Not())
    if maxblocks is not None: md.Add(sum(used)<=maxblocks)
    pos=[0]*(m+2); acc=0
    for v in range(1,m+1): acc=acc+n[v-1]; pos[v]=v+acc     # linear expressions
    y=[md.NewIntVar(1,M,'') for _ in range(L)]
    # y's must be exactly the new labels: all different from each other and from old positions
    pv=[md.NewIntVar(1,M,'') for v in range(1,m+1)]
    for v in range(1,m+1): md.Add(pv[v-1]==pos[v])
    md.AddAllDifferent(y+pv)
    d=[]
    for l in f:
        prev=0
        for v in l:
            a,b=min(prev,v),max(prev,v)
            d.append((pos[b]-pos[a]) if a else pos[b])   # linear, positive
            prev=v
    d.append(y[0])
    for i in range(1,L): e=md.NewIntVar(1,M,''); md.AddAbsEquality(e,y[i]-y[i-1]); d.append(e)
    dv=[]
    for e in d:
        if isinstance(e,cp_model.IntVar): dv.append(e)
        else: w=md.NewIntVar(1,M,''); md.Add(w==e); dv.append(w)
    md.AddAllDifferent(dv)
    if extra: extra(md,n,y,pos,M)
    if minimize: md.Minimize(sum(used))
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=TL; s.parameters.num_workers=workers; s.parameters.random_seed=seed
    r=s.Solve(md)
    if r not in (cp_model.OPTIMAL,cp_model.FEASIBLE): return ('no' if r==cp_model.INFEASIBLE else '?'),None,None
    nn=[s.Value(x) for x in n]; P={0:0}; acc=0
    for v in range(1,m+1): acc+=nn[v-1]; P[v]=v+acc
    g=[[P[v] for v in l] for l in f]+[[s.Value(v) for v in y]]
    check(g); return ('opt' if r==cp_model.OPTIMAL else 'yes'),g,nn
def blocks(nn): return [(j,x) for j,x in enumerate(nn) if x]
def randlegs(K,N,rng):
    cuts=sorted(rng.sample(range(1,N-1),K-1)); return sorted(q-p for p,q in zip([0]+cuts,cuts+[N-1]))
