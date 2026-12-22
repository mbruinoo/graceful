# cores.py S : every core (y on p, p of degree >= 3, w with the single leaf a, 6..12 nodes, deg v >= 3); least number of leaves on w with a joint line, T on at most 14 nodes, from j<n>.
import sys
from lib import *
S=sys.argv[1]; J={}
for n in range(6,15):
    for l in open(f'{S}/j{n}'): I,s=l.split(); J[s]=int(I)
def wl(t): 
    if any(c[0]=='{' for c in t[1]): return 1+sum(c==('(',[]) for c in t[1])
    return max([wl(c) for c in t[1]] or [0])
def add(t):
    k=[add(c) for c in t[1]]
    if any(c[0]=='{' for c in k): k.append(('(',[]))
    return (t[0],k)
from collections import Counter
K=Counter(); never=[]; tot=0; pn=Counter()
for s in J:
    if len(s)//2>12 or wl(parse(s))!=1: continue
    tot+=1; pn[len(s)//2]+=1; t=parse(s); k=1
    while len(enc(t))//2<=14 and J[enc(t)]==0: t=add(t); k+=1
    if len(enc(t))//2>14: never.append(s)
    else: K[k]+=1
print('cores',tot,dict(sorted(pn.items())),'joint at k:',dict(sorted(K.items())),'sum',sum(K.values()),'none to 14 nodes',len(never),file=sys.stderr)
for s in sorted(never,key=lambda s:(len(s),s)): print(s)
