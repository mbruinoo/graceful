# chk.py < output of find : checks every labelling from the definition; prints a summary and every line that is not a checked YES
import sys
from collections import Counter
from lib import *
C=Counter(); B=[]
for l in sys.stdin:
    t=l.split(); 
    if len(t)>2:
        ok=check(t[0],list(map(int,t[2].split(','))),'{' in t[0]); C['checked' if ok else 'WRONG']+=1
        if not ok: B.append(t[0]+' WRONG')
    if len(t)<3: C[t[1]]+=1; B.append(t[0]+' '+t[1])
print(dict(C)); print('\n'.join(B[:int(sys.argv[1]) if len(sys.argv)>1 else 40]))
