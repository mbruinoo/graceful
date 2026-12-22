"""Integer check of a dual certificate; shares no code with the LP.  usage: certify.py cert.json
Certificate: whole numbers a[1..N], b[0..N] (scale S), -S <= b <= 0.
Checked: for every closed walk of slots c1 -> c2 -> ... of length <= k (c' = length of c's bracket), and every
allowed parent p of each c, sum a[c]+b[p] <= 0.  A line of a tree has sum over all c of a[c]+b[p(c)] >= sum a + sum over
slots b - S*(overflow), overflow = children beyond 1 at slots >= 1 and beyond 2 at slot 0 = (number of leaves) - 2 at most.
So  leaves - 2 >= (sum a + 2 b0 + sum_{x>=1} b[x]) / S  for every tree with a C_k line on N+1 nodes."""
import json,sys,numpy as np
def maxwalk(k,N,a,b,mode):
    M=-10**15; W=np.full((N,N),M,dtype=np.int64)
    for c in range(1,N+1):
        for d in range(1,N+1):
            ps=[c-d,c+d] if mode=="exact" else [c+d-1,c+d,c-d,c-d+1]
            ps=[p for p in ps if (0 if mode=="exact" else 1)<=p<=N]
            if ps: W[c-1,d-1]=a[c-1]+max(b[p] for p in ps)
    X=W.copy(); worst=np.diag(X).max()
    for L in range(2,k+1):
        Y=np.full_like(X,M*2)
        for m in range(N): np.maximum(Y,X[:,m][:,None]+W[m][None,:],out=Y)
        X=Y; worst=max(worst,np.diag(X).max())
    return int(worst)
if __name__=="__main__":
  for f in sys.argv[1:]:
    z=json.load(open(f)); k,N,S,a,b,mode=(z[x] for x in("k","N","S","a","b","mode")); a=np.array(a,dtype=np.int64); b=np.array(b,dtype=np.int64)
    assert len(a)==N and len(b)==N+1 and b.max()<=0 and b.min()>=-S
    w=maxwalk(k,N,a,b,mode); assert w<=0,("violated",w)
    if mode=="exact":
        t=int(a.sum()+2*b[0]+b[1:].sum()); print(f"{f}: k={k} n={N+1}: leaves - 2 >= {t}/{S} = {t/S:.4f}")
    else:
        # N slots spread over B bins, slot x in bin ceil(xB/N); children of slot 0 are booked in bin 1 (cost <= S each)
        B=N; g=a+b[1:]; tot=int(g.sum()); G=lambda n:int(sum(int(g[-(-x*B//n)-1]) for x in range(1,n+1)))
        tv=int(abs(np.diff(g)).sum()+abs(g[0])+abs(g[-1]))   # |G(n) - n/B tot| <= tv
        n1=next((n for n in range(B,10**7,1) if n*tot>B*(2*S+tv)),None)
        bad=[n for n in range(2,n1+1) if G(n)<=2*S] if n1 and n1<6000 else None
        fl=lambda l:next((n for n in range(B,10**7) if n*tot>B*(l*S+tv)),None)
        print(f"  every tree with a C_{k} line has at least {tot/S/B:.5f} n - {tv/S:.2f} leaves; none with <=3 leaves from n = {fl(3)+1}, <=10 from {fl(10)+1}")
        print(f"{f}: k={k} bins={B}: overflow per slot >= {tot/S/B:.5f}; path has no C_k line for all n >= {max(bad)+2 if bad else None} (tail bound from {n1})")
