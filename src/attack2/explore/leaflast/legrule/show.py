import sys,random
from ins import *
def show(f,L,**kw):
    m=sum(len(l) for l in f)
    r,g,nn=insert(f,L,minimize=True,**kw)
    if g is None: print('  insert L=%d into m=%d: %s'%(L,m,r)); return None
    M=m+L; b=blocks(nn); P={0:0};acc=0
    for v in range(1,m+1): acc+=nn[v-1]; P[v]=v+acc
    bl=[(P[j]+1,P[j]+x) for j,x in b]
    print('  m=%d L=%d M=%d blocks(new labels)=%s leg=%s'%(m,L,M,bl,g[-1]))
    return g
legs=[int(x) for x in sys.argv[1:]]; f=zig(legs[0]); print('zig',f)
for L in legs[1:]:
    f=show(f,L)
    if f is None: break
print(f)
