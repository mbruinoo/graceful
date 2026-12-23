"""X lines (rule allows, no line) on stdin: by distance of r from the nearer end of its side, graph distance r-u, kind of u."""
import sys
from collections import Counter
from share import info
C=Counter();N=0
for l in sys.stdin:
    if not l.startswith('X '): continue
    _,nm,f,t=l.split(); f=int(f);t=int(t);par,dep,u,ad=info(nm); N+=1
    e=min(t,f-1-t); k='leaf' if len(ad[u])==1 else ('beside' if any(len(ad[w])==1 for w in ad[u]) else 'stalled')
    C['end dist %s'%(e if e<4 else '4+')]+=1; C['r-u %s'%(dep[u] if dep[u]<5 else '5+')]+=1; C['u '+k]+=1; C['r deg %d'%len(ad[0])]+=1
    C['t=0' if t==0 else 't=last' if t==f-1 else 'inside']+=1
print(N, ' '.join('%s:%.0f%%'%(k,100*v/N) for k,v in sorted(C.items())))
