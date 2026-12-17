import sys
from collections import Counter
c=Counter()
for line in sys.stdin:
    f=line.split(); x=list(map(int,f[1:])); E=list(zip(x[::2],x[1::2])); n=max(x)+1
    assert len(E)==n-1, f[0]
    p=list(range(n))
    def find(a):
        while p[a]!=a: p[a]=p[p[a]]; a=p[a]
        return a
    for u,v in E:
        a,b=find(u),find(v); assert a!=b, f[0]; p[a]=b
    c[n]+=1
print(sorted(c.items()))
