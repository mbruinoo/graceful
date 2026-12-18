import sys
from ins import *
legs=sorted(int(x) for x in sys.argv[2:]); seed=int(sys.argv[1]); f=zig(legs[0])
for L in legs[1:]:
    m=sum(map(len,f)); r,g,nn=insert(f,L,TL=20,seed=seed)
    M=m+L; new=set(g[-1]); s=''.join('#' if x in new else '.' for x in range(1,M+1))
    print('L=%d m=%d  %s'%(L,m,s)); print('   leg',g[-1]); f=g
print(f)
