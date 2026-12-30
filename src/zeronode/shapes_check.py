"""Check the two written rules of the write-up against a solver that knows nothing of them (CP-SAT). python3 shapes_check.py [MAXa]"""
import sys
from ortools.sat.python import cp_model
def longest(E, uv):  # tree as edge list; can edge uv be the longest?
    n=len(E)+1; m=cp_model.CpModel(); f=[m.NewIntVar(0,n-1,'') for _ in range(n)]; L=[m.NewIntVar(1,n-1,'') for _ in E]
    m.AddAllDifferent(f); m.AddAllDifferent(L)
    for (a,b),l in zip(E,L): m.AddAbsEquality(l,f[a]-f[b])
    m.Add(f[uv[0]]==0); m.Add(f[uv[1]]==n-1)
    s=cp_model.CpSolver(); s.parameters.num_workers=4; s.parameters.max_time_in_seconds=60
    r=s.Solve(m); assert r!=cp_model.UNKNOWN; return r in (cp_model.OPTIMAL,cp_model.FEASIBLE)
def stars(a,b): # nodes: u=0, m=1, v=2
    E=[(0,1),(1,2)]; k=3
    for c,t in ((0,a),(2,b)):
        for _ in range(t): E.append((c,k)); k+=1
    return E
def rule_stars(a,b):
    N=a+b+2
    return any(0<=b+1-(N//y-1)<=y-1 and (y%2==0 or (b+1-(N//y-1))%2==0) for y in range(1,N) if N%y==0)
def legs(a): # u=0, m=1, legs 1-2-3 and 1-4-5
    return [(0,1),(1,2),(2,3),(1,4),(4,5)]+[(0,6+i) for i in range(a)]
rule_legs=lambda a: a%2==1 or a%5==0
MAX=int(sys.argv[1]) if len(sys.argv)>1 else 12
bad=cnt=0
for a in range(1,MAX+1):
    for b in range(1,MAX+1):
        cnt+=1; got=longest(stars(a,b),(0,1))
        if got!=rule_stars(a,b): bad+=1; print('stars differ',a,b,got)
print('two stars, centres 2 apart: a,b <=',MAX,':',cnt,'cases,',bad,'disagreements',flush=True)
bad=0
for a in range(0,3*MAX+1):
    got=longest(legs(a),(0,1))
    if got!=rule_legs(a): bad+=1; print('legs differ',a,got)
print('star and two legs of 2: a <=',3*MAX,',',bad,'disagreements')
# distance 3, middle edge: Van Bussel 2000 Thm 4.3 (Classical): possible iff a = 1 or b = 1
def three(a,b): # u=1, v=2 the middle edge; centres 0 and 3
    E=[(0,1),(1,2),(2,3)]; k=4
    for c,t in ((0,a),(3,b)):
        for _ in range(t): E.append((c,k)); k+=1
    return E
bad=sum(longest(three(a,b),(1,2))!=(a==1 or b==1) for a in range(1,MAX+1) for b in range(a,MAX+1))
print('two stars, centres 3 apart: a,b <=',MAX,',',bad,'disagreements')
