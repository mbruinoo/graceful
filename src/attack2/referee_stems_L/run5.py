import sys; sys.dont_write_bytecode=True
from refL import *
import random
random.seed(3); n=0; nq=0
for J in (3,4,5,6,7,8,9):
    for _ in range(25):
        sizes=None
        for _t in range(100):
            ms=[random.randint(2,6) for _ in range(J)]
            st=theorem_A(J,ms)
            if st: break
        if not st: continue
        for p,t in seams(st):
            q=sum(1 for s in st if s[0]<=p); n+=1; nq+=q>0
            assert J-q==p-t,(J,ms,p,t,q)
print("U0 ok on",n,"seams of Theorem-A outputs;",nq,"with q>0")
