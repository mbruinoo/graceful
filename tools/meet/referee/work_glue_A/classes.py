# classes.py DIR N..: pairs (T, v of largest degree), by number of leaf classes: how many pairs, median lines, median and least number of P lines
import sys
from collections import defaultdict
from cover import parse
from corol import names
for n in sys.argv[2:]:
    g=defaultdict(list)
    for l in open(f'{sys.argv[1]}/t{n}'):
        q=l.split()
        if q[1]!=q[2]:continue
        A=parse(q[0]);nm=names(A);k=len({nm[x] for x in range(1,len(A)) if len(A[x])==1});g[k].append((int(q[4]),int(q[3]),q[0]))
    for k in sorted(g):
        v=sorted(g[k]);m=len(v)//2;print(n,'dots, classes',k,'pairs',len(v),'median lines',sorted(x[1] for x in v)[m],'P median',v[m][0],'least',*v[0])
