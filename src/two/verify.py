#!/usr/bin/env python3
"""verify.py FILE : checks every line of FILE (from dump.py) from the definition alone; shares no code with the search.
Tree: v joined to the first node of each of two paths of a and b nodes.  v is on slot 0, slots 1..t belong to the rest of the tree,
the path nodes must fill slots t+1..t+a+b exactly, and the a+b arcs must have the lengths 1..a+b once each."""
import sys
good=bad=none=0;seen=set()
for line in open(sys.argv[1]):
    head,P,Q=line.split('|');a,b,t=map(int,head.split());P=P.split();Q=Q.split()
    if P==['none']: none+=1;print('no filling:',a,b,t);continue
    P=[int(x)+t for x in P];Q=[int(x)+t for x in Q]
    arcs=[P[0],Q[0]]+[abs(P[i+1]-P[i]) for i in range(len(P)-1)]+[abs(Q[i+1]-Q[i]) for i in range(len(Q)-1)]
    ok=len(P)==a and len(Q)==b and sorted(P+Q)==list(range(t+1,t+a+b+1)) and sorted(arcs)==list(range(1,a+b+1))
    good+=ok;bad+=not ok;seen.add(a+b)
print('fillings checked from the definition: %d right, %d wrong, %d cases without a filling; sizes M from %d to %d'%(good,bad,none,min(seen),max(seen)))
