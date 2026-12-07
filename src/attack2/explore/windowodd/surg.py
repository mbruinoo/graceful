"""Symmetric loop-inside-X frame (k = 2t+1) closest to an E(m,u) map with the same t:
maximise the number of p with beta(p) = beta_E(p)."""
import sys
sys.path.insert(0,'../window')
from symloop import symloop
from even import E_beta
def run(m, k, z, T, u=None, mE=None):
    t=(k-1)//2
    if mE is None: mE=m
    uE = t-2*mE-1
    if not (0<=uE<=mE+1): return None
    tE,bE=E_beta(mE,uE); assert tE==t
    def extra(M,inP,y,X):
        M.Maximize(sum(y[p,x] for p,x in bE.items() if (p,x) in y))
    b=symloop(m,t,z,T,extra=extra)
    if not isinstance(b,dict): return b
    ch=[(p,bE.get(p),b.get(p)) for p in sorted(set(bE)|set(b)) if bE.get(p)!=b.get(p)]
    return ch
if __name__=='__main__':
    m,k=int(sys.argv[1]),int(sys.argv[2]); T=float(sys.argv[3]); mE=int(sys.argv[4]); zs=[int(a) for a in sys.argv[5:]]
    for z in zs:
        ch=run(m,k,z,T,mE=mE)
        if isinstance(ch,list): print(m,k,'z',z,'mE',mE,'changed',len(ch),ch,flush=True)
        else: print(m,k,'z',z,ch,flush=True)
