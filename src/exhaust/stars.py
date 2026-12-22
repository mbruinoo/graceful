# stars.py NMAX : v on 0 between two stars (a and b leaves, N = a+b+2 edges).  Exact, by arithmetic, no tree search.
# Put one star's centre on N (the longest edge 0-N forces that) and the other on x.  All other slots s must be leaves of N (length N-s) or of x (length |x-s|).
# If every slot goes to N, length x comes twice (0-x and slot N-x) and N-x is missing.  So the set W of slots given to x must satisfy
#   { |x-s| : s in W } = { N-s : s in W } - {x} + {N-x}.  Slot s in W uses |x-s| and frees N-s: the next slot is N-|x-s|.  So W = one forced path from N-x to the slot with |x-s| = N-x, plus any full cycles.
import sys
from math import gcd
def sizes(N):
    got=set()
    for x in range(1,N):
        free=[s for s in range(1,N) if s!=x]; seen=set(); s=N-x; k=0; ok=True
        if N-x!=x: 
            while True:
                if s in seen or s==x or s<=0 or s>=N: ok=False;break
                seen.add(s);k+=1;l=abs(x-s)
                if l==N-x: break
                s=N-l
        if not ok: continue
        cyc=[]; col={}
        for t in free:            # cycles of s -> N-|x-s| that avoid x, the ends and the forced path
            u=t; tr=[]
            while u not in col and u not in seen and u!=x and 0<u<N: col[u]=t; tr.append(u); u=N-abs(x-u)
            if col.get(u)==t and u in tr: cyc.append(len(tr)-tr.index(u))
        S={k}
        for c in cyc: S|={q+c for q in S}
        got|={b for b in S if 0<=b<=N-2}
    return got
if __name__=="__main__":
    for N in range(4,int(sys.argv[1])+1):
        g=sizes(N)   # leaves to share: slots 1..N-1 without x: N-2 of them
        m=N-2
        bad=[(m-b,b) for b in range(1,m//2+1) if b not in g and m-b not in g]
        fac=[p for p in range(2,N+1) if N%p==0 and all(p%q for q in range(2,p))]
        print("n",N+1,"N",N,"primes",fac,"fail",len(bad),"of",m//2,bad if len(bad)<9 else str(bad[:8])+"...")
