# which slots go missing although balance allows them: slot 0 (root with 1 / 2 / more branches), the middle, slot 1, the rest
import sys
from collections import Counter,defaultdict
from feat2 import par
S0={};c=defaultdict(Counter);bad=0;ex=defaultdict(list)
files=sys.argv[2:];D=int(sys.argv[1])
for fn in files:
  for l in open(fn):
    m,f,S,b,j=l.split();n=len(m)//2;f,S,b=int(f),int(S),int(b);p=par(m);k=Counter(p[1:]);S0[m]=S&1
    if max(k[u]+1 for u in range(n))>D: continue
    x=b&~S;r=k[0]
    if r==1 and m[1:-1] in S0: bad+=(S&1)!=S0[m[1:-1]]
    c[n]['all']+=1
    if r==1: c[n]['deg1 root']+=1;c[n]['deg1, 0 missing']+=not S&1
    elif not S&1:
        t='deg2+, 0 missing'+(' (balance)' if not b&1 else '');c[n][t]+=1
        if b&1 and len(ex[n])<400: ex[n].append((m,format(S,'0%db'%f)))
    if f&1 and x>>(f//2)&1: c[n]['mid missing']+=1
    if any(x>>t&1 for t in range(1,f-1) if 2*t!=f-1): c[n]['another missing']+=1
print('slot 0 of a one-branch root = slot 0 of that branch: exceptions',bad)
for n in c: print(n,dict(c[n]))
for n in ex: print(n,len(ex[n]),ex[n][-6:])
