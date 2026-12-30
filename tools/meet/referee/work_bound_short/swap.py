"""Swap lemma (section 2): run the proof's repair, assert every step, adversarial lists;
brute force for small D; control with a lower threshold."""
import random, collections, itertools
def repair(y,l,k,K,check=True):
    y=y[:]; D=len(y); steps=0; lim=10**9 if check else 2000
    while True:
        if steps>lim: return None,steps
        d=[(a-b)%k for a,b in zip(y,l)]; c=collections.Counter(d)
        bad=[z for z in c if c[z]>K]
        if not bad: return y,steps
        i=d.index(random.choice(bad)); full={f for f in c if c[f]>=K-1}
        js=[j for j in range(D) if (y[j]-l[i])%k not in full and (y[i]-l[j])%k not in full]
        if not js: return None,steps
        j=random.choice(js); assert j!=i
        before=sum(max(0,v-K) for v in c.values())
        y[i],y[j]=y[j],y[i]
        c2=collections.Counter((a-b)%k for a,b in zip(y,l))
        assert not check or sum(max(0,v-K) for v in c2.values())<before
        steps+=1
def lst(k,D,beta):
    order=random.sample(range(k),k); pool=[v for v in order for _ in range(beta)]
    return pool[:D] if random.random()<.6 else random.sample(pool,D)
random.seed(1); tot=fail=steps=0
for t in range(30000):
    k=random.choice([2,3,4,5,6,8,9,11,30,101]); b=random.randint(1,8); b2=random.randint(1,8)
    D=random.randint(1,k*min(b,b2)); y=lst(k,D,b); l=lst(k,D,b2)
    if random.random()<.5: y.sort(); l.sort()
    r,s=repair(y,l,k,b+b2+2); tot+=1; steps+=s
    if r is None: fail+=1; continue
    assert sorted(r)==sorted(y) and max(collections.Counter((a-c)%k for a,c in zip(r,l)).values())<=b+b2+2
print("repair: trials",tot,"stuck",fail,"swaps",steps)
# the two uses in section 6: (6,5) -> 13, and large beta of the type 0 shape
for k in (2,3,7,50):
    for b,b2 in ((6,5),(400,300)):
        D=k*min(b,b2); y=sorted(lst(k,D,b)); l=sorted(lst(k,D,b2))
        r,s=repair(y,l,k,b+b2+2); assert r is not None
print("section 6 shapes: ok")
n=0; over=collections.Counter()
for k in (2,3,4,5,6):
    for t in range(1500):
        D=random.randint(2,7); y=[random.randrange(k) for _ in range(D)]; l=[random.randrange(k) for _ in range(D)]
        b=max(collections.Counter(y).values()); b2=max(collections.Counter(l).values())
        best=min(max(collections.Counter((a-c)%k for a,c in zip(p,l)).values()) for p in set(itertools.permutations(y)))
        assert best<=b+b2+2; n+=1
        over['needs>max(b,b2)']+=best>max(b,b2); over['needs>b+b2']+=best>b+b2
print("brute force",n,dict(over))
stuck=0
for t in range(3000):
    k=random.choice([2,3,4,5]); b=random.randint(1,4)
    r,s=repair(sorted(lst(k,k*b,b)),sorted(lst(k,k*b,b)),k,b,False); stuck+=r is None
print("control, threshold K=b (must get stuck sometimes):",stuck,"of 3000")
