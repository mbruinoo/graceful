"""Referee A, contacts, Lemma Q, first update: exact variance of Z_x by running through all outcomes of the free choices,
against 2 P^3 K b^2 kappa (with the true smallest chance in P), and the total excess against objects*sqrt(bound)."""
import itertools,random
from collections import defaultdict
rnd=random.Random(5); worst=0; cnt=0
for trial in range(300):
    nm=8; no=rnd.randint(8,14); K=rnd.randint(2,3)
    pm=[rnd.uniform(.35,.95) for _ in range(nm)]
    dep=[rnd.sample(range(nm),rnd.randint(1,2)) for _ in range(no)]
    use=defaultdict(list)
    for x in range(no):
        for m in dep[x]: use[m].append(x)
    b=max(max(len(v) for v in use.values()),2)
    p=[1]*no
    for x in range(no):
        for m in dep[x]: p[x]*=pm[m]
    rows=[]
    for _ in range(60):
        e=rnd.sample(range(no),K); ms=[m for x in e for m in dep[x]]
        if len(ms)==len(set(ms)): rows.append(e)
    if not rows: continue
    D=[0]*no
    for e in rows:
        for x in e: D[x]+=1
    w=min(p[x]/D[x] for x in range(no) if D[x])*rnd.uniform(.3,1)
    load=defaultdict(float)
    for e in rows:
        for a,c in itertools.combinations(sorted(e),2): load[a,c]+=w
    kap=max(load.values()); P=min(p)**-K
    m1=[0]*no; m2=[0]*no; E=0
    for o in itertools.product((0,1),repeat=nm):
        q=1
        for i in range(nm): q*=pm[i] if o[i] else 1-pm[i]
        I=[all(o[m] for m in dep[x]) for x in range(no)]; Z=[0]*no
        for e in rows:
            for x in e:
                t=w/p[x]
                for y in e:
                    if y!=x: t*=I[y]/p[y]
                Z[x]+=t
        for x in range(no): m1[x]+=q*Z[x]; m2[x]+=q*Z[x]**2; E+=q*max(0,I[x]*Z[x]-1)
    for x in range(no): assert abs(m1[x]-w*D[x]/p[x])<1e-9
    V=max(m2[x]-m1[x]**2 for x in range(no)); bd=2*P**3*K*b*b*kap
    assert V<=bd and E<=no*bd**.5; worst=max(worst,V/bd); cnt+=1
print(cnt,'systems; mean of Z exact; largest Var/bound %.4f; excess bound holds'%worst)
