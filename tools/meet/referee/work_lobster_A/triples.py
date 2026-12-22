"""Three nodes in a row, exact: least C with a ring at K=(C,C,C) for every choice of arms of size up to M, at most m per node (leaves can always be added,
so C then serves all larger leaf numbers).  triples.py M m CMAX LIMIT ; also pairs."""
import sys,itertools
from collections import Counter
from ex import run
M,m,CM,LIM=map(int,sys.argv[1:5])
S=[s for r in range(m+1) for s in itertools.combinations_with_replacement(range(1,M+1),r)];T=S[1:]
def go(nm,J):
    left=J
    for C in range(CM+1):
        o=run([('R',[(C,a) for a in j]) for j in left],LIM,2);c=Counter(o)
        nl=[j for j,x in zip(left,o) if x!='1'];print(nm,'C =',C,dict(c),'left:',nl[:5],flush=True);left=nl
        if not left:break
go('two',[(a,b) for a in T for b in T])
go('three, middle bare',[(a,(),d) for a in T for d in T])
go('three, middle armed',[(a,b,d) for a in T for b in T for d in T])
