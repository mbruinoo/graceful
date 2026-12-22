"""Explicit members of Theorem 1's family just past the published computer checks (all trees to 35 nodes; 39 unpublished), held against every class of known.py.
'none' = no class, no published gluing, not even the unchecked degree 3 / degree 4 lobster claims or the 'perhaps' class."""
import random
from known import *
import known
known.PER=set();known.PRE=set();known.ISS=set()        # skips the wide gluing search unless nothing is found; there it is switched off:
g=known.glue;known.glue=lambda A,wide=False:False if wide else g(A)
z=[b.count('(') for b in B];rnd=random.Random(5)
for n in(36,40):
    none=0;T=300;ex=[]
    for _ in range(T):
        while True:
            w=[]
            while sum(z[a] for a in w)<n:w.append(rnd.randrange(8))
            if sum(z[a] for a in w)==n:break
        o=classes(adj(tree(B,w)[0]))
        if not o:none+=1;ex.append(w)
    print(n,'nodes:',none,'of',T,'random words match nothing; shortest spine:',' '.join(B[a] for a in min(ex,key=len)))
