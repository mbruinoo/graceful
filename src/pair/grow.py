"""False-though-allowed requests (X lines on stdin) by distance of r from the nearer end, only primitive ones."""
import sys
from collections import Counter
from share import info
C=Counter()
for l in sys.stdin:
    if not l.startswith('X '): continue
    _,nm,f,t=l.split(); f=int(f);t=int(t); par,dep,u,ad=info(nm)
    if t==f-1 and len(ad[0])==1: C['inherited (r leaf at last)']+=1; continue
    C['last' if t==f-1 else 'first' if t==0 else 'in%d'%min(t,f-1-t,3)+('o' if t<=f-1-t else 'i')]+=1
print(' '.join('%s:%d'%x for x in sorted(C.items())))
