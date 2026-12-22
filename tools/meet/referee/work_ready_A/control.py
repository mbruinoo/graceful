"""Controls: does the coverage test see a hole when there is one?  (1) (()()[()]) without tri.txt; (2) every 5-skeleton with one random line left out: solver and box must agree on small holes."""
import sys; sys.argv=['cover.py','5','2','60']
import cover,random
from base import *
S=skeletons(5); R=random.Random(3); by={c:[] for c in S}
for x in load(5): by[canon(x[1],x[2])].append(x)
c0=next(c for c in S if cover.show(c)=='(()()[()])')
r=cover.job((*S[c0],[x for x in by[c0] if x[0]!='tri.txt'])); print('without tri.txt',r[5],r[6],'missed in the box',r[8])
for drop in ('s5.txt','tri_other.txt'):
    r=cover.job((*S[c0],[x for x in by[c0] if x[0]!=drop])); print('without',drop,r[5][:60],r[6],'missed',r[8])
jobs=[]
for c in S:
    L=by[c][:]; L.pop(R.randrange(len(L))); jobs.append((*S[c],L))
with cover.Pool(4) as po: res=po.map(cover.job,jobs)
print('one line left out:',sum('sat'==r[6] for r in res),'of 26 have a hole by cvc5;',sum(r[5].startswith('sat') for r in res),'by z3;',sum(r[8]>0 for r in res),'show it in the box')
