# Coordinator's check of the gadget certificates: rho is a permutation of [1, D] whose jumps are 2*Q(O),
# Q(O) = union over b in O of {±1..±b}; and the list is complete for entries <= 16.
import gzip, json, itertools
from collections import Counter
seen=set(); bad=0
for line in gzip.open('gadgets_16.jsonl.gz','rt'):
    g=json.loads(line); O=g["O"]; rho=g["rho"]; D=len(rho)
    want=Counter(2*s*x for b in O for x in range(1,b+1) for s in (1,-1))
    got=Counter(rho[i]-(i+1) for i in range(D))
    if sorted(rho)!=list(range(1,D+1)) or want!=got: bad+=1
    seen.add((g["kind"],tuple(O)))
N=16
need={("T",(a,b)) for a in range(1,N+1) for b in range(a+1,N+1)}
need|={("W",t) for t in itertools.combinations(range(1,N+1),3)}
need|={("L",(b,c,c)) for b in range(1,N+1) for c in range(1,N+1) if (b,c)!=(1,1)}
print("bad",bad,"have",len(seen),"need",len(need),"missing",len(need-{(k,tuple(sorted(o)) if k!="L" else o) for k,o in seen}), list(seen)[:2], [x for x in seen if x[0]=="L"][:2])
