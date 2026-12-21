# leafanchor.py: from explore A output, trees in which every leaf orbit (resp. every vertex of degree >= 3) is anchored.
# usage: python3 leafanchor.py anchored_N.txt   (anchored = on an end slot through a whole chain = on an end slot of some reachable line)
import sys
from canon import decode
from orbits import enc
tot=okleaf=okbig=0; bad=[]
for ln in open(sys.argv[1]):
    w=ln.split(); t=w[0]; got=set(w[2:]); n,E=decode(t); A=[[] for _ in range(n)]
    for a,b in E: A[a].append(b); A[b].append(a)
    leaves={enc(v,-1,A) for v in range(n) if len(A[v])==1}; big={enc(v,-1,A) for v in range(n) if len(A[v])>=3}
    tot+=1; okleaf+= leaves<=got; okbig += big<=got
    if not leaves<=got: bad.append(t)
print(f"trees {tot}: every leaf anchored {okleaf}; every vertex of degree>=3 anchored {okbig}")
for t in sorted(bad,key=len)[:2]:
    n,E=decode(t); print(" leaf not anchored:",t,' '.join(f'{a}-{b}' for a,b in E))
