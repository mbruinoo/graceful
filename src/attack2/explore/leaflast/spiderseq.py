# Spiders, centre at 0, one leg at a time: start from the zigzag on the shortest leg; for each next leg (increasing
# length) keep the labelling found so far FIXED up to opening gaps, and ask CP-SAT only for where the new leg's labels go.
# Greedy: the first insert found is kept (seeded restarts if a later insert is impossible).
#   python3 spiderseq.py TL rand K N CNT     |    python3 spiderseq.py TL legs...
import sys,time,random
from ortools.sat.python import cp_model
TL=float(sys.argv[1]); a=sys.argv[2:]
def insert(f,L,seed):
    """f: list of leg label lists (centre 0 implicit), labels 0..m.  Insert a path of L vertices at 0."""
    m=sum(len(l) for l in f); M=m+L; md=cp_model.CpModel()
    old=sorted(v for l in f for v in l)                       # 1..m
    y=[md.NewIntVar(1,M,'') for _ in range(L)]                # new leg labels, y[0] adjacent to centre
    # new label of old label v = v + #(new labels below it); order var: pos[v] strictly increasing, all distinct from y
    p={0:0}
    for v in old: p[v]=md.NewIntVar(1,M,'')
    for u,v in zip(old,old[1:]): md.Add(p[u]<p[v])
    md.AddAllDifferent(y+[p[v] for v in old])
    d=[]
    for l in f:
        prev=0
        for v in l:
            e=md.NewIntVar(1,M,''); md.AddAbsEquality(e,(p[v]-p[prev]) if prev else p[v]); d.append(e); prev=v
    d.append(y[0])
    for i in range(1,L): e=md.NewIntVar(1,M,''); md.AddAbsEquality(e,y[i]-y[i-1]); d.append(e)
    md.AddAllDifferent(d)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=TL; s.parameters.num_workers=2; s.parameters.random_seed=seed
    r=s.Solve(md)
    if r not in (cp_model.OPTIMAL,cp_model.FEASIBLE): return ('no' if r==cp_model.INFEASIBLE else '?'),None
    return 'yes',[[s.Value(p[v]) for v in l] for l in f]+[[s.Value(v) for v in y]]
def run(legs,tries=3):
    legs=sorted(legs); k=legs[0]; res='?'
    for seed in range(tries):
        f=[[(k-i//2) if i%2==0 else (i+1)//2 for i in range(k)]]; ok=True
        for L in legs[1:]:
            r,g=insert(f,L,seed)
            if r!='yes': ok=False; res='%s at leg %d (try %d)'%(r,L,seed); break
            f=g
        if ok:
            lab=[v for l in f for v in l]; n=len(lab)+1; assert sorted(lab)==list(range(1,n))
            ds=[]; 
            for l in f:
                prev=0
                for v in l: ds.append(abs(v-prev)); prev=v
            assert sorted(ds)==list(range(1,n)); return 'yes (try %d)'%seed
    return res
if a[0]=='rand':
    K,N,C=int(a[1]),int(a[2]),int(a[3]); random.seed(1); cnt={}
    for _ in range(C):
        cuts=sorted(random.sample(range(1,N-1),K-1)); legs=tuple(sorted([q-p_ for p_,q in zip([0]+cuts,cuts+[N-1])],reverse=True))
        t=time.time(); r=run(legs); k=r.split()[0]; cnt[k]=cnt.get(k,0)+1; print('S%s n=%d: %s (%.0fs)'%(legs,N,r,time.time()-t),flush=True)
    print('TOTAL',cnt)
else: print(a,run([int(v) for v in a]))
