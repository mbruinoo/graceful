# Every D'(a,b,L) whose D-centre fails the rule, with a+b <= SMAX and L <= LMAX (format for "zero pairs").
import sys
from dfam import tree
from dcheck import centre_ok
SMAX,LMAX=int(sys.argv[1]),int(sys.argv[2])
for L in range(LMAX+1):
    for s in range(3,SMAX+1):
        for b in range(1,s//2+1):
            if centre_ok(s-b,b): continue
            v,N,E=tree(s-b,b,L); print(v,N,' '.join(f'{x} {y}' for x,y in E))
