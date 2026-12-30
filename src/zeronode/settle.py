"""Settle single edges with the CP-SAT solver if present. Input lines: two bracket strings (the two sides of the edge). python3 settle.py FILE"""
import sys
from ortools.sat.python import cp_model
from multiprocessing import Pool
def adj(k):
    a=[]
    def add(s,p):
        st=[]; r=None
        for c in s:
            if c=='(':
                i=len(a); a.append([]); q=st[-1] if st else p
                if q is not None: a[q].append(i); a[i].append(q)
                r=i if r is None else r; st.append(i)
            else: st.pop()
        return r
    x=add(k[0],None); y=add(k[1],x); return a,x,y
def run(k):
    a,x,y=adj(k); n=len(a); m=cp_model.CpModel(); f=[m.new_int_var(0,n-1,'') for _ in a]; m.add_all_different(f); d=[]
    for v in range(n):
        for w in a[v]:
            if v<w: l=m.new_int_var(1,n-1,''); m.add_abs_equality(l,f[v]-f[w]); d.append(l)
    m.add_all_different(d); m.add(f[x]==0); m.add(f[y]==n-1); s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=40; s.parameters.num_workers=1; r=s.solve(m)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        g=[s.value(z) for z in f]; assert sorted(g)==list(range(n)) and sorted(abs(g[v]-g[w]) for v in range(n) for w in a[v] if v<w)==list(range(1,n)); return k,'yes'
    return k,'NO' if r==cp_model.INFEASIBLE else 'open'
if __name__=='__main__':
    L=[tuple(l.split()[:2]) for l in open(sys.argv[1])]
    with Pool(4) as p:
        for k,r in p.imap_unordered(run,L): print(r,*k,flush=True)
