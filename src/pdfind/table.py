# table.py LIST RESULT..: found / open per kind; times of the found; what the open ones look like
import sys
from collections import defaultdict
from pdlib import *
K={}
for l in open(sys.argv[1]):
    w=l.split();K.setdefault(w[0],w[1] if len(w)>1 else '-')
V={}
for f in sys.argv[2:]:
    for l in open(f):
        w=l.split()
        if len(w)>2 and w[0] in K and (w[2]=='FOUND' or w[0] not in V): V[w[0]]=(w[2],float(w[1][:-1]))
D=defaultdict(list)
for t,k in K.items(): D[k].append((V.get(t,('NOTRUN',0)),len(classes(parse(t)))))
print('| kind | trees | found | open | median s | worst s | leaf classes |\n|---|---|---|---|---|---|---|')
for k,q in D.items():
    f=sorted(x[0][1] for x in q if x[0][0]=='FOUND');c=sorted(x[1] for x in q)
    print(f"| {k} | {len(q)} | {len(f)} | {len(q)-len(f)} | {f[len(f)//2] if f else '-'} | {f[-1] if f else '-'} | {c[0]} to {c[-1]} |")
