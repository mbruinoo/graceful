"""The 7-node parity example and its relatives: a node h with t neighbours, each with c leaves of its own. In the one-hub pass h sits on 0.
(1) all graceful labellings, small t: is the sum at nodes of even degree even, and on which numbers can h be; (2) with h on 0: is there one at all."""
import itertools
def count(t,c,h,first=False):
    N=t*(c+1); free=set(range(N+1))-{h}; out=0
    def rec(i,lo,free,lens,nbr):
        nonlocal out
        if i==t:
            s=(h if t%2==0 else 0)+(sum(nbr) if c%2 else 0); assert s%2==0; out+=1; return
        for a in sorted(x for x in free if x>lo):
            l=abs(a-h)
            if l in lens: continue
            f=free-{a}
            for L in itertools.combinations(sorted(f),c):
                m=[abs(a-x) for x in L]
                if len(set(m))<c or l in m or any(y in lens for y in m): continue
                rec(i+1,a,f-set(L),lens|{l,*m},nbr+[a])
                if first and out: return
    rec(0,-1,free,frozenset(),[]); return out
for t,c in ((2,2),(3,2),(3,1),(4,1),(5,1)):
    r=[count(t,c,h) for h in range(t*(c+1)+1)]
    print(f't={t} c={c} n={t*(c+1)+1}: h degree {t}; labellings with h on 0,1,...: {r}',flush=True)
    if t%2==0 and c%2==0: assert not any(r[1::2])
for t,c in ((4,2),(5,2),(6,2),(6,1),(8,1)): print(f't={t} c={c}: h on 0 possible: {bool(count(t,c,0,True))}',flush=True)
