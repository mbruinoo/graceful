# settle.py : degrees at most 3. Exceptions to the balance rule per size, split into bare tails on smaller exceptions and new ones; the stems (small branches, root with 2 branches, slot 0 missing though balance allows it)
from feat2 import par
from collections import defaultdict
import json,os
E=defaultdict(list);tot=defaultdict(int);short=defaultdict(int)
for fn in ['out/s13.txt','out/d3_16.txt','out/d3_17.txt','out/d3_18.txt']:
    for l in open(fn):
        w=l.split();m,f,S,b=w[0],int(w[1]),int(w[2]),int(w[3]);n=len(m)//2
        if fn=='out/s13.txt':
            p=par(m);k=[0]*n
            for u in range(1,n): k[p[u]]+=1
            if max(k)>2: continue
        tot[n]+=1
        if len(w)>5: short[n]+=S!=int(w[5])
        if S!=b: E[n].append((m,f,S,b))
stems=set();tail=lambda m:m[1:-1] if m[1:-1] and m[1]=='(' and par(m[1:-1]).count(-1)==1 else None
for n in range(1,19):
    a={'tail over a stem, both ends missing':0,'new, end missing':0,'middle only':0,'other':0}
    for m,f,S,b in E[n]:
        x=b&~S;ends=1|1<<f-1;r=m
        while tail(r): r=tail(r)
        if x&1 and r==m: stems.add(m);a['new, end missing']+=1
        elif x==ends and r in stems: a['tail over a stem, both ends missing']+=1
        elif f&1 and x==1<<f//2: a['middle only']+=1
        else: a['other']+=1
    if n>4: print('n',n,'branches',tot[n],'not = balance',len(E[n]),{k:v for k,v in a.items() if v},'glued sets short',short.get(n,'-'),'stems so far',len(stems))
print('stems by size',{s:sum(len(m)//2==s for m in stems) for s in range(5,19)})
json.dump(sorted(stems,key=lambda m:(len(m),m)),open('tables/stems.json','w'),indent=0) if os.path.isdir('tables') else 0
for m,f,S,b in E[18]:
    r=m
    while tail(r): r=tail(r)
    if r not in stems or b&~S!=(1|1<<f-1): print(m,format(S,'0%db'%f),format(b,'0%db'%f))
