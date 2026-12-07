# Emit every failing pair D'(a,b,L) (D-centre fails the divisor rule) with nmin <= n <= nmax, format "v n edges" ; optional j: add j legs of length 2 at v
import sys
from dfam import tree
from dcheck import centre_ok
nmin,nmax=int(sys.argv[1]),int(sys.argv[2]); J=int(sys.argv[3]) if len(sys.argv)>3 else 0
for n in range(nmin,nmax+1):
    for L in range(0,n):
        s=n-3-L
        for b in range(1,s//2+1):
            a=s-b
            if centre_ok(a,b): continue
            v,N,E=tree(a,b,L)
            for _ in range(J): E+= [(v,N),(N,N+1)]; N+=2
            print(v,N,' '.join(f'{x} {y}' for x,y in E))
