# block23.py M : block of a legs of 2 and b legs of 3 on q (q on slot 0, slots 1..t taken, slots t+1..t+M, lengths 1..M, M = 2a+3b).  Exact: largest t with a filling,
# and whether every smaller t has one too.
import sys; from ortools.sat.python import cp_model
from concurrent.futures import ProcessPoolExecutor
def fill(a,b,t,limit=20):
    M=2*a+3*b; m=cp_model.CpModel(); S=range(t+1,t+M+1); cs={s:[] for s in S}; cl={l:[] for l in range(1,M+1)}; A=[];B=[];V={}
    for x in S:
        if x>M: continue
        for y in S:
            d=abs(x-y)
            if d in (0,x) or d>M: continue
            v=m.NewBoolVar(''); A.append(v); V[x,y]=v
            for k in (x,y): cs[k].append(v)
            for l in (x,d): cl[l].append(v)
            if b:
                for z in S:
                    e=abs(y-z)
                    if z in (x,y) or e in (x,d) or e>M: continue
                    v=m.NewBoolVar(''); B.append(v); V[x,y,z]=v
                    for k in (x,y,z): cs[k].append(v)
                    for l in (x,d,e): cl[l].append(v)
    if not all(cs.values()) or not all(cl.values()): return False
    for v in list(cs.values())+list(cl.values()): m.AddExactlyOne(v)
    m.Add(sum(A)==a)
    s=cp_model.CpSolver(); s.parameters.num_workers=1; s.parameters.max_time_in_seconds=limit; r=s.Solve(m)
    if r in (2,4): return [k for k,v in V.items() if s.Value(v)]
    return False if r==3 else None
def go(p):
    a,b=p; M=2*a+3*b; r=''.join('y' if f else '.' if f is False else '?' for f in (fill(a,b,t,6) for t in range(0,min(M,a+2*b+2))))
    return a,b,r
if __name__=='__main__':
    top=int(sys.argv[1]); J=sorted([(a,b) for b in range(0,7) for a in range(0,10) if 4<=2*a+3*b<=top],key=lambda p:2*p[0]+3*p[1])
    with ProcessPoolExecutor(4) as ex:
        for x in ex.map(go,J): print('legs of 2: %d, of 3: %d   t=0.. %s'%x,flush=True)
