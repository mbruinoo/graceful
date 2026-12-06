import sys, random
sys.path.insert(0,'.')
from thmM import *
random.seed(11)
def randextras(k, ngroups, maxmult=3):
    """union of random zero-sum groups {a^b,(-b)^a} and {a,b,-(a+b)} (values limited to [-k,k])"""
    e={}
    for _ in range(ngroups):
        typ=random.random()
        if typ<0.5:
            a=random.randint(1,k); b=random.randint(1,k)
            if random.random()<.5: a,b=-a,-b
            # b copies of a (a>0) and a copies of b(neg)
            e[a]=e.get(a,0)+abs(b); e[-abs(b) if a>0 else abs(b)]=e.get(-abs(b) if a>0 else abs(b),0)+abs(a)
        else:
            if k<2: continue
            a=random.randint(1,k-1); b=random.randint(1,k-a)
            sg=random.choice([1,-1])
            for t in (sg*a,sg*b,-sg*(a+b)): e[t]=e.get(t,0)+1
    assert sum(t*x for t,x in e.items())==0
    return e
nb=nbad=0; zs=[]
for it in range(600):
    J=random.choice([3,5,7,9,11,13,15,17,19,21,25,31,41,51,75,101])
    k=(J-1)//2
    e=randextras(k,random.randint(1,4))
    e={t:x for t,x in e.items() if x>0}
    if sum(e.values())>45 or not e: continue
    ats=atoms([t for t,x in e.items() for _ in range(x)])
    z=sum(max(a)-min(a)-len(a) for a in ats)
    b0=2 if (J%4==3 and J>=7) else 1
    M0=b0+z+random.choice([0,0,1,3])
    try:
        st,z2,sizes=thmM(J,e,M0)
    except Exception as ex:
        print('EXC',J,e,M0,repr(ex)); nbad+=1; continue
    r=check(st,sizes); nb+=1; zs.append(z)
    if r: print('FAIL',J,r); nbad+=1
print('Theorem M built+checked',nb,'bad',nbad,'max z',max(zs),flush=True)
