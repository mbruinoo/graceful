import sys; sys.dont_write_bytecode=True
from refL import *
import itertools
def comps(J):
    if J==0: yield (); return
    for a in range(1,J+1):
        for r in comps(J-a): yield (a,)+r
for J in range(3,17):
    for n in comps(J):
        N=list(itertools.accumulate(n)); U=[set(interval(x)) for x in N]
        nest=all(U[i]<=U[i+1] for i in range(len(U)-1))
        claim=(sum(x%2 for x in n)==1) if J%2 else all(x%2==0 for x in n)
        assert nest==claim,(J,n)
print("nesting condition == claim for all compositions J<=16")
