"""Reader B: whole trees by spread_B.md, one pass, nothing corrected.  way 'B': the page's sections 3 to 7 (sorting, translations, batches,
zones); way 'A': its section 8 (3-cycles only).  Rows, fan, special rows: ../check_weave_B/build.py.
Difference from the page: w and R are smaller than the constants there; the rows are placed by trial."""
import sys,os,random,time,collections
from sorting import sort,stages,dig,setd
from build import Rows,Maps,Stop,colour,places
from lemma import give_out
from final import final
import numpy as np
class Rows2(Rows):
    def len(s,t): return (2 if s.isarc(t) else 1)*s.row+s.off[t]
    def dirs(s,e): X=s.M.id;return sum((dig(X,j)+int(e[j]))%3*3**j for j in range(s.M.k))
    def shift(s,v,n):
        """n >= 2 plain stages that add the vector v to the digits; returns the map"""
        k=s.M.k;v=(np.array(v)-(n-2))%3;ms=[s.M.P]*(n-2)+[s.dirs(np.where(v==0,1,-v)),s.dirs(np.where(v==0,-1,-v))];return ms
    def do(s,ms):
        for m in ms:s.plain(m)
    def fullsort(s,want,n=None,side=None):
        """want {position: strand}, the others anywhere (even)"""
        w=s.w;where={int(t):x for x,t in enumerate(s.t)};d=np.full(w,-1)
        for p,t in want.items(): d[where[t]]=p
        used=set(want);free=[x for x in range(w) if d[x]<0]
        for x in free:
            if x not in used: d[x]=x;used.add(x)
        rest=iter([p for p in range(w) if p not in used])
        for x in free:
            if d[x]<0:d[x]=next(rest)
        seen=np.zeros(w,bool);o=0
        for x in range(w):
            c=0
            while not seen[x]: seen[x]=True;x=d[x];c+=1
            o^=(c>0 and c%2==0)
        if o:
            assert len(free)>1,'odd';a,b=free[:2];d[[a,b]]=d[[b,a]]
        r0=s.row
        for st in sort(s.M.k,d): s.do(stages(s.M.k,st))
        u=s.row-r0
        if n is None: s.fill(2 if side is None or side==s.side else 3)
        else:
            if n-u<2: raise Stop('sorting takes %d stages, %d given'%(u,n))
            s.fill(n-u)
        assert all(s.t[p]==t for p,t in want.items());return u
def back(orig,m): o=np.empty_like(orig);o[m]=orig;return o
def upper(M,part,S,adj,side,seed,s33,size,way,info):
    rnd=random.Random(seed);nr=np.random.default_rng(seed);k,w,q,P,I=M.k,M.w,M.q,M.P,M.I
    lv=[v for v in sorted(part) if len(adj[v])==1];rnd.shuffle(lv);br={v:len(adj[v]) for v in sorted(part) if len(adj[v])>1}
    z,c,pairs,g=give_out(br,lv,side);own=lambda v:[x for x in g[v] if side[x]==side[v]];oth=lambda v:[x for x in g[v] if side[x]!=side[v]]
    b=Rows2(M,side[z if c is None else c],size)
    if c is None: b.t[q]=b.strand(z);b.node[z]=(b.side,b.A[b.side]+q);b.plain(P);info['centre leaf']+=1
    else: b.branch([(c,br[c],own(c),[])],True);info['centre branch']+=1
    pv={v for p in pairs for v in p};J=[]
    for gr in [(v,) for v in br if v!=c and v not in pv]+pairs:
        G=[(v,br[v],own(v),oth(v)) for v in gr];pos=[]
        for r,x in zip([q] if len(gr)==1 else [q-4,q-1],G): pos+=[r]+places(q,r,len(x[2]),len(gr))
        if len(gr)==1:pos+=[int(I[i]) for i in range(len(G[0][3]))]
        assert len(set(pos))==len(pos);J.append((G,pos,side[gr[0]]));info['row 5.%d'%len(gr)]+=1
    def arcs(): a=b.arcs();rnd.shuffle(a);return a
    if way=='A':
        for G,pos,sd in J:b.route(dict(zip(pos,arcs())),side=sd);b.branch(G,False)
    else:
        i=0;Y=w**.5
        while i<len(J):
            batch=[J[i]];i+=1
            while i<len(J) and sum(len(x[1]) for x in batch)+len(J[i][1])<=Y: batch.append(J[i]);i+=1
            info['batches']+=1;info['longest batch']=max(info['longest batch'],len(batch))
            orig=np.arange(w);need=[];plan=[];sd=batch[0][2]     # orig: position at the start of the batch, -1 for a strand that began since
            for j,(G,pos,sj) in enumerate(batch):
                if j:
                    n=2 if sd==sj else 3
                    for _ in range(10**4):
                        v=nr.integers(0,3,k);ms=b.shift(v,n);o=orig
                        for m in ms:o=back(o,m)
                        if (o[pos]>=0).all(): break
                    else: raise Stop('no translation')
                    orig=o;plan.append(ms);sd=sj
                need+=[int(x) for x in orig[pos]]
                nb=len(G[0][3]) if len(G)==1 else 0;o=np.full(w+nb,-1);keep=np.ones(w,bool)
                keep[[p for p in pos if int(P[p])>=nb or p in(q,)]]=False  # strands that end in this row
                X=np.arange(w);o[P[X[keep]]]=orig[keep];o[:nb]=-1;sd^=1
                if nb: u=np.empty(w,int);u[P]=o[nb:];o=u;sd^=1
                orig=o
            assert len(set(need))==len(need);a=arcs();assert len(a)>=len(need)
            planned=set(a[:len(need)]);use=iter(a);b.fullsort({p:next(use) for p in need},side=batch[0][2])
            for j,(G,pos,sj) in enumerate(batch):
                if j:b.do(plan[j-1])
                assert b.side==sj and all(int(b.t[p]) in planned for p in pos);b.branch(G,False)
    for _ in range(s33):
        if way=='A':
            a=sorted(b.arcs(),key=b.len);b.route({q:a[0],q+1:a[1]})
        else:
            T=[int(t) for t in b.t];lim=8*b.row;ok=[b.isarc(t) and b.len(t)<=lim for t in T]
            for x in range(0,w,3):
                if all(ok[x:x+3]):
                    p=next(p for p in range(3) if b.end[T[x+p]]!=T[x+(p+1)%3]);y=x+p;v=[(1-dig(y,j))%3 for j in range(k)];b.do(b.shift(v,2));assert b.t[q]==T[y] and b.t[q+1]==T[x+(p+1)%3];break
            else: raise Stop('no line of short arcs')
        b.two_more()
    return b
def build(S,k,way,seed=1,lo=None):
    M=Maps.c.setdefault(k,Maps(k));w,q=M.w,M.q;N=sum(l for *_,l in S);adj,side=colour(S);rnd=random.Random(seed);nr=np.random.default_rng(seed);info=collections.Counter()
    lam=[l for *_,l in S];z2=max((v for v in adj if len(adj[v])==1));last=adj[z2][0];order=[i for i in range(len(S)) if i!=last]+[last];m=len(S)
    X=collections.Counter();size=w*w*60 if way=='B' else w*w*(16*k+40)
    t2=Rows2(M,side[z2],3*w*w);t2.t[q]=t2.strand(z2);t2.node[z2]=(t2.side,t2.A[t2.side]+q);t2.plain(M.P)
    f=upper(M,set(adj)-{z2},S,adj,side,seed,0,size,way,X).F
    s=(N-f-t2.F)*pow(2,-1,w)%w;b=upper(M,set(adj)-{z2},S,adj,side,seed,s,N,way,info);assert (N-b.F-t2.F)%w==0;R=(N-b.F-t2.F)//w;base=b.row
    bad=max([b.len(t) for t in b.arcs()]+[0])/base
    # shares
    lab={}
    for v in set(adj)-{z2}:
        tk=[int(t) for t in b.t if b.end[int(t)]==('S',v)];assert len(tk)==len(adj[v])
        for t,i in zip(tk,adj[v]):lab[t]=i
    A=b.arcs();C=t2.arcs();rnd.shuffle(A);caps={};F=0;L=0;e={};share={}
    for i in order[:-1]:
        E=[t for t in lab if lab[t]==i and not b.isarc(t)];caps[i]=[C.pop()];F+=sum(b.len(t) for t in E)+2*R+t2.len(caps[i][0]);L+=lam[i];n=2
        while A and C:
            d=2*R+b.len(A[-1])+t2.len(C[-1])
            if abs(L-F-d)>=abs(L-F):break
            t=A.pop();lab[t]=lab[b.end[t]]=i;caps[i].append(C.pop());F+=d;n+=2
        assert (L-F)%2==0;e[i]=(L-F)//2;share[i]=n
        if abs(e[i])>.6*R: raise Stop('share %.2f R'%(e[i]/R))
    for t in A: lab[t]=lab[b.end[t]]=last
    caps[last]=C;share[last]=1+2*len(A)
    if min(share.values())<12: raise Stop('shares %s'%share)
    K=2*(20*k*k-22*k+3)+2 if way=='B' else None;D=4 if way=='B' else 4*(8*k+2)+4;Kl=K if way=='B' else int(.8*(w-2)*(8*k+2));Q=4*(K+3) if way=='B' else None
    open_=lambda r:way=='A' or r%Q>K+2
    lo=K+3 if way=='B' else D
    ev=[];used=[]
    for a,i in enumerate(order[:-1]):
        j=order[a+1]
        for _ in range(20000):
            x=rnd.randint(int(.05*R),int(.3*R))*(1 if e[i]>=0 else -1);u=[]
            for d in (e[i]+x,-x):
                p=rnd.randint(max(lo,lo+d),min(R-Kl-3,R-Kl-3+d)) if R-Kl-3-abs(d)>lo else None
                if p is None: break
                u+=[(p,i,j),(p-d,j,i)]
            r=[y[0] for y in u]
            if len(r)==4 and all(open_(y) for y in r) and all(abs(y-z)>=D for n,y in enumerate(r) for z in used+r[:n]):break
        else: raise Stop('no places, R = %d, height %d, e = %.2f R'%(R,base,e[i]/R))
        ev+=u;used+=r
    ev.sort();least=w;block=[4,5,3,7];dn=np.empty(w,int);X0=np.arange(w);mid=np.full(w,-1)
    for y,x in M.up: mid[y]=x
    eta=np.full(w,-1);keepd=[(x,y) for x,y in M.dn if x-(q-4) not in(1,2)];keep={x:y for x,y in keepd}
    for y in range(w): eta[y]=keep.get(int(mid[y]),-1)           # exchange row as a map from the row above to the row below; -1: joined
    def pick(i,skip=()):
        """4 strands of 4 different arcs of stretch i"""
        o=[t for t in map(int,b.t) if lab[t]==i and b.isarc(t) and t<b.end[t] and t not in skip and b.end[t] not in skip]
        if len(o)<4: raise Stop('stretch %d short of arcs'%i)
        return rnd.sample(o,4)
    def swap(i,j):
        x,y=b.exchange()
        for t in x:lab[t]=j
        for t in y:lab[t]=i
    if way=='A':
        for r,i,j in ev: least=min(least,*collections.Counter(lab[int(t)] for t in b.t).values());b.route(dict(zip(block,pick(i))),base+r-1-b.row);swap(i,j)
    else:
        n=0
        while n<len(ev):
            zone=ev[n][0]//Q;g=[x for x in ev[n:] if x[0]//Q==zone];n+=len(g);b.fill(base+zone*Q-b.row) if base+zone*Q-b.row!=1 else None
            orig=np.arange(w);now=zone*Q+K;plan=[];want={};skip=set();info['zones']+=1;info['most rows in a zone']=max(info['most rows in a zone'],len(g))
            for r,i,j in g:
                for _ in range(10**4):
                    v=nr.integers(0,3,k);o=orig
                    V=b.shift(v,r-1-now)
                    for m_ in V[-2:] if len(V)<3 else V: o=back(o,m_)
                    if (o[block]>=0).all(): break
                else: raise Stop('no translation')
                t=pick(i,skip);skip|=set(t);skip|={b.end[x] for x in t}
                for p,x in zip(block,t):want[int(o[p])]=x
                plan.append((V,i,j));u=np.full(w,-1);z=eta>=0;u[eta[z]]=o[z];orig=u;now=r+1
            assert len(want)==4*len(g);b.fullsort(want,n=base+zone*Q+K-b.row)
            for V,i,j in plan: b.do(V);assert set(int(b.t[p]) for p in block)<=skip;least=min(least,*collections.Counter(lab[int(t)] for t in b.t).values());swap(i,j)
    # the end
    pos={int(t):w-1-x for x,t in enumerate(t2.t)};want={}
    zt=next(int(t) for t in t2.t if not t2.isarc(int(t)))
    for i in range(m):
        E=[int(t) for t in b.t if lab[int(t)]==i and not b.isarc(int(t))];a=[int(t) for t in b.t if lab[int(t)]==i and b.isarc(int(t)) and t<b.end[int(t)]]
        up=E[:1]+[x for t in a for x in(t,b.end[t])]+E[1:];dn_=[x for t in caps[i] for x in(t,t2.end[t])]+([zt] if i==last else [])
        assert len(up)==len(dn_)==share[i]
        for t,x in zip(up,dn_):want[pos[x]]=t
    ps={int(t):x for x,t in enumerate(b.t)};pm=[ps[want[x]] for x in range(w)];seen=set();odd=0
    for x in range(w):
        n=0
        while x not in seen:seen.add(x);x=pm[x];n+=1
        odd^=n>0 and n%2==0
    if odd:
        t=b.arcs()[0];u=b.end[t];x,y=(next(x for x in want if want[x]==z) for z in(t,u));want[x],want[y]=u,t
    n=base+R-b.row
    if way=='A': b.route(want,n)
    else: b.fullsort(want,n)
    assert b.side==t2.side,'side of z2'
    a,ap,a2,a2p=b.A[b.side],b.A[1-b.side],t2.A[t2.side],t2.A[1-t2.side];l2,h2=t2.lo[:t2.F],t2.hi[:t2.F]
    if b.side==0: l,h=a+a2+w-1-l2,ap+a2p-1-h2
    else: l,h=ap+a2p-1-l2,a+a2+w-1-h2
    b.lo[b.F:]=l;b.hi[b.F:]=h
    return b.lo,b.hi,N,dict(way=way,w=w,N=N,m=m,degrees=sorted((len(adj[v]) for v in adj if len(adj[v])>1),reverse=True)[:4],s=s,height=base,R=R,longest_arc=round(bad,2),shares=(min(share.values()),max(share.values())),least=least,info=dict(info))
SP=lambda *l:[(0,i+1,x) for i,x in enumerate(l)]
def shape(L,r,big=0):
    E=[(0,i) for i in range(1,4+big)];n=4+big;lv=3+big
    while lv<L:
        i=r.randrange(len(E));u,v=E.pop(i);E+=[(u,n),(n,v),(n,n+1)];n+=2;lv+=1
    return E
def one(S,k,way,seed=1):
    t=time.time()
    try:r=build(S,k,way,seed)
    except Stop as e: print('stop',way,'m',len(S),e,flush=True);return 'stop'
    f=final(*r[:3],S);print(f,r[3],'%ds'%(time.time()-t),flush=True);return f
if __name__=='__main__':
    c=collections.Counter()
    if sys.argv[1]=='random':
        way,k,n,R,seed=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]);r=random.Random(seed)
        for _ in range(n):
            L=r.randint(3,(3**k//14+3)//2);E=shape(L,r,r.choice((0,0,L//2) if L>5 else (0,)));f=r.choice((1,1.01,1.5));x=[r.uniform(1,f) for _ in E];N=R*3**k;S=[(u,v,int(N*y/sum(x))+r.randrange(2)) for (u,v),y in zip(E,x)];c[one(S,k,way,r.randrange(10**6))]+=1
    if sys.argv[1]=='spider':
        way,k,d,l=sys.argv[2],*map(int,sys.argv[3:6]);c[one(SP(*[l+i%2 for i in range(d)]),k,way)]+=1
    print(dict(c))
