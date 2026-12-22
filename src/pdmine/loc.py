# loc.py < out/bad.txt: failing rooted trees by degree of v and by (degree of v) - (largest degree among neighbours); lists those with v at least as large as every neighbour
import sys,ast
from collections import Counter
from cond import info
C=Counter();n=0
for l in sys.stdin:
    if l[0]!=' ': n=int(l.split()[0]);continue
    t,r=l.split(' max degree by distance ');p=ast.literal_eval(r);t=t.strip()
    C[n,p[0],min(0,p[0]-p[1]) if p[0]<p[1] else 0]+=1
    if p[0]>=p[1]: print(n,t,p)
print('size, degree of v, 0 = v at least as large as every neighbour / minus the deficit : count')
for k in sorted(C): print(k,C[k])
