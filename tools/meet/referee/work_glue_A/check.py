# check.py < output of exact: every shown line is a P line? (leaf classes by explicit canonical strings, peels by relabelling); prints counts by size
import sys
from collections import Counter
from cover import parse
from corol import names
c=Counter()
for l in sys.stdin:
    if 'FOUND' not in l:continue
    a,b=l.split('|');A=parse(a.split()[0]);p=list(map(int,b.split()));n=len(A)
    E=[(x,y) for x in range(n) for y in A[x] if x<y]
    def off(S):
        q=sorted(p[x] for x in range(n) if x not in S);r={s:i for i,s in enumerate(q)}
        return {abs(r[p[x]]-r[p[y]]) for x,y in E if x not in S and y not in S}==set(range(1,len(q)))
    nm=names(A);lf=[x for x in range(1,n) if len(A[x])==1];one={x for x in lf if off((x,))};g={nm[x] for x in one}
    for i,x in enumerate(lf):
        for y in lf[:i]:
            if x not in one and y not in one and not(nm[x] in g and nm[y] in g) and off((x,y)):g|={nm[x],nm[y]}
    c[n,p[0]==0 and sorted(p)==list(range(n)) and off(()) and g=={nm[x] for x in lf}]+=1
print(dict(c))
