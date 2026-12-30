"""Lemma A for all k <= 1500; case B finish (section 6) on abstract skewed wanted counts obeying (C), no tree."""
import random
from collections import Counter
from refA import *
for k in range(1,1501):
    T=Counter();B=Counter();D=Counter()
    for i in range(k):
        for e in (0,1):
            t,b=lemmaA(k,i,e);T[t]+=1;B[b]+=1;D[(t-b)%k]+=1
    assert all(C[v]==2 for C in (T,B,D) for v in range(k))
print("Lemma A ok, k <= 1500")
def finishB(k,seed,swap=True,mu=3):
    r=random.Random(seed);P=40*mu+60
    q=4*P*k
    hs_u=[1]*(q//4)+[0]*(q-q//4)
    # every pattern (z,h) gets at least P free nodes, a few extra anywhere
    zs=[]
    for h,nh in ((1,q//4),(0,q-q//4)):
        l=[z for z in range(k) for _ in range(min(P,nh//k))]; l+=[r.choice((0,k-1,r.randrange(k))) for _ in range(nh-len(l))]
        zs+=[(z,h) for z in l]
    def skew(total,parts,dev):
        a=[total//parts]*parts
        for i in range(total%parts): a[i]+=1
        for _ in range(4*parts*dev):
            i,j=r.randrange(parts),r.randrange(parts)
            if r.random()<.5: i=r.randrange(parts//2+1)
            if a[i]+1<=total//parts+dev and a[j]-1>=total//parts-dev: a[i]+=1;a[j]-=1
        return a
    N=skew(q,k,mu);M=skew(2*q,k,mu)
    want=sum(2*z+h for z,h in zs)%k
    def C(): return (2*sum(y*N[y] for y in range(k))-sum(l*M[l] for l in range(k))-want)%k
    for t in range(200000):
        if C()==0: break
        i,j=r.randrange(k),r.randrange(k); A=r.choice((N,M)); base=q//k if A is N else 2*q//k
        if A[i]<base+mu and A[j]>base-mu: A[i]+=1;A[j]-=1
    else: return "nosum"
    s0=min(min(N),min(M)//2)-8;a_=[v-s0 for v in N];b_=[v-2*s0 for v in M];d=q-k*s0
    assert min(a_)>=8 and min(b_)>=16 and max(a_+b_)<=3*mu+30,(a_,b_)
    J=[];acc=0
    for j in range(k-1):
        acc+=b_[j]
        if acc%2: J.append(j)
    sumz=sum(z for z,h in zs);n1=q//4;sols=[]
    for mm in range(k,2*k):
        t1=len(J)+2*mm
        if (t1-n1)%k: continue
        assert 2*k<=t1<5*k
        rem=b_[:];pairs=[]
        for j in J: pairs.append(((j+1)%k,1));rem[j]-=1;rem[(j+1)%k]-=1
        for j in range(mm):
            jj=j%k;rem[jj]-=2;rem[(jj+1)%k]-=2;pairs+=[((jj+1)%k,1)]*2
        assert min(rem)>=0 and all(v%2==0 for v in rem)
        assert k%2 or all(rem[l]>=4 for l in range(0,k,2))
        for l in range(k): pairs+=[(l,0)]*(rem[l]//2)
        assert len(pairs)==d
        assert Counter(x for t,h in pairs for x in (t,(t-h)%k))==Counter({l:b_[l] for l in range(k)})
        Zs=(sum(y*a_[y] for y in range(k))-sum(t for t,h in pairs))%k
        if (Zs-sumz)%k==0: sols.append(pairs)
    assert len(sols)==1,(k,len(sols))
    pairs=sols[0];tops=[p[0] for p in pairs];hs=[p[1] for p in pairs]
    avail=a_[:];ys=[None]*d;res={};free0={}
    for p in range(d):
        if hs[p]==0: free0.setdefault(tops[p],[]).append(p)
    for v in range(k): p=free0[2*v%k].pop();ys[p]=v;avail[v]-=1;res[v]=p
    others=[y for y in range(k) for _ in range(avail[y])];r.shuffle(others)
    for p in range(d):
        if ys[p] is None: ys[p]=others.pop()
    cnt=Counter(zs);Pm=min(cnt[(z,h)] for z in range(k) for h in (0,1))
    lemmaB(k,tops,hs,ys,set(res.values()),Pm-2,r)
    assert max(Counter(((ys[p]-tops[p])%k,hs[p]) for p in range(d)).values())<=Pm-2
    S1=sum(z for z,h in zs if h)
    Pp=next(p for p in range(d) if hs[p])
    if swap:
        v=(ys[Pp]+S1-sum(ys[p]-tops[p] for p in range(d) if hs[p]))%k
        ys[Pp],ys[res[v]]=ys[res[v]],ys[Pp]
    left=Counter(zs);L=Counter()
    nums=Counter();lens=Counter()
    for p in range(d):
        pz=((ys[p]-tops[p])%k,hs[p]);left[pz]-=1;assert left[pz]>=0
        nums[ys[p]]+=1;lens[(ys[p]-pz[0])%k]+=1;lens[(ys[p]-pz[0]-pz[1])%k]+=1
    for h in (0,1):
        items=[(z,0) for (z,hh),c in left.items() if hh==h for _ in range(c)]
        if len(items)%k or sum(z for z,_ in items)%k: return "badclass"
        for blk in egz_blocks(k,items):
            c=[z for z,_ in blk];yy=hall(k,c,r)
            for z,y in zip(c,yy): nums[y]+=1;lens[(y-z)%k]+=1;lens[(y-z-h)%k]+=1
    assert all(nums[j]==N[j] and lens[j]==M[j] for j in range(k))
    return "ok"
res=Counter();ctl=Counter()
for k in list(range(2,21))+[24,25,30,32]:
    for seed in range(6 if k<13 else 2):
        res[finishB(k,seed,mu=3+seed*3)]+=1
        if k<13: ctl[finishB(k,seed,swap=False,mu=3+seed*3)]+=1
    print(k,dict(res),flush=True)
print("control without the last swap:",dict(ctl))
