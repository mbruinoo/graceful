# Referee FF, part 1a: verify every gadget certificate with my own code and check completeness.
import gzip, json, itertools, collections, sys
GZ='/home/user/graceful/src/attack2/explore/unequal4b/gadgets_16.jsonl.gz'
def Q(O):
    out=[]
    for b in O: out += [x for x in range(-b,b+1) if x!=0]
    return out
rows=[json.loads(l) for l in gzip.open(GZ,'rt')]
print('rows',len(rows))
bad=0; seen=collections.Counter()
for r in rows:
    O=r['O']; rho=r['rho']; kind=r['kind']
    D=2*sum(O)
    ok = len(rho)==D and sorted(rho)==list(range(1,D+1))
    jumps=sorted(rho[i]-(i+1) for i in range(D)) if ok else None
    ok = ok and jumps==sorted(2*x for x in Q(O))
    # kind consistency
    O=tuple(O)
    if kind=='T': ok = ok and len(O)==2 and O[0]<O[1]
    elif kind=='W': ok = ok and len(O)==3 and O[0]<O[1]<O[2]
    elif kind=='L': ok = ok and len(O)==3 and O[1]==O[2] and O!=(1,1,1)
    else: ok=False
    if not ok: bad+=1; print('BAD',r['kind'],O)
    seen[(kind,O)]+=1
print('bad',bad,'dups',sum(1 for v in seen.values() if v>1))
K=16
need=set()
for a,b in itertools.combinations(range(1,K+1),2): need.add(('T',(a,b)))
for t in itertools.combinations(range(1,K+1),3): need.add(('W',t))
for b in range(1,K+1):
    for c in range(1,K+1):
        if (b,c)!=(1,1): need.add(('L',(b,c,c)))
have=set(seen)
print('need',len(need),'have',len(have),'missing',len(need-have),'extra',len(have-need))
print('L(2,2) present:',('L',(2,2,2)) in have, ' L(1,1,1) present:',('L',(1,1,1)) in have)
# entries <=16 always
print('max entry',max(max(r['O']) for r in rows))
