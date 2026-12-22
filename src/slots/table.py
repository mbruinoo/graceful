# table.py : writes tables/fill.txt : per degree bound D (edge above the root counted) and size n: branches, slot set full, slot set = balance rule, exceptions: bare tails / others, no slot
import os
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from feat2 import par
def job(a):
    fn,ds,ls=a;c=defaultdict(lambda:[0]*6)
    for l in ls:
        w=l.split();m,f,S,b=w[0],int(w[1]),int(w[2]),int(w[3]);n=len(m)//2;p=par(m);k=[0]*n
        for u in range(1,n): k[p[u]]+=1
        d=max(k)+1;x=b&~S;ends=1|1<<f-1
        q=5 if not S else 3 if k[0]==1 and x==ends else 4
        for D in ds:
            if d<=D:
                r=c[D,n];r[0]+=1;r[1]+=S==(1<<f)-1;r[2]+=not x
                if x: r[q]+=1
    return dict(c)
J=[]
for fn,ds in (('out/all.txt',(3,4,5,6,99)),('out/d3_17.txt',(3,)),('out/d3_18.txt',(3,)),('out/d4_17.txt',(4,))):
    if os.path.exists(fn) and os.path.getsize(fn): L=open(fn).readlines();J+=[(fn,ds,L[i::12]) for i in range(12)]
C=defaultdict(lambda:[0]*6)
with ProcessPoolExecutor(3) as e:
    for c in e.map(job,J):
        for k,v in c.items(): C[k]=[x+y for x,y in zip(C[k],v)]
with open('tables/fill.txt','w') as o:
    print('D n branches full balance ends_only_one_branch_root others_with_slots no_slot_though_balance_allows',file=o)
    for k in sorted(C): print(*k,*C[k],file=o)
print(open('tables/fill.txt').read())
