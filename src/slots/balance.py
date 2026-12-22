# balance.py NAME... : slots the full balance rule allows: distinct places for the inner nodes with sum (deg-1)*(place - middle) = 0
import sys
from feat2 import par
def reach(w,f,rt=None):
    """doubled sums; rt = weight of the root: then a dictionary slot -> set of sums"""
    w=sorted(w,reverse=True)
    def run(cur):
        for i,k in enumerate(w):
            nx={}
            for M,b in cur.items():
                for x in range(f):
                    if not M>>x&1:
                        N=M|1<<x;d=k*(2*x-f+1);nx[N]=nx.get(N,0)|(b<<d if d>=0 else b>>-d)
            cur=nx
        r=0
        for b in cur.values(): r|=b
        return r
    O=1<<OFF
    if rt is None: return run({0:O})
    return [run({1<<t:(O<<rt*(2*t-f+1) if rt*(2*t-f+1)>=0 else O>>-rt*(2*t-f+1))}) for t in range(f)]
OFF=3000
def balance(p):
    n=len(p);k=[0]*n;c=[0]*n
    for u in range(1,n): k[p[u]]+=1;c[u]=1-c[p[u]]
    f=c.count(0);g=n-f;R=reach([k[u] for u in range(1,n) if k[u] and not c[u]],f,k[0]-1);G=reach([k[u] for u in range(n) if k[u] and c[u]],g) if g else 1<<OFF
    return sum(1<<t for t in range(f) if R[t]&G)     # the sums of one side are symmetric about 0
if __name__=='__main__':
    for m in sys.argv[1:]: p=par(m);b=balance(p);print(m,format(b,'0%db'%sum(1 for _ in [0])) )
