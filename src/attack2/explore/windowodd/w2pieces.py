import sys
sys.path.insert(0,'../window')
from w2solve import w2
from sympieces import obj, STEPS
from core import runs
def show(b):
    P=sorted(b); out=[]
    for p in P:
        x=b[p]
        if out:
            c=out[-1]
            st=(p-c[1],x-c[3])
            if st in STEPS and (c[4] is None or st==c[4]):
                out[-1]=[c[0],p,c[2],x,st,c[5]+1]; continue
        out.append([p,p,x,x,None,1])
    return out
if __name__=='__main__':
    m,k,T=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); t=(k-1)//2
    b=w2(m,t,T,extra=obj)
    if not isinstance(b,dict): print(m,k,b); sys.exit()
    R=3*t+2; zr=(2*t-m+3)//3
    pcs=show(b)
    print(f"m {m} k {k} t {t} R {R} zr {zr} pieces {len(pcs)}")
    print('  P',runs(sorted(b))); print('  D',runs(sorted(p-b[p] for p in b)))
    for p0,p1,x0,x1,st,n in pcs:
        print(f"   P {p0}..{p1} -> X {x0}..{x1} step {st} len {n}  diffs {p0-x0}..{p1-x1}")
