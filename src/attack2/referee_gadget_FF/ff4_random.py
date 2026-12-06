import random, itertools, collections
from ff2_build import *
def is_alpha_beta(sizes):
    cnt=collections.Counter(sizes)
    # alpha: sizes in {2,3}, even positive number of 3s ; beta: v,v,2,...,2 with v>=3 odd (v twice)
    if set(cnt)<= {2,3} and cnt[3]>0 and cnt[3]%2==0: return 'alpha'
    nz=[v for v in cnt if v!=2]
    if len(nz)==1 and nz[0]>=3 and nz[0]%2==1 and cnt[nz[0]]==2: return 'beta'
    return None
# 1. excluded <=> alpha/beta in the exhaustive ranges
for J,hi in [(5,9),(7,6),(9,5),(11,4),(13,4),(15,3)]:
    mism=0;ex=0
    for sizes in itertools.combinations_with_replacement(range(2,hi+1),J):
        cnt=collections.Counter(sizes)
        if sum(n%2 for n in cnt.values())!=1: continue
        r=run(J,list(sizes)); a=is_alpha_beta(sizes)
        if (r=='excluded')!=(a is not None): mism+=1
        ex+= r=='excluded'
    print('J',J,'excluded',ex,'mismatch with alpha/beta classifier',mism)
# 2. random odd J<=33
random.seed(20261206)
tot=collections.Counter()
for it in range(3000):
    J=random.choice(range(5,34,2)); k=(J-1)//2
    mx=random.choice([3,4,6,10,30]); 
    style=random.random()
    pairs=[random.choice([2,2,2,3,random.randint(2,mx)]) if style<0.5 else random.randint(2,mx) for _ in range(k)]
    c=random.choice([2,2,3,random.randint(2,mx)])
    sizes=[c]+[p for p in pairs for _ in (0,1)]
    random.shuffle(sizes)
    cnt=collections.Counter(sizes)
    if sum(n%2 for n in cnt.values())!=1: continue
    r=run(J,sizes); 
    a=is_alpha_beta(sizes)
    tot[(r if r in('ok','excluded') else 'FAIL', a)]+=1
    if r not in('ok','excluded'): print('FAIL',J,sizes,r)
print(dict(tot))
# 3. targeted: z=0 (c=2), |O'|=1
t=collections.Counter()
for it in range(1500):
    J=random.choice(range(5,34,2)); k=(J-1)//2
    # p profile with exactly one odd drop
    f=sorted([random.randint(0,12) for _ in range(k)],reverse=True)
    sizes=[2]+[x+2 for x in f for _ in (0,1)]
    Delta=[f[i]-(f[i+1] if i+1<k else 0) for i in range(k)]
    Op=[i for i in range(k) if Delta[i]%2]
    if len(Op)!=1: continue
    r=run(J,sizes); t[(r, is_alpha_beta(sizes))]+=1
print('targeted z=0,|O\'|=1',dict(t))
# 4. negative controls for checker: mutate built trees
def mutate_test(n=400):
    rej=0; tried=0
    for it in range(n):
        J=random.choice([5,7,9,11]); k=(J-1)//2
        while True:
            pairs=[random.randint(2,5) for _ in range(k)]; c=random.randint(2,5)
            sizes=[c]+[p for p in pairs for _ in (0,1)]
            cnt=collections.Counter(sizes)
            if sum(n%2 for n in cnt.values())==1 and is_alpha_beta(sizes) is None: break
        rho,M=build_perm(J,sizes); m,edges=place(J,M,rho)
        assert check_tree(m,edges,J,sizes) is None
        i=random.randrange(len(edges)); a,b=edges[i]
        # move one endpoint to another label
        nb=random.randint(0,m)
        e2=list(edges); e2[i]=(a,nb) if random.random()<.5 else (nb,b)
        tried+=1; rej+= check_tree(m,e2,J,sizes) is not None
        # wrong size request
        s2=list(sizes); s2[0]+=1
        tried+=1; rej+= check_tree(m,edges,J,s2) is not None
    return rej,tried
print('negative controls rejected/tried',mutate_test())
