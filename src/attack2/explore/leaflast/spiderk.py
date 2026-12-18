# Spiders with any number of legs, centre at 0: zigzag on the shortest leg, then every other leg inserted whole at 0 in
# increasing order of length (each intermediate tree graceful after closing up the labels).  CP-SAT.
#   python3 spiderk.py TL legs...        one spider
#   python3 spiderk.py TL all K N        every K-leg spider with at most N vertices
#   python3 spiderk.py TL rand K N CNT   CNT random K-leg spiders with exactly N vertices
import sys,time,random
src=open('spider3g.py').read().split('def solve(')[0]
sys.argv=[sys.argv[0]]+sys.argv[1:]; a=sys.argv[2:]; sys.argv=sys.argv[:2]; exec(src)
def solvek(legs):
    legs=sorted(legs,reverse=True)                       # longest first; inserted last
    E,L=spider(legs); n=len(E)+1; V=set(range(n))
    m=cp_model.CpModel(); x={u:m.NewIntVar(0,n-1,'') for u in V}; m.AddAllDifferent(list(x.values())); m.Add(x[0]==0); grace(m,E,x,V)
    K=V; c=x
    for i in range(len(legs)-1):
        K2=K-set(L[i]); c=compress(m,c,K2,L[i]); K=K2
        if i<len(legs)-2: grace(m,E,c,K)
    k=len(L[-1]); zig=[0]+[(k-i//2) if i%2==0 else (i+1)//2 for i in range(k)]
    for i,u in enumerate([0]+L[-1]): m.Add(c[u]==zig[i])
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=TL; s.parameters.num_workers=2; r=s.Solve(m)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        f={u:s.Value(x[u]) for u in V}; assert sorted(abs(f[p]-f[q]) for p,q in E)==list(range(1,n)); return 'yes'
    return 'no' if r==cp_model.INFEASIBLE else '?'
def parts(tot,k,mx):
    if k==0:
        if tot==0: yield ()
        return
    for f in range(min(tot,mx),0,-1):
        for r in parts(tot-f,k-1,f): yield (f,)+r
if a[0]=='all':
    K,N=int(a[1]),int(a[2]); cnt={}
    for n in range(K+1,N+1):
        for legs in parts(n-1,K,n):
            t=time.time(); r=solvek(legs); cnt[r]=cnt.get(r,0)+1
            if r!='yes': print('S%s n=%d: %s (%.0fs)'%(legs,n,r,time.time()-t),flush=True)
        print('through n=%d: %s'%(n,cnt),flush=True)
elif a[0]=='rand':
    K,N,C=int(a[1]),int(a[2]),int(a[3]); random.seed(1); cnt={}
    for _ in range(C):
        cuts=sorted(random.sample(range(1,N-1),K-1)); legs=tuple(sorted([b-a_ for a_,b in zip([0]+cuts,cuts+[N-1])],reverse=True))
        t=time.time(); r=solvek(legs); cnt[r]=cnt.get(r,0)+1; print('S%s n=%d: %s (%.0fs)'%(legs,N,r,time.time()-t),flush=True)
    print('TOTAL',cnt)
else:
    legs=tuple(int(v) for v in a); print(legs,solvek(legs))
