# own check of Lemma 8 up to (not including) the exchanges of WS Lemma 10': degrees, sums, totals, marks, paths
import random,sys
from itertools import accumulate
T=30;K=3*T+5;W0=3**K;q=W0//2
marked=[3*i+2 for i in range(T)]
P3=[3**i for i in range(K+2)]
def digs(x): 
    r=[]
    for i in range(K): x,d=divmod(x,3);r.append(d)
    return r
def num(d): return sum(a*P3[i] for i,a in enumerate(d))
def mark(x): return tuple((x//P3[j])%3 for j in marked)
class Stage:
    def __init__(s,rng,randomdirs=True):
        s.dirs={};s.rng=rng
        s.default=[1 if j in marked or not randomdirs else rng.choice((1,2)) for j in range(K)]
        s.removed={};s.added=[]   # removed x->y
    def d(s,m):
        if m==(1,)*T: return [1]*K
        return s.dirs.get(m,s.default)
    def theta(s,x):
        dd=s.d(mark(x));a=digs(x);return num([(a[j]+dd[j])%3 for j in range(K)])
    def inv(s,y):
        m=tuple((c-1)%3 for c in mark(y));dd=s.d(m);a=digs(y);return num([(a[j]-dd[j])%3 for j in range(K)])
def rows_for(spec,rng):
    a=[x for x in (0,1) if (sum(e*s for e,s in spec)-x)%2==0][0]
    for tries in range(100000):
        R=[];used=set();ok=True
        for e,s in spec[:-1]:
            c=[r for r in range(2,24) if r%2==(s+a)%2 and r not in used]
            r=rng.choice(c);used.add(r);R.append(r)
        e,s=spec[-1];assert e==-1
        r=sum(ee*rr for (ee,_),rr in zip(spec,R))
        if 2<=r<=30 and r not in used and r%2==(s+a)%2: return R+[r]
    return None
def run(seed,randomdirs=True,start_fan=True):
    rng=random.Random(seed)
    br=[rng.choice((1,1,2,3,4)) for _ in range(rng.choice((1,2,2,3)))]
    spec=[(e,rng.randint(0,1)) for e in br]+[(-1,rng.randint(0,1)) for _ in range(sum(br))]+[(0,rng.randint(0,1)) for _ in range(rng.choice((0,0,1,2)))]
    rng.shuffle(spec)
    spec+=[(-1,rng.randint(0,1))]
    R=rows_for(spec,rng)
    if R is None: return 'norows'
    M=max(R)+3;r=[0]*M
    for (e,_),x in zip(spec,R): r[x]=e
    eps=list(accumulate(r));v=[1+e for e in eps];assert sum(v)==0
    C=max(map(abs,eps))+max(map(abs,r))+2
    d=[C+((v[i]-C)%2) for i in range(M)];d[0]=1;d[M-1]=0
    S=sum(a*b for a,b in zip(v,d));j=min(i for i in range(M) if v[i]<0)
    if S>0: k_=(S-2*v[j]-1)//(-2*v[j]);d[j]+=2*k_;S+=2*k_*v[j]
    d[1]-=S
    D=[W0+x for x in d];Dm=W0-1
    Wd=[((Dm if i==0 else D[i-1])+D[i]-r[i])//2 for i in range(M)]+[W0]
    o=[((Dm if i==0 else D[i-1])+(0 if i==0 else eps[i-1]))//2 for i in range(M+1)]
    X=[q]
    for i in range(M):
        X.append(X[i]+Wd[i]*(Wd[i]-1)//2+Wd[i+1]*(Wd[i+1]-1)//2+r[i]*o[i]-D[i]*o[i]-D[i]*(D[i]-1)//2)
    assert X[M]==0
    Ts=[[] for _ in range(M+1)];Us=[[] for _ in range(M+1)]   # original places
    used_places=[set() for _ in range(M+1)]
    lo,hi=W0*40//100,W0*44//100;mid=(lo+hi)//2
    need=max(d)+max(map(abs,r))+5
    for i in range(1,M):
        kap=Wd[i]-D[i-1];u=need
        while True:
            t=u+kap
            if t>=need and abs(X[i]-kap*mid)<=(t+u)*(hi-lo)//4: break
            u+=1
        sh=(X[i]-kap*mid)//(t+u)
        jit=(hi-lo)//8
        a=[mid+sh+rng.randint(-jit,jit) for _ in range(t)];b=[mid-sh+rng.randint(-jit,jit) for _ in range(u)]
        res=X[i]-(sum(a)-sum(b));n=t+u
        each=res//n;a=[x+each for x in a];b=[x-each for x in b]
        a[0]+=X[i]-(sum(a)-sum(b))
        assert sum(a)-sum(b)==X[i] and all(lo<=x<=hi for x in a+b),'TU range'
        Ts[i]=a;Us[i]=b
    st=[Stage(rng,randomdirs) for _ in range(M)]
    off=[o[i]-q for i in range(M+1)]
    qq=q
    all_b=[]
    for i in range(M):
        s=st[i];d_i=D[i]-W0;assert d_i>=0
        ren=lambda p:p-off[i]
        newA=[ren(p) for p in range(off[i])]+list(range(W0,Wd[i]-off[i]))
        assert 0<=off[i]<=60 and Wd[i]-off[i]>=W0 and Wd[i+1]>=W0
        more=[ren(x) for x in Ts[i]]+newA+[q]*max(r[i],0)+([q] if i==0 else [])
        fewer=[ren(x) for x in Us[i]]+([q] if r[i]==-1 else [])
        moreB=Us[i+1]+list(range(W0,Wd[i+1]));fewerB=list(Ts[i+1])
        assert len(more)-len(fewer)==d_i==len(moreB)-len(fewerB),(i,len(more)-len(fewer),d_i,len(moreB)-len(fewerB))
        srcs=[q] if (i==0 and d_i) else [ren(x) for x in Ts[i][:d_i]]
        assert len(srcs)==d_i and len(Us[i+1])>=d_i
        for x,y in zip(srcs,Us[i+1][:d_i]): s.added.append((x,y));more.remove(x);moreB.remove(y)
        def setdirs(m,fix):
            assert m not in s.dirs and m!=(1,)*T,'mark clash'
            dd=list(s.default)
            top=fix
            for j,t_ in zip(range(K-5,K),top): dd[j]=t_
            s.dirs[m]=dd
        def choose(known,target,sign):
            # directions of the five highest digits so that target+other is in range
            m=mark(known) if sign==1 else tuple((c-1)%3 for c in mark(known))
            opts=[[1+(n>>b&1) for b in range(5)] for n in range(32)];rng.shuffle(opts)
            a=digs(known)
            for op in opts:
                dd=list(s.default)
                for j,t_ in zip(range(K-5,K),op): dd[j]=t_
                other=num([(a[j]+sign*dd[j])%3 for j in range(K)])
                if W0*5//9<=target+other<W0*13//9: setdirs(m,op);return other
            raise AssertionError(('no direction',known/W0,target/W0))
        # end node: remove (q,w-1)
        if r[i]==-1:
            fewer.remove(q);t_=more.pop(more.index(next(ren(x) for x in Ts[i][d_i:] if ren(x) in more)))
            s.removed[q]=W0-1;s.added.append((t_,W0-1))
        rng.shuffle(more);rng.shuffle(moreB)
        assert len(more)==len(fewer) and len(moreB)==len(fewerB),(i,len(more),len(fewer),len(moreB),len(fewerB))
        for f,m_ in zip(fewer,more):
            y=choose(f,m_,1);s.removed[f]=y;s.added.append((m_,y))
        for y0,m_ in zip(fewerB,moreB):
            x=choose(y0,m_,-1);s.removed[x]=y0;s.added.append((x,m_))
        for f,y in s.removed.items(): assert s.theta(f)==y
        rem=[x+y for x,y in s.removed.items()];add=[x+y for x,y in s.added]
        assert all(q<=a_<=3*q for a_ in rem)
        assert all(W0*5//9<=b<W0*13//9 for b in add),[b/W0 for b in add]
        assert sum(rem)+sum(3*q+j for j in range(1,d_i+1))==sum(add),('totals',i)
        ms=[tuple((-c)%3 for c in mark((b-q)%W0)) for b in add]
        mr=[mark(x) for x in s.removed]
        assert len(set(ms+mr))==len(ms)+len(mr),'marks of b / removed not distinct'
        all_b.append(set(ms)|set(mr))
    # adjacency
    up=[{} for _ in range(M+1)];dn=[{} for _ in range(M)]
    for i,s in enumerate(st):
        for x,y in s.added: up[i+1].setdefault(y,[]).append(x+off[i]);dn[i].setdefault(x+off[i],[]).append(y)
    def upn(i,y):
        s=st[i-1];res=list(up[i].get(y,[]));base=None
        if 0<=y<W0:
            x=s.inv(y)
            if x not in s.removed: res.append(x+off[i-1]);base=mark(x)
        return res,base
    def dnn(i,p):
        s=st[i];x=p-off[i];res=list(dn[i].get(p,[]))
        if 0<=x<W0 and x not in s.removed: res.append(s.theta(x))
        return res
    special={(x,o[x]) for x in R[:-1]}
    ordR={x:e for (e,_),x in zip(spec[:-1],R[:-1])}
    Tset={(i,x) for i in range(M+1) for x in Ts[i]};Uset={(i,x) for i in range(M+1) for x in Us[i]}
    for i,p in special: assert len(dnn(i,p))==ordR[i]+1,('degree special',i)
    for i,x in Uset: assert not dnn(i,x) if i<M else True;assert len(upn(i,x)[0])==2
    for i,x in Tset:
        assert len(upn(i,x)[0])==0 and len(dnn(i,x))==2
    seen=set();ends=[];pathmarks=[set() for _ in range(M)]
    def climb(i,p):
        while i>0:
            assert (i,p) not in seen,'paths meet';seen.add((i,p))
            res,base=upn(i,p);assert len(res)==1,('updeg',i,len(res))
            if base is not None: pathmarks[i-1].add(base)
            p=res[0];i-=1
            if (i,p) in Tset: ends.append(('T',i,p));return
            assert (i,p) not in Uset and (i,p) not in special,'path hits U/special'
        ends.append(('arc',p))
    for i,p in sorted(special): climb(i,p)
    for i,x in Uset:
        res,base=upn(i,x)
        if base is not None: pathmarks[i-1].add(base)
        for p in res:
            if (i-1,p) in Tset: ends.append(('T',i-1,p))
            elif i-1==0 and p==q: ends.append(('T',0,q))
            else: climb(i-1,p)
    assert len(set(ends))==len(ends),'T or place shared'
    Pd=lambda x,k:num([(c+k)%3 for c in digs(x)])
    partner=lambda x:Pd(W0-2-Pd(x,1),-1)
    arc=[e[1] for e in ends if e[0]=='arc']
    assert q not in arc,'path at fan q'
    keys=[min(x,partner(x)) for x in arc];assert len(set(keys))==len(keys),'two paths in one arc'
    for i in range(M):
        bad=(pathmarks[i]&all_b[i])-{(1,)*T}
        assert not bad,('path mark used by exchange lists',i,[tuple(m[:4])+m[-4:] for m in bad],r[i],r[i+1],[( 'rem' if m in [mark(x) for x in st[i].removed] else 'sum') for m in bad])
    # downward: from specials, T, fan q, other ends of arcs: never into U or special
    starts=[(i,p) for i,p in special]+[(0,partner(x)) for x in arc]+[(i,x) for i,x in Tset]+[(0,q)]
    visited=set()
    for s0 in starts:
        stack=list((s0[0]+1,y) for y in dnn(*s0)) if s0[0]<M else []
        if s0 in Tset or s0==(0,q): stack=[z for z in stack if z not in Uset]
        while stack:
            i,p=stack.pop()
            assert (i,p) not in Uset and (i,p) not in special and (i,p) not in seen,'downward walk hits U/special/path'
            if i<M:
                nx=dnn(i,p);assert len(nx)==1,('down deg',i,len(nx));stack.append((i+1,nx[0]))
    return ('ok',len(spec)-1,M,br)
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]);rd=len(sys.argv)<4
    res={}
    for seed in range(a,b):
        try: o_=run(seed,rd)
        except AssertionError as e: o_=('FAIL',seed,str(e.args[:1])[:300])
        k_=o_ if isinstance(o_,str) else o_[0]
        res[k_]=res.get(k_,0)+1
        if k_=='FAIL': print(o_,flush=True)
        print(seed,o_,flush=True) if k_!='FAIL' else None
    print(res)
