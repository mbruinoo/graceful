"""Reader B's own builder for pendant_B.md: upper part, lost leaves, shares, exchange rows, last row.
Narrower than the page: one sorting (3-cycles, W Lemma 2) before each special row, no batches or zones;
R far below 1000h; exchange rows placed by trial. No length is corrected afterwards."""
import numpy as np, random
from rows import *
def cluster(k,cs):
    """nodes u_0..u_H of the tree one after the other, all at position q, u_j with cs[j] lost leaves"""
    w=3**k;q=w//2;th=[theta(p,k) for p in range(w)];st=[];lab={};off=0;size=[w]
    for j,c in enumerate(cs):
        lab[j,off+q]='v'
        for i in range(c): lab[j+1,i]='lost'
        st.append([(off+q,i) for i in range(c)]+[(off+p,c+th[p]) for p in range(w)]);off=c;size.append(w+c)
    return st,lab,size,off
class Part:
    def __init__(s,k,side):
        s.k=k;s.w=w=3**k;s.q=q=w//2;s.n=[0,0];s.t=0;s.ed=[];s.lost=0;s.inner=0
        s.part=[];s.node=[];s.base=[];s.tb=[];s.own=[];s.up={}   # up: strands that leave a special node upwards
        s.D=np.array([digits(p,k) for p in range(w)]);s.W3=np.array([3**j for j in range(k)])
        s.Pf=((s.D+1)%3)@s.W3;s.Pb=((s.D+2)%3)@s.W3
        # fan
        rows=[];sd=side
        info=[(0,0)];s.n[sd]=1;start=0;cnt=0
        def link(E,size,info,start,sd):
            nonlocal cnt
            o=1-sd;st=s.n[o];new=[None]*size
            for x,y in E: assert new[y] is None;new[y]=(info[x][0],info[x][1]+1)
            a=np.array(E);s._put(sd,start+a[:,0],st+a[:,1]);s.n[o]+=size
            for i in range(size):
                if new[i] is None: cnt+=1;new[i]=(cnt,0)
            s.t+=1;return new,st,o
        for h in range(1,q+1):
            E=[(h-1+i,i) for i in range(h)]+[(i,h+i) for i in range(h)]
            info,start,sd=link(E,2*h,info,start,sd)
            E=[(i,h+1+i) for i in range(h)]+[(h+i,i) for i in range(h)]
            if h==q: E=[(int(s.Pf[x]),x) for x in range(w) if x!=q]
            info,start,sd=link(E,2*h+1,info,start,sd)
        s.side=sd;s.A=start;s.sid=np.full(w,-1);by={}
        for p in range(w):
            if p!=q: x=s.new(None,info[p][1]);s.sid[p]=x;by.setdefault(info[p][0],[]).append(x)
        for a,b in by.values(): s.part[a]=b;s.part[b]=a
        assert len(by)==q
    def new(s,node,base):
        s.part.append(-1);s.node.append(node);s.base.append(base);s.tb.append(s.t);s.own.append(None);return len(s.part)-1
    def ln(s,x): return s.base[x]+s.t-s.tb[x]
    def _put(s,sd,a,b): s.ed.append((a,b) if sd==0 else (b,a))
    def edges(s): return sum(len(a) for a,b in s.ed)
    def plain(s,th):
        o=1-s.side;B=s.n[o];s._put(s.side,s.A+np.arange(s.w),B+th);s.n[o]+=s.w
        new=np.empty_like(s.sid);new[th]=s.sid;s.sid=new;s.side=o;s.A=B;s.t+=1
    def dirs(s,eps): s.plain(((s.D+np.array(eps))%3)@s.W3)
    def turnmap(s,x,j,d):
        L=np.all(np.delete(s.D,j,1)==np.delete(s.D[x],j),axis=1)
        m=np.arange(s.w);m[L]+=((s.D[L][:,j]+d)%3-s.D[L][:,j])*3**j;return m,L
    def turn(s,x,j,d):
        a,b=(s.Pf,s.Pb) if d==1 else (s.Pb,s.Pf)
        _,L=s.turnmap(x,j,d);th=a.copy();th[L]=th[L]+(s.D[b[L],j]-s.D[a[L],j])*3**j
        s.plain(th);s.plain(b)
    def cyc(s,x,y,z):
        """turned lines for the 3-cycle x->y->z->x"""
        T=[x,y,z];g=[];D=s.D
        def do(i,j,d):
            m,_=s.turnmap(T[i],j,d);g.append((T[i],j,d))
            for a in range(3): T[a]=int(m[T[a]])
        d0=[int(D[t,0]) for t in T]
        if len(set(d0))==1: do(1,0,1);do(2,0,2)
        elif len(set(d0))==2:
            a,b=[(a,b) for a in range(3) for b in range(a) if d0[a]==d0[b]][0];c=3-a-b
            i=a if np.any(D[T[a],1:]!=D[T[c],1:]) else b
            do(i,0,(3-sum(set(d0))-d0[i])%3)
        assert len({int(D[t,0]) for t in T})==3
        for j in range(1,s.k):
            for i in (1,2):
                d=int(D[T[0],j]-D[T[i],j])%3
                if d: do(i,j,d)
        r=[(T[0],0,int(D[T[1],0]-D[T[0],0])%3)]
        u=[(x,j,3-d) for x,j,d in reversed(g)];assert len(g+r+u)<=4*s.k+1
        return g+r+u
    def route(s,want,n=None,par=None):
        """want: strand -> position; in n stages, or in a number of parity par"""
        pos={int(x):p for p,x in enumerate(s.sid)};at=[int(x) for x in s.sid];done=set();seq=[]
        for x,p in want.items():
            c=pos[x]
            if c!=p:
                z=next(z for z in range(s.w) if z not in (c,p) and z not in done)
                seq+=s.cyc(c,p,z);a,b,e=at[c],at[p],at[z];at[p]=a;at[z]=b;at[c]=e
                pos[a]=p;pos[b]=z;pos[e]=c
            done.add(p)
        m=2*len(seq)
        if n is None: n=m+(par%2 and 3)
        f=n-m;assert f==0 or f>=2,(n,m)
        if f%2: [s.plain(s.Pf) for _ in range(3)];f-=3
        for _ in range(f//2): s.plain(s.Pf);s.plain(s.Pb)
        for q in seq: s.turn(*q)
        assert all(int(s.sid[p])==x for x,p in want.items())
    def row(s,R,name=None,leaves=()):
        """apply a special row; name: label -> special node; leaves: label -> list of given leaves"""
        st,lab,size=R[:3];off=R[3] if len(R)>3 else 0;born=[];name=name or {}
        cur=[int(x) for x in s.sid];S0=s.A;s.n[s.side]+=size[0]-s.w;cur+=[None]*(size[0]-s.w);w=s.w
        def arrive(r,cur,downs):
            """strands arriving in row r -> outgoing strands per node"""
            out={}
            for p,ups in enumerate(cur):
                ups=[] if ups is None or ups==-1 else ups if isinstance(ups,list) else [ups]
                l=lab.get((r,p));nd=downs.get(p,0)
                if l=='lost': assert nd==0 and len(ups)==1 and s.node[ups[0]] in name.values();continue
                if l is not None:
                    v=name[l] if l[0]=='v' else leaves[l,r].pop()
                    for u in ups:
                        m=s.part[u]
                        if m>=0: assert s.node[u] is None;s.node[m]=v;s.base[m]+=s.ln(u);s.part[m]=-1;s.up[m]=1
                        else: assert s.node[u]==v;s.inner+=1
                    assert l[0]=='v' or (nd==0 and len(ups)==1)
                    out[p]=[s.new(v,0) for _ in range(nd)]
                elif len(ups)==2:
                    a,b=ups;x,y=s.part[a],s.part[b];assert nd==0 and min(x,y)>=0 and x!=b
                    s.base[x]+=s.ln(a)+s.ln(b);s.part[x]=y;s.part[y]=x
                elif not ups:
                    if nd: assert nd==2;x,y=s.new(None,0),s.new(None,0);s.part[x]=y;s.part[y]=x;out[p]=[x,y];born.append(x)
                else: assert nd==1;out[p]=ups
            return out
        start=S0;sd=s.side
        for r,E in enumerate(st):
            dn={}
            for x,_ in E: dn[x]=dn.get(x,0)+1
            out=arrive(r,cur,dn);o=1-sd;B=s.n[o];a=np.array(E)
            s._put(sd,start+a[:,0],B+a[:,1]);s.n[o]+=size[r+1];cur=[None]*size[r+1]
            for x,y in E:
                u=out[x].pop()
                cur[y]=(cur[y] or [])+[u]
            s.t+=1;sd=o;start=B
        last=len(st)
        for i in range(off): assert lab[last,i]=='lost'
        cur=cur[off:];assert all(len(c)==1 for c in cur) and len(cur)==w
        s.lost+=sum(l=='lost' for l in lab.values())
        s.sid=np.array([c[0] for c in cur]);s.side=sd;s.A=start+off;return born
def needed(R):
    st,lab,_=R[:3];S=[p for (r,p) in lab if r==0]
    return S+[p for p,y in st[0] if lab.get((1,y),'')[:4]=='leaf' and (0,p) not in lab]
def build(T,plan,k=5,seed=1,log=print):
    """T: dict nodes {x:(side,lost list)}, stretches [(x,y,length)]; plan from lemma3.py"""
    rnd=random.Random(seed);w=3**k;q=w//2;nodes,S=T['nodes'],T['stretches'];deg={x:0 for x in nodes}
    for x,y,l in S: deg[x]+=1;deg[y]+=1
    met={}
    for x,y,l in S:
        # a cluster u_0..u_H: the first stretch that names it begins at u_0, the second at u_H (at an end node: at u_H)
        p=l
        for a in (x,y):
            H=len(nodes[a][1])-1;first=a not in met;met[a]=1
            p+=nodes[a][0]+(H if deg[a]==1 or not first else 0)
        assert p%2==0
    side={x:nodes[x][0] for x in nodes};lost={x:nodes[x][1] for x in nodes}
    z2,cen,rows=plan['z2'],plan['centre'],plan['rows']
    Np=sum(l for *_,l in S)+sum(len(c)-1 for c in lost.values())
    def first(R,part,vs,gl,route):
        L={};
        for i,v in enumerate(vs):
            own=[x for x in gl[i] if side[x]==side[v]];oth=[x for x in gl[i] if side[x]!=side[v]]
            for lb in {'leaf','leaf%d'%i}: L[lb,0]=own;L[lb,1]=oth
        if route:
            need=needed(R);arcs=[x for x in map(int,part.sid) if part.part[x]>x];rnd.shuffle(arcs)
            part.route(dict(zip(arcs,need)),par=(part.side+side[vs[0]])%2)
        assert part.side==side[vs[0]]
        part.row(R,{'v':vs[0],'v0':vs[0],'v1':vs[-1]},L);assert not any(L.values())
    def rowfor(v,gl):
        a=sum(side[x]==side[v] for x in gl);b=len(gl)-a;c=lost[v]
        if len(c)>1: assert a+b==0;return cluster(k,c)
        if a%2: assert b==0;return odd(k,a,c[0])
        return even(k,a,b,c[0])
    U=Part(k,side[cen]);first(rowfor(cen,plan['given'].get(cen,[])),U,[cen],[plan['given'].get(cen,[])],False)
    for vs in rows:
        gl=[plan['given'].get(v,[]) for v in vs]
        R=rowfor(vs[0],gl[0]) if len(vs)==1 else pair(k,deg[vs[0]],deg[vs[1]])
        first(R,U,vs,gl,True)
    def second(sd):
        V=Part(k,sd);c=lost[z2]
        V.row(cluster(k,c) if len(c)>1 else even(k,0,0,c[0]),{'v':z2});return V
    V=second(0);u2=V.edges()-V.lost
    s=(Np-(U.edges()-U.lost)-u2)*pow(2,-1,w)%w
    for _ in range(s):
        best=None
        for x in range(w):
            y=x-2 if x%3==2 else x+1
            a,b=int(U.sid[x]),int(U.sid[y])
            if min(U.part[a],U.part[b])>=0 and U.part[a]!=b:
                m=max(U.ln(a)+U.ln(U.part[a]),U.ln(b)+U.ln(U.part[b]))
                if best is None or m<best[0]: best=(m,x)
        v=(U.D[q]-U.D[best[1]])%3
        U.dirs([{0:1,1:2,2:1}[int(d)] for d in v]);U.dirs([{0:2,1:2,2:1}[int(d)] for d in v])
        U.row(two_more(k))
    R=Np-(U.edges()-U.lost)-u2;assert R%w==0;R//=w;h=U.t
    V=second(0)
    if V.side!=(U.side+R)%2: V=second(1)
    assert V.side==(U.side+R)%2
    # is z2 on its side?  z2 sits in row 2q of its part
    # shares
    inc={x:[] for x in nodes};m=len(S)
    order=[i for i in range(m) if z2 not in S[i][:2]]+[i for i in range(m) if z2 in S[i][:2]]
    for i in range(m):
        for x in S[i][:2]: inc[x].append(i)
    ends={i:[] for i in range(m)};arcs=[]
    for x in map(int,U.sid):
        if U.part[x]<0: v=U.node[x];i=inc[v].pop(0 if x in U.up or len(lost[v])==1 else -1);U.own[x]=i;ends[i].append(x)
        elif U.part[x]>x: arcs.append(x)
    assert not any(inc[x] for x in nodes if x!=z2)
    caps=[(x,int(V.part[x])) for x in map(int,V.sid) if V.part[x]>x]
    ql=lambda c:V.ln(c[0])+V.ln(c[1]);al=lambda a:U.ln(a)+U.ln(U.part[a])
    longest=max(map(al,arcs));Lam=F=0;e=[];mine={}
    for i in order[:-1]:
        Lam+=S[i][2];a,b=ends[i];mine[i]=[caps.pop()];F+=2*R+U.ln(a)+U.ln(b)+ql(mine[i][0]);n=1
        while Lam-F>R+(al(arcs[-1])+ql(caps[-1]))/2:
            a=arcs.pop();c=caps.pop();mine[i].append(c);U.own[a]=U.own[U.part[a]]=i;F+=2*R+al(a)+ql(c);n+=1
        assert (Lam-F)%2==0;e.append((Lam-F)//2)
    im=order[-1];mine[im]=caps
    for a in arcs: U.own[a]=U.own[U.part[a]]=im
    assert len(caps)==len(arcs)
    share=[2*len(mine[i])+(i==im) for i in order];assert sum(share)==w
    # exchange rows
    X={};D=4*(8*k+2)+6;hi=R-(w-2)*(8*k+2)-10;x0=R//10
    def put(i,d):
        for _ in range(20000):
            r=rnd.randrange(D,hi);r2=r-d
            if D<=r2<hi and abs(d)>=D and all(min(abs(r-y),abs(r2-y))>=D for y in X):
                X[r]=(order[i],order[i+1]);X[r2]=(order[i+1],order[i]);return
        raise SystemExit('no room')
    for i in range(m-1): x=x0 if e[i]>=0 else -x0;put(i,e[i]+x);put(i,-x)
    now=0
    for r in sorted(X):
        a,b=X[r];free=[x for x in map(int,U.sid) if U.own[x]==a and U.part[x]>x];rnd.shuffle(free);assert len(free)>=4
        U.route(dict(zip(free[:4],(4,5,3,7))),n=r-1-now)
        g=U.row(exchange(k));assert len(g)==2
        for x,i in zip(g,(b,a)): U.own[x]=U.own[U.part[x]]=i
        now=r+1
    # last row
    pv={int(x):w-1-p for p,x in enumerate(V.sid)};want={}
    for i in order:
        A=[x for x in map(int,U.sid) if U.own[x]==i and U.part[x]>x];ex=[x for x in map(int,U.sid) if U.own[x]==i and U.part[x]<0]
        x=ex[0];C=mine[i];assert len(A)==len(C)-(i!=im) and len(ex)==1+(i!=im)
        for j,(c,d) in enumerate(C):
            want[x]=pv[c]
            if j<len(A): want[A[j]]=pv[d];x=U.part[A[j]]
            else: x=ex[1];want[x]=pv[d]
        if i==im: want[x]=pv[next(y for y in map(int,V.sid) if V.part[y]<0)]
    assert sorted(want.values())==list(range(w))
    perm=[want[int(x)] for x in U.sid];seen=set();cy=0
    for p in range(w):
        if p not in seen:
            cy+=1
            while p not in seen: seen.add(p);p=perm[p]
    if (w-cy)%2: a=next(x for x in map(int,U.sid) if U.own[x]==im and U.part[x]>=0);b=U.part[a];want[a],want[b]=want[b],want[a]
    keys=list(want);U.route({x:want[x] for x in keys[:-2]},n=R-now);assert all(int(U.sid[want[x]])==x for x in keys)
    # join, second part turned over
    o=U.side;A,A1=U.A,U.n[1-o];A2,A21=V.A,V.n[1-V.side];N=U.edges()+V.edges()
    assert o==V.side
    c0,c1=(np.concatenate([a[i] for a in U.ed]) for i in (0,1));d0,d1=(np.concatenate([a[i] for a in V.ed]) for i in (0,1))
    f=[None,None];f[o]=lambda x:A+A2+w-1-x;f[1-o]=lambda y:A1+A21-1-y
    x=np.concatenate([c0,f[0](d0)]);y=N-np.concatenate([c1,f[1](d1)])
    log(f'  w={w} N={N} without lost leaves {Np}; height {h}, R={R}, s={s}, longest arc {longest}, shares {share}, {len(X)} exchange rows')
    return N,np.stack([x,y],1).astype(np.int32)
