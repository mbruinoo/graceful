"""symmetric loop-inside-X frame with D-zone forced to [1, t+u], fewest pieces."""
import sys
sys.path.insert(0,'../window')
from symloop import symloop
from sympieces import obj, show
from core import runs
def run(m,k,z,u,T,pieces=True):
    t=(k-1)//2; L=t+u
    def extra(M,inP,y,X):
        for (r,x),v in y.items():
            if r-x>L: M.Add(v==0)
        if pieces: obj(M,inP,y,X)
    return symloop(m,t,z,T,extra=extra)
if __name__=='__main__':
    m,k,z,u=map(int,sys.argv[1:5]); T=float(sys.argv[5])
    t=(k-1)//2
    b=run(m,k,z,u,T)
    if not isinstance(b,dict): print(m,k,z,u,b); sys.exit()
    P=sorted(b)
    print(f"m {m} k {k} t {t} z {z} u {u} X {runs([x for x in range(m+1,m+t+3) if x not in (z,2*z)])}")
    print('  P', runs(P)); print('  D', runs(sorted(p-b[p] for p in P)))
    for p0,p1,x0,x1,st,n in show(m,t,z,b):
        print(f"   P {p0}..{p1} -> X {x0}..{x1} step {st} len {n}  diffs {p0-x0}..{p1-x1}")
