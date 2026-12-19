# Candidate (helm session, 19 Dec): every (tree, leaf) has a graceful line from which the leaf peels (remove, close the
# gap, still graceful) with the leaf's bracket length d in {1, 2, n-1}.  Peel rule: every other bracket is longer than d
# iff it passes over the leaf's slot.  CP-SAT per (tree, leaf, d); a pair with all three d INFEASIBLE kills it.
#   python3 peel12n.py N TREES TL [seed]     random Pruefer trees on N vertices, every leaf
import sys,random,networkx as nx
from ortools.sat.python import cp_model
N,TR,TL=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); random.seed(int(sys.argv[4]) if len(sys.argv)>4 else 1)
def solve(E,n,leaf,par,d,allowed=None):
    M=cp_model.CpModel(); p=[M.NewIntVar(0,n-1,'p%d'%v) for v in range(n)]; M.AddAllDifferent(p); L=[]
    for (a,b) in E:
        df=M.NewIntVar(-(n-1),n-1,''); M.Add(df==p[a]-p[b]); l=M.NewIntVar(1,n-1,''); M.AddAbsEquality(l,df); L.append(l)
        if {a,b}=={leaf,par}: M.Add(l==d); continue
        lo=M.NewIntVar(0,n-1,''); hi=M.NewIntVar(0,n-1,''); M.AddMinEquality(lo,[p[a],p[b]]); M.AddMaxEquality(hi,[p[a],p[b]])
        over=M.NewBoolVar(''); b1=M.NewBoolVar(''); b2=M.NewBoolVar('')
        M.Add(lo<p[leaf]).OnlyEnforceIf(b1); M.Add(lo>p[leaf]).OnlyEnforceIf(b1.Not())
        M.Add(hi>p[leaf]).OnlyEnforceIf(b2); M.Add(hi<p[leaf]).OnlyEnforceIf(b2.Not())
        M.AddBoolAnd([b1,b2]).OnlyEnforceIf(over); M.AddBoolOr([b1.Not(),b2.Not()]).OnlyEnforceIf(over.Not())
        M.Add(l>d).OnlyEnforceIf(over); M.Add(l<d).OnlyEnforceIf(over.Not())
    M.AddAllDifferent(L)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=TL; s.parameters.num_workers=4
    r=s.Solve(M); return 'yes' if r in (cp_model.OPTIMAL,cp_model.FEASIBLE) else ('no' if r==cp_model.INFEASIBLE else '?')
cnt={'1':0,'2':0,'top':0}; pairs=dead=unk=0
for t in range(TR):
    T=nx.from_prufer_sequence([random.randrange(N) for _ in range(N-2)]); E=list(T.edges())
    for leaf in [v for v in T if T.degree(v)==1]:
        par=next(iter(T[leaf])); pairs+=1; res={}
        for name,d in (('top',N-1),('1',1),('2',2)):
            res[name]=solve(E,N,leaf,par,d)
            if res[name]=='yes': cnt[name]+=1
        if 'yes' not in res.values():
            if '?' in res.values(): unk+=1; print('undecided',res,E,leaf,flush=True)
            else: dead+=1; print('KILLED: no peel with d in {1,2,n-1}:',E,'leaf',leaf,flush=True)
    print('n=%d trees %d pairs %d: d=1 %d, d=2 %d, d=n-1 %d; none of the three: %d refuted, %d undecided'%(N,t+1,pairs,cnt['1'],cnt['2'],cnt['top'],dead,unk),flush=True)
