"""symmetric loop-inside-X frame with a fewest-pieces objective on beta."""
import sys
sys.path.insert(0,'../window')
from symloop import symloop
from core import runs
STEPS = [(1,1),(1,-1),(1,2),(1,-2),(2,1),(2,-1)]
def obj(M, inP, y, X):
    br = []
    for (r,x),v in y.items():
        pred = [y[r-a,x-b] for a,b in STEPS if (r-a,x-b) in y]
        z = M.NewBoolVar(''); M.Add(z >= v - sum(pred)); br.append(z)
    M.Minimize(sum(br))
def show(m,t,z,b):
    P=sorted(b); out=[]; cur=None
    for p in P:
        x=b[p]
        if cur and any(p-cur[1]==a and x-cur[3]==bb for a,bb in STEPS) and (cur[4] is None or (p-cur[1],x-cur[3])==cur[4]):
            cur=[cur[0],p,cur[2],x,(p-cur[1],x-cur[3]),cur[5]+1]; out[-1]=cur
        else:
            cur=[p,p,x,x,None,1]; out.append(cur)
    return out
if __name__=='__main__':
    m,k=int(sys.argv[1]),int(sys.argv[2]); T=float(sys.argv[3]); zs=[int(a) for a in sys.argv[4:]]
    t=(k-1)//2
    for z in zs:
        b=symloop(m,t,z,T,extra=obj,workers=1)
        if not isinstance(b,dict): print(m,k,z,b,flush=True); continue
        pcs=show(m,t,z,b)
        print(f"m {m} k {k} t {t} z {z} pieces {len(pcs)} X {runs([x for x in range(m+1,m+t+3) if x not in (z,2*z)])}")
        for p0,p1,x0,x1,st,n in pcs:
            print(f"   P {p0}..{p1} -> X {x0}..{x1} step {st} len {n}  diffs {p0-x0}..{p1-x1}")
        sys.stdout.flush()
