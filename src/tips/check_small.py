# check_small.py : small.txt from the definition.
import json; from collections import defaultdict
D=defaultdict(dict); bad=0
for l in open('small.txt'):
    t,K,f=json.loads(l)
    if isinstance(f,list):
        ok=len(f)==K and sorted(v for p in f for v in p)==list(range(t+1,t+2*K+1)) and sorted([x for x,y in f]+[abs(x-y) for x,y in f])==list(range(1,2*K+1)); bad+=not ok; D[t][K]='y'
    else: D[t][K]='-' if f=='none' else 's' if f=='not searched' else '?' if f=='open' else '!'
for t in sorted(D): print('t=%d'%t,'K=1..%d'%max(D[t]),''.join(D[t].get(k,'_') for k in range(1,max(D[t])+1)))
print('wrong',bad)
