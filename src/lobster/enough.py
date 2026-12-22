# enough.py M m : for arms of at most M leaves, at most m arms per spine node: how many leaves on every spine node are enough (walks found; an upper bound for the least number)
import sys,itertools
from multiprocessing import Pool
from walk import table
def j(a):
    t=table(*a,tries=1500);return a,(t[5] if t else None)
if __name__=='__main__':
    M,m=map(int,sys.argv[1:3]);S=[s for r in range(m+1) for s in itertools.combinations_with_replacement(range(1,M+1),r)];T=S[1:]
    with Pool(2) as P:
        for nm,J in (('two in a row',[(a,b,()) for a in T for b in T if a<=b]),('three, middle with arms',[(a,b,c) for a in T for c in T for b in T if a<=c]),('three, middle without',[(a,(),c) for a in T for c in T if a<=c])):
            J=J if len(J)<2600 else J[::len(J)//2600+1]
            r=P.map(j,J,4);x=[(max(k),a,k) for a,k in r if k];print(f'arms <= {M} leaves, <= {m} per node; {nm}: {len(J)} cases, none found for {len(J)-len(x)}; enough leaves {max(x)[0]} (hardest {max(x)[1:]})',flush=True)
