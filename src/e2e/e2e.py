#!/usr/bin/env python3
"""e2e.py : any tree, any node v -> a graceful line with v on slot 0, by rules only (WRITEUP.md section 2), or the first place where no rule applied.

A line with a throat is kept as two lists of nodes, S[0] (v first) and S[1], outermost first; every arc joins the two lists.
Steps: filling (at most `cap` new nodes, from fill.cpp), Theorem 4 of src/join, any-slot arms of src/hub, the last step without a throat
(small filling, bare leg, arm, nest and pair swap of src/tips), then leaves: clean sets doubled in place and sorted gaps.
Every finished line is checked from the definition."""
import sys,os,random,ctypes,importlib.util
from collections import Counter
import numpy as np
D=os.path.dirname(os.path.abspath(__file__))
def _imp(name,path):
    s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);sys.modules[name]=m;s.loader.exec_module(m);return m
hub=_imp('hubbuild',D+'/../hub/build.py');hub.load2();sys.path.insert(0,D+'/../tips');from anyblock import block
L_=ctypes.CDLL(D+'/out/fill.so');I=ctypes.c_int
_memo={}
def fill(par,t,al,w,grp,need,lim=60000,seed=0):
    k=(tuple(par),t,al,tuple(w),tuple(grp),tuple(need),lim,seed)
    if k in _memo: return _memo[k]
    M=len(par)-1;o=(I*(M+1))();r=L_.fill(M,t,(I*(M+1))(*par),al,(I*(M+1))(*w),(I*(M+1))(*grp),(I*16)(*need),25,ctypes.c_long(lim),seed,o)
    if len(_memo)>400000: _memo.clear()
    _memo[k]=v=(r,list(o)) if r>=0 else (r,None);return v
_arms={}
def arm(w,t):
    a=_arms.get(w)
    if a is None: a=_arms[w]=hub.Arm(w)
    return a.line(0,t)
_pl={}
def zig(m): return [i//2 if i%2==0 else m-1-i//2 for i in range(m)]
def pathline(m,s):
    """bare leg of m nodes, first node on slot s: from the any-slot arms when they have it (either way round), else a throatless filling of at most 12 nodes, else zigzag 2s+1 and again (referee A, step 2)"""
    if (m,s) in _pl: return _pl[m,s]
    r=None
    if 2*s>m-1:
        r=pathline(m,m-1-s);r=r and [m-1-x for x in r]
    elif s==0: r=zig(m)
    elif m<=12:
        f=fill([0]+list(range(m)),s,0,[0]*(m+1),[0]*(m+1),[0]*16,lim=10**8)[1]      # first node at distance m from q: s slots behind it
        r=f and [s+m-x for x in f[1:]]
    elif m>=4*s+1:                                       # zigzag on 2s+1 nodes: ends on 0 and s; q = end on 0 at depth s
        H=zig(2*s+1)[::-1];n=m-2*s-1;B=pathline(n,s)     # H[0]=s, H[-1]=0
        if B: r=[x if x<=s else x+n for x in H]+[s+1+(n-1-x) for x in B]
    else:
        l=arm('0'*m,s)
        if l:
            o=l[0]+l[1][::-1];p=[0]*m
            for i,u in enumerate(o): p[u]=i
            r=p
    if r: assert sorted(r)==list(range(m)) and r[0]==s and sorted(abs(a-b) for a,b in zip(r,r[1:]))==list(range(1,m)),(m,s,r)
    _pl[m,s]=r;return r
class Tree:
    def __init__(s,adj,v=0):
        s.n=len(adj);s.v=v;s.adj=adj;s.par=[-1]*s.n;s.ch=[[] for _ in adj];o=[v];
        for u in o:
            for w in adj[u]:
                if w!=s.par[u]: s.par[w]=u;s.ch[u].append(w);o.append(w)
        s.order=o;s.size=[1]*s.n;s.far=[1]*s.n;s.near=[0]*s.n         # far = nodes of the branch at even distance from its root
        for u in reversed(o):
            for w in s.ch[u]: s.size[u]+=s.size[w];s.far[u]+=s.near[w];s.near[u]+=s.far[w]
        s.lv=[[w for w in c if not s.ch[w]] for c in s.ch];s.br=[sorted((w for w in c if s.ch[w]),key=lambda w:s.size[w]) for c in s.ch]
        s.edges=[(s.par[u],u) for u in o[1:]]
        s.word={}
        for u in reversed(o):                            # half-comb words of whole branches
            if len(s.br[u])>1: continue
            r=s.word.get(s.br[u][0]) if s.br[u] else ''
            if r is None: continue
            k=len(s.lv[u])
            s.word[u]=(k,)+tuple(r)
    def halfcomb(s,b):
        w=s.word.get(b)
        if w is None: return None
        w=list(w)
        if sum(1 for k in w if k)==0: return None
        if len(w)>1 and w[-1]==1 and w[-2]==0: w=w[:-1]+[0,0]     # last node with one leaf = spine goes on
        elif w==[1]: w=[0,0]
        if all(k==0 for k in w[0::2]) or all(k==0 for k in w[1::2]): return w
        return None
def check(T,order):
    n=T.n
    if len(order)!=n or len(set(order))!=n or order[0]!=T.v: return False
    p=[0]*n
    for i,u in enumerate(order): p[u]=i
    return sorted(abs(p[a]-p[b]) for a,b in T.edges)==list(range(1,n))
class St:
    usetail=True;usepairs=True;reach=0;grant='';fake=False      # grant: letters of lemmas taken for granted (census only, nothing is built): A leaf, L bare leg, S any slot
    """one pass"""
    def __init__(s,T,rng,cap=12,strict=False,first=False,sl=None):
        s.T=T;s.r=rng;s.cap=cap;s.strict=strict;s.first=first;s.S=[[T.v],[]];s.line=None
        s.pb={T.v:list(T.br[T.v])} if T.br[T.v] else {};s.pl={};s.use=Counter();s.E=[]
        s.lam=1.5 if first else rng.choice([.7,1,1.5,2,3]);s.eager=first or rng.random()<.5;s.temp=0 if first else rng.choice([0,1,3])
        s.vin=set();s.sl=sl;s.most=rng.choice([4,8,12,30]);s.dead=rng.choice([5,15,40]);s.gs='S' in s.grant and (first or rng.random()<.7);s.nc=6 if first else rng.choice([4,8,12]);s.placed=1
    def where(s,q):
        for i in (0,1):
            if q in s.S[i]: j=s.S[i].index(q);return i,len(s.S[i])-1-j
    # ---- leaves -------------------------------------------------------------------------------------------------
    def arrays(s,o):
        p={u:i for i,u in enumerate(o)};a=np.array([[p[x],p[y]] for x,y in s.E]);a.sort(axis=1);return p,a[:,0],a[:,1],a[:,1]-a[:,0]
    def put(s,o,y,p,i):                                  # new leaf y of p before index i of the line
        o.insert(i,y);s.E.append((p,y));s.placed+=1;s.pl[p]-=1
        if not s.pl[p]: del s.pl[p]
    def unused(s,p): return next(w for w in s.T.lv[p] if w not in s.have)
    def leaves(s,o,cost=None,gaps=True):
        """doubling of clean sets and sorted gaps, for every node with waiting leaves; o = the line; cost(i,k): may k new nodes go in before index i?"""
        T=s.T
        while s.pl:
            done=False;P,lo,hi,ln=s.arrays(o);s.have=set(o);par=T.par
            cl={}
            for p in sorted(s.pl):
                k=s.pl[p];l=[y for y in T.lv[p] if y in P]
                C={};R={}
                for y in l: C[y]=((lo<P[y])&(P[y]<hi)).astype(int);R[y]=(ln>abs(P[y]-P[p])).astype(int)
                one=[y for y in l if (C[y]==R[y]).all()]
                sets=[(y,) for y in one]
                if not one and k%2==0: sets=[(a,b) for i,a in enumerate(l) for b in l[:i] if (C[a]+C[b]==R[a]+R[b]).all()]
                if not one and not sets and k%3==0 and len(l)<12: sets=[(a,b,c) for i,a in enumerate(l) for j,b in enumerate(l[:i]) for c in l[:j] if (C[a]+C[b]+C[c]==R[a]+R[b]+R[c]).all()]
                cl[p]=(l,C,R)
                for D_ in sets:
                    m=k//len(D_);wh=[(P[y]+(P[y]>P[p]),y) for y in D_]
                    if cost and not all(cost(i,m) for i,_ in wh): continue
                    for i,y in sorted(wh,reverse=True):
                        for _ in range(m): s.have=set(o);s.put(o,s.unused(p),p,i)
                    s.use['clone%d'%len(D_)]+=1;done=True;break
                if done: break
            if done: continue
            ps=[p for p in cl if cl[p][0]]                # one leaf each of two nodes together
            for i,p in enumerate(ps):
                for q in ps[:i]:
                    if s.pl[p]!=s.pl[q] or cost: continue
                    for a in cl[p][0]:
                        for b in cl[q][0]:
                            if (cl[p][1][a]+cl[q][1][b]==cl[p][2][a]+cl[q][2][b]).all():
                                for z,y,w in sorted(((P[a]+(P[a]>P[p]),a,p),(P[b]+(P[b]>P[q]),b,q)),reverse=True):
                                    for _ in range(s.pl[w]): s.have=set(o);s.put(o,s.unused(w),w,z)
                                done=True;break
                        if done: break
                    if done: s.use['clone1+1']+=1;break
                if done: break
            if done: continue
            if gaps:                                      # sorted gaps (never left of slot 0)
                n=len(o);W=(lo[None,:]<np.arange(1,n)[:,None])&(np.arange(1,n)[:,None]<=hi[None,:]);h=(~W).sum(1)
                mn=np.where(W,ln,n+9).min(1);mx=np.where(W,0,ln).max(1);ok=[(g+1,int(h[g])) for g in range(n-1) if mn[g]>mx[g]]
                ps=sorted(s.pl);
                if not s.first: s.r.shuffle(ps)
                for p in ps:
                    for g,hh in ok:
                        if P[p]==g+hh or P[p]==g-hh-1:
                            if cost and not cost(g,1,P[p]): continue
                            s.have=set(o);s.put(o,s.unused(p),p,g);s.use['gap']+=1;done=True;break
                    if done: break
            if not done: return False
        return True
    def midleaves(s):
        """the same while the throat is kept: sides must stay right, and (unless eager) no waiting node may sink"""
        if not s.pl or not s.E: return
        o=s.S[0]+s.S[1][::-1]
        def cost(i,k,p=None):
            l=len(s.S[0])
            if p is not None:
                if p<l and i<l or p>=l and i>l: return False      # leaf must lie on the other side
            left=i<l or (i==l and (p is not None and p>=l))
            sink=sum(1 for q in s.pb if (q in s.S[0])==left and (s.S[0].index(q)<i if left else o.index(q)>=i))
            return not sink or (s.eager and k*sink<=3)
        # the lists are rebuilt from the colours after every change
        while True:
            a=len(o);
            before=dict(s.pl);s.leaves_one=True
            s._mid(o,cost)
            if len(o)==a: break
    def _mid(s,o,cost):
        col=s.T.col
        class Stop(Exception): pass
        def c2(i,k,p=None):
            return cost(i,k,p)
        put=s.put
        n0=len(o)
        s.leaves(o,lambda i,k,p=None:c2(i,k,p) if len(o)==n0 else False)
        s.S=[[u for u in o if col[u]==0],[u for u in reversed(o) if col[u]==1]]
    # ---- pieces -------------------------------------------------------------------------------------------------
    def grow(s,q,bs,size,lv):
        """a top part of the branches bs of q: list of new nodes (parents first), with lv(p) leaves on p; small branches first, the largest waits"""
        T=s.T;N=[];st=list(bs);left={};rest={}
        N+=st
        if len(N)>size: return None
        i=0
        while i<len(N):
            u=N[i];i+=1
            if not T.ch[u]: continue
            a=lv(u);
            if len(N)+a>size: a=0 if T.br[u] else max(0,size-len(N))
            if not T.br[u] and a==0: return None
            N+=T.lv[u][:a];rest[u]=len(T.lv[u])-a;b=T.br[u]
            if not b: continue
            fit=[]
            for w in b:
                if len(N)+1+(1 if len(T.ch[w]) else 0)<=size: 
                    if T.size[w]>size-len(N) and not s.first and s.r.random()<.25: break
                    N.append(w);fit.append(w)
                else: break
            left[u]=[w for w in b if w not in fit]
        # a node put in without any of its children must wait with everything
        return N,left,rest
    def candidate(s,q,al,full=False):
        T=s.T;i,t=s.where(q);r=s.r;pb=s.pb[q]
        if al:
            if s.first or r.random()<.7: bs=[pb[0]]
            elif r.random()<.5: bs=[r.choice(pb)]
            else: bs=pb[:r.randint(1,min(4,len(pb)))]
        else: bs=list(pb)
        mode=0 if s.strict else (2 if s.first else r.choice([0,1,2,2,3,9]))
        if full: mode=99
        def lv(u):
            k=len(T.lv[u])
            if s.strict: return 0 if T.br[u] else 1
            m=min(k,mode)
            if m<k and m==1 and k%2==0 and k==2: m=2
            return max(m,0 if T.br[u] else 1)
        tot=sum(T.size[b] for b in bs)
        size=s.cap if not al or s.first else r.choice([s.cap,s.cap,r.randint(1,s.cap)])
        vl=[w for w in T.lv[q] if w not in s.vin] if q==T.v else []      # leaves of v: free at the far end, but some may be wanted inside
        vl=vl[:0 if not vl or (s.first and al) else (99 if full else (0 if s.first else r.choice([0,1,1,2])))][:max(0,size-len(bs))]
        g=s.grow(q,bs,size-len(vl),lv)
        if not g: return None
        N,left,rest=g;N=N+vl
        ix={q:0};
        for j,u in enumerate(N): ix[u]=j+1
        inner=[u for u in N if T.ch[u]]
        for u in inner:
            if u not in left and T.br[u]: left[u]=[w for w in T.br[u] if w not in ix]
        left={u:l for u,l in left.items() if l};rest={u:k for u,k in rest.items() if k}
        if not al and left: return None
        par=[0]+[ix[T.par[u]] for u in N];w=[0]*(len(N)+1);grp=[0]*(len(N)+1);need=[0]*16;G=0
        for u,l in left.items(): w[ix[u]]=2+len(l)
        for u,k in rest.items():
            m=[y for y in T.lv[u] if y in ix]
            if m and G<15:
                G+=1;need[G]=k
                for y in m: grp[ix[y]]=G
            elif al: w[ix[u]]+=1
        c,o=fill(par,t,al,w,grp,need,lim=30000 if al else 400000,seed=0 if s.first else r.randint(0,3))
        if o is None: return None
        return i,t,N,o,left,rest,bs,c
    def commit(s,c,q,al):
        i,t,N,o,left,rest,bs,_=c;T=s.T
        near=[];far=[]
        for j,u in enumerate(N): (near if T.col[u]==T.col[q] else far).append((o[j+1],u))
        s.S[i]+=[u for _,u in sorted(near)];s.S[1-i]+=[u for _,u in sorted(far,reverse=True)]
        s.note(q,N,left,rest,bs)
    def note(s,q,N,left,rest,bs):
        s.E+=[(s.T.par[u],u) for u in N];s.placed+=len(N);s.vin|={u for u in N if s.T.par[u]==s.T.v}
        l=[b for b in s.pb[q] if b not in bs]
        if l: s.pb[q]=l
        else: del s.pb[q]
        for u,x in left.items(): s.pb[u]=x
        for u,k in rest.items(): s.pl[u]=k
    def sink(s,c,q):
        """score of a candidate: how deep the waiting nodes lie afterwards"""
        T=s.T
        if c[0]=='arm' or c[0]=='thm4': N=c[1];left=c[5];rest=c[6];bs=c[4]
        else: N,left,rest,bs=c[2],c[4],c[5],c[6]
        add=[0,0]
        for u in N: add[T.col[u]]+=1
        x=0
        def pen(t,l):
            if s.sl: return t*(1+.2*len(l))+4+s.dead*sum(t>=T.far[b] for b in l)+(s.dead/2)*sum(not s.sl.G[b]>>t&1 for b in l if T.size[b]>s.cap)
            m=min(T.far[b] for b in l);b=max(T.size[b] for b in l)
            return t*(1+.2*len(l))+(8 if t>=m else 0)+(6 if t>5 and b>12 else 0)+4
        for p,l in s.pb.items():
            l2=[b for b in l if b not in bs] if p==q else l
            if l2: x+=pen(s.dep[p]+add[T.col[p]],l2)
        for u,l in left.items():
            if c[0]=='arm': return 1e9
            if c[0]=='thm4': d=c[7].get(u,0)
            else:
                i,t,_,o=c[:4];k=sum(1 for z in N if T.col[z]==T.col[q]);j=o[N.index(u)+1];d=j-(t+k+1) if T.col[u]!=T.col[q] else t+k-j
            x+=pen(d,l)
        return x+(c[7]//25*3 if c[0] not in('arm','thm4') else 0)-s.lam*(min(len(N),s.most) if s.sl else len(N))
    def special(s,q):
        """rules for all sizes that keep the throat: any-slot arms, Theorem 4"""
        T=s.T;i,t=s.where(q);r=[]
        for b in s.pb[q]:
            if s.gs and T.size[b]>s.cap and T.far[b]>t:      # granted: the whole branch goes in, its root with t slots behind it, all its leaves with it
                N=[b]
                for u in N: N+=T.ch[u]
                far=[u for u in N[1:] if T.col[u]==T.col[b]];near=[u for u in N if T.col[u]!=T.col[b]];r.append(('arm',N,near,far[:t]+[b]+far[t:],[b],{},{},1))
            if s.sl and T.size[b]>2 and s.sl.S[b]>>t&1:            # the branch is closed at once, from its slot set
                X,Y=s.sl.line(b,T.ch[b],t);r.append(('arm',X+Y,Y,X,[b],{},{}))
            w=T.halfcomb(b)
            if w and T.size[b]>s.cap:
                w2=[k if k<=2 else 2-k%2 for k in w];a=arm(''.join(map(str,w2)),t)
                if a:
                    N=[];rest={};u=b
                    for k,k0 in zip(w2,w):
                        N.append(u);l=T.lv[u][:k];N+=l
                        if k0>k: rest[u]=k0-k
                        nx=T.br[u] or T.lv[u][:1];u=nx[0] if nx else None
                    far=[N[j] for j in a[0]];near=[N[j] for j in a[1]];r.append(('arm',N,near,far,[b],{},rest))
            for y in T.br[b]:
                l=T.lv[y]
                if len(l)>=max(t,1) and len(l)+2>s.cap-2 and not(s.strict):
                    N=[b,y]+l;left={}
                    lb=[z for z in T.br[b] if z!=y]
                    if lb: left[b]=lb
                    if T.br[y]: left[y]=T.br[y]
                    r.append(('thm4',N,[y],l[:t]+[b]+l[t:],[b],left,{b:len(T.lv[b])} if T.lv[b] else {},{b:len(l)-t,y:0}))
        return r
    def last(s,q):
        """the last step: everything that waits hangs on q; no throat is needed afterwards"""
        T=s.T;i,t=s.where(q);pb=s.pb[q];tot=sum(T.size[b] for b in pb)
        for k in range(2 if s.first else 5):
            c=s.candidate(q,0,k==0 and not s.strict)
            if c:
                _,_,N,o,left,rest,bs,_=c;new=[u for _,u in sorted(zip(o[1:],N))];s.use['last fill']+=1;break
        else:
            new=None
            if len(pb)==1:
                b=pb[0];m=T.size[b];w=T.halfcomb(b)
                if w and not any(w) and m>t:
                    p=pathline(m,t)                       # first node with t slots behind it
                    if p:
                        P=[];u=b
                        while True:
                            P.append(u)
                            if not T.ch[u]: break
                            u=T.ch[u][0]
                        new=[None]*m
                        for u,x in zip(P,p): new[m-1-x]=u
                        s.use['last leg']+=1
            if new is None and all(T.halfcomb(b) and not any(T.halfcomb(b)) and T.size[b] in (2,3) for b in pb) and t<10:
                B=block(sum(T.size[b]==2 for b in pb),sum(T.size[b]==3 for b in pb),t)
                if B:
                    new=[None]*tot;by={2:[b for b in pb if T.size[b]==2],3:[b for b in pb if T.size[b]==3]}
                    for l in B:
                        u=by[len(l)].pop()
                        for x in l: new[x-t-1]=u;u=(T.ch[u] or [None])[0]
                    s.use['nest']+=1
            if new is None and s.sl and len(pb)==1 and s.sl.G[pb[0]]>>t&1:
                new=s.sl.whole(pb[0],T.ch[pb[0]],t)[::-1];s.use['last from slot set']+=1
            if new is None and s.gs and len(pb)==1 and T.size[pb[0]]>max(t,s.cap):
                N=[pb[0]]
                for u in N: N+=T.ch[u]
                m=len(N);new=N[1:];new.insert(m-1-t,N[0]);s.fake=True
            if new is None: return False
            N=new;left={};rest={};bs=pb
        a,b=s.S[i],s.S[1-i];o=a+new+b[::-1];s.line=o if i==0 else o[::-1];s.note(q,N,{},rest,list(bs));return True
    def tail(s,o):
        """what is left goes in node by node at sorted gaps, or two at a time"""
        T=s.T;n=T.n;out=(I*n)();c=I(0);s.before=len(o)
        if s.fake or n-len(o)>40: return False
        k=L_.tail(n,(I*n)(*T.par),(I*len(o))(*o),len(o),3 if s.first or n>120 else 12 if n<80 else 5,s.r.randint(1,10**8),1 if s.usepairs else 0,out,ctypes.byref(c))
        if k==n: s.line=list(out);s.use['tail']+=1;s.use.update({'tail pair':1} if c.value else {});s.late=n-len(o);return True
        s.reach=k;return False
    def run(s):
        r=s.run_()
        if r!='ok' and s.grant:
            if r=='leaf' and 'A' in s.grant: s.fake=True;return 'ok'
            if r=='branch' and 'L' in s.grant and all(s.T.halfcomb(b) and not any(s.T.halfcomb(b)) for l in s.pb.values() for b in l) and (not s.pl or 'A' in s.grant or s.leaves(s.line or s.S[0]+s.S[1][::-1])): s.fake=True;return 'ok'
        if r!='ok' and s.usetail:
            o=s.line or s.S[0]+s.S[1][::-1]
            if s.tail(o): assert check(s.T,s.line),'WRONG LINE';return 'ok'
        return r
    def run_(s):
        T=s.T
        while s.pb:
            s.midleaves()
            s.dep={}
            for i in (0,1):
                l=len(s.S[i])
                for j,u in enumerate(s.S[i]):
                    if u in s.pb: s.dep[u]=l-1-j
            if len(s.pb)==1:
                q=next(iter(s.pb))
                if s.last(q): break
            C=[]
            for q in list(s.pb):
                for c in s.special(q): C.append((s.sink(c,q)+s.temp*s.r.random(),len(C),c,q))
                for _ in range(s.nc if not s.first else 1):
                    c=s.candidate(q,1)
                    if c: C.append((s.sink(c,q)+s.temp*s.r.random(),len(C),c,q))
                if s.first:                                # one pass: also smaller pieces
                    cap=s.cap
                    for s.cap in range(cap-1,1,-2):
                        c=s.candidate(q,1)
                        if c: C.append((s.sink(c,q),len(C),c,q))
                    s.cap=cap
            if not C: return 'branch'
            _,_,c,q=min(C)
            if c[0] in('arm','thm4'):
                i,_=s.where(q);s.S[i]+=c[2];s.S[1-i]+=c[3];s.note(q,c[1],c[5],{k:v for k,v in c[6].items() if v},c[4]);s.use[c[0]]+=1
                if len(c)==8 and c[0]=='arm': s.fake=True;k=len(c[1]);s.E=s.E[:-k]+[(q,c[4][0])]
            else: s.commit(c,q,1);s.use['fill']+=1
        o=s.line or s.S[0]+s.S[1][::-1]
        if not s.leaves(o): s.line=o;return 'leaf'
        k=[w for w in T.lv[T.v] if w not in s.vin];o+=k;s.line=o             # leaves on v at the far end
        assert s.fake or check(T,o),'WRONG LINE';return 'ok'
def solve(adj,v,R=10,cap=12,strict=False,seed=1,tl=None,sl=None):
    """returns (result, number of passes used, the best pass)"""
    import time
    T=sl.T if sl else Tree(adj,v);T.col=[0]*T.n
    for u in T.order[1:]: T.col[u]=1-T.col[T.par[u]]
    best=None;t0=time.time()
    for k in range(R):
        s=St(T,random.Random(seed*1000+k),cap,strict,k==0,sl);r=s.run();s.res=r
        if r=='ok': return r,k+1,s
        if best is None or s.placed>best.placed: best=s
        if tl and time.time()-t0>tl: break
    return best.res,k+1,best
def parse(name):
    adj=[];st=[]
    for c in name:
        if c in '([':
            adj.append([]);k=len(adj)-1
            if st: adj[k].append(st[-1]);adj[st[-1]].append(k)
            st.append(k)
        elif c in ')]': st.pop()
    return adj
def name(adj,v,p=-1): return '('+''.join(sorted(name(adj,w,v) for w in adj[v] if w!=p))+')'
if __name__=='__main__':
    for a in sys.argv[1:]:
        r,k,s=solve(parse(a),0,30);print(a,r,'pass',k,dict(s.use));
        if s.line: P={u:i for i,u in enumerate(s.line)};print('  brackets',' '.join('%d-%d'%tuple(sorted((P[x],P[y]))) for x,y in s.E))
