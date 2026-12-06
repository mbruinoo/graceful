import sys, random
sys.path.insert(0,'.')
from rows import *
random.seed(7)
def sizes_from(Ns, J, vs):
    # Ns increasing partial sums (excluding last = J)
    N=list(Ns)+[J]; out=[]; prev=0
    for n,v in zip(N,vs):
        out += [v]*(n-prev); prev=n
    return out
def randF(J):
    k=J//2
    case=random.choice('abc')
    if case=='a': pool=list(range(1,k+1,2)); 
    elif case=='b': pool=[1]+list(range(4,k,2))
    else: pool=list(range(3,k+1,2))
    pool=[x for x in pool]
    cnt=random.randint(0,min(len(pool),6))
    Ns=sorted(random.sample(pool,cnt))
    if case=='c':
        Ns=[2]+Ns
    r=len(Ns)+1
    vs=sorted(random.sample(range(2,2+3*r+6),r),reverse=True)
    if case=='c' and (vs[0]-vs[1])%2: vs[0]+=1
    return sizes_from(Ns,J,vs), case
def randG(J):
    k=(J-1)//2
    # choose Ns: nondecreasing, no even after odd, last <= J-4
    r=random.randint(1,6)
    Ns=[]; cur=0; odd=False
    for _ in range(r-1):
        cands=[x for x in range(cur+1,J-3) if not (odd and x%2==0)]
        if not cands: break
        x=random.choice(cands); Ns.append(x); cur=x; odd = odd or x%2==1
    rr=len(Ns)+1
    vs=sorted(random.sample(range(2,2+3*rr+6),rr-1),reverse=True)+[1]
    return sizes_from(Ns,J,vs)
nF=nG=0; bad=[]
for it in range(1500):
    J=random.choice([10,14,18,22,26,30,50,86,102,150,198,202,402])
    v,case=randF(J)
    if len(v)!=J: continue
    try:
        res=thmF(J,v)
    except ConstructionError as e: bad.append(('F',J,v,str(e))); continue
    if res is None: bad.append(('F none',J,v)); continue
    st,c=res; r=check(st,v); nF+=1
    if r: bad.append(('F',J,v,r))
for it in range(1500):
    J=random.choice([7,11,15,19,23,27,31,51,87,103,151,199,203,403])
    v=randG(J)
    if len(v)!=J: continue
    try:
        st=thmG(J,v)
    except ConstructionError as e: bad.append(('G',J,v,str(e))); continue
    if st is None: bad.append(('G none',J,v)); continue
    r=check(st,v); nG+=1
    if r: bad.append(('G',J,v,r))
print('F random built+ok',nF,' G random built+ok',nG,' bad',len(bad),bad[:5])
