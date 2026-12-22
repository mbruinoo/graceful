#!/usr/bin/env python3
"""slots.py : slot sets, bottom up.  For a rooted branch (B,b), n nodes, far = nodes at even distance from b, near = the rest:
  Sig(B) = slots t of b, counted from outside on its side, for which a line with a throat is known (0 <= t < far)
  G(B)   = numbers s of slots beyond b for which any graceful line is known (0 <= s < n); contains Sig(B) and s -> n-1-s
Rules (WRITEUP.md), each keeps a recipe, so that the line can be written out and checked:
  tab   exact table, at most CAP nodes                        arm   half-combs (src/hub); bare legs for G
  flip  inside out: t -> far-1-t in Sig, s -> n-1-s in G
  join  roots of X and C joined by an edge:  d in Sig(X), d in Sig(C)  gives far(X)-1-d  and near(C)+d
        d in Sig(X), d in G(C)  gives  far(X)-1-d in G;       d in G(X), d in Sig(C)  gives  near(C)+d in G
  top   a piece P of at most CAP nodes, root on slot t, node p at depth d, C hung on p, d in Sig(C) (or G(C)):  t in Sig (or G)
  top2  the same with two branches C1, then C2, hung on two nodes of P
  seg   a segment = branch of b minus the branch of c below it, c hung on p.  J = set of pairs (slot t of b, depth d of p).  Segments compose
        (outer (t,d1), inner (d1,d) gives (t,d)) and turn inside out (t -> far-1-t, d -> count-1-d); then C is hung with d in Sig(C) or G(C)
v on slot 0 of the whole tree is the question 'is 0 in G(T,v)'."""
import sys,itertools,random
from e2e import *
L_.profile.restype=ctypes.c_ulonglong
CAP=12;LIM=150000;TOP2=True;SEG=True;WIDE=True
def bits(x):
    r=[]
    while x: b=x&-x;r.append(b.bit_length()-1);x^=b
    return r
_prof={}
def profile(par,t,p):
    k=(tuple(par),t,p)
    if k not in _prof:
        M=len(par)-1;w=(I*((M+1)*(M+2)))();dn=I(0);m=L_.profile(M,t,(I*(M+1))(*par),p,ctypes.c_long(LIM),w,ctypes.byref(dn))
        _prof[k]=(m,{d:[w[d*(M+1)+i] for i in range(1,M+1)] for d in bits(m)})
    return _prof[k]
_prof2={}
def profile2(par,t,p,q):
    k=(tuple(par),t,p,q)
    if k not in _prof2:
        M=len(par)-1;g=(I*13)();w=(I*(169*(M+1)))();L_.profile2(M,t,(I*(M+1))(*par),p,q,ctypes.c_long(LIM//3),g,w)
        _prof2[k]={(d,e):[w[(d*13+e)*(M+1)+i] for i in range(1,M+1)] for d in range(13) for e in bits(g[d])}
    return _prof2[k]
class Slots:
    def __init__(s,T,rng=None):
        s.T=T;s.r=rng;s.J={};s.rec={};s.sg={};s.gr={};s.done=set();s.S=[0]*T.n;s.G=[0]*T.n;s.F=[0]*T.n;s.N=[0]*T.n
        for u in reversed(T.order):
            s.F[u]=1+sum(s.N[w] for w in T.ch[u]);s.N[u]=sum(s.F[w] for w in T.ch[u])
        for u in reversed(T.order):
            if u!=T.v: s.S[u],s.G[u]=s.branch(u,T.ch[u])
    def key(s,b,kids): return b,frozenset(kids)
    def get(s,b,kids): k=s.key(b,kids);return s.sg.get(k,0),s.gr.get(k,0)
    def far(s,kids): return 1+sum(s.N[w] for w in kids)
    def num(s,kids): return 1+sum(s.T.size[w] for w in kids)
    def addG(s,key,t,r,n):
        for x,y in ((t,r),(n-1-t,('flipG',t))):
            if not s.gr.get(key,0)>>x&1: s.gr[key]=s.gr.get(key,0)|1<<x;s.rec['G',key,x]=y
    def add(s,key,t,r,far,n):                             # a recipe is never replaced, so recipes only lean on older ones
        for x,y in ((t,r),(far-1-t,('flip',t))):
            if not s.sg.get(key,0)>>x&1:
                s.sg[key]=s.sg.get(key,0)|1<<x;s.rec['S',key,x]=y;s.addG(key,x,('S',x),n)
    def table(s,b,kids,hang=()):
        N=[b]
        for u in N: N+=[w for w in (kids if u==b else s.T.ch[u]) if w not in hang]
        return N
    def par(s,N): ix={u:i+1 for i,u in enumerate(N)};return [0]+[ix[s.T.par[u]] if i else 0 for i,u in enumerate(N)]
    def exact(s,b,kids):
        key=s.key(b,kids)
        if key not in s.done:
            s.done.add(key);N=s.table(b,kids);far=s.far(kids);P=s.par(N);n=len(N)
            for t in range((far+1)//2):
                m,w=profile(P,t,1)
                if m: s.add(key,t,('tab',N,w[bits(m)[0]]),far,n)
            for t in range((n+1)//2):
                if not s.gr.get(key,0)>>t&1:
                    o=fill(P,t,0,[0]*(n+1),[0]*(n+1),[0]*16,lim=LIM)[1]
                    if o: s.addG(key,t,('tab',N,o[1:]),n)
        return s.get(b,kids)
    def hangs(s,b,kids):
        """all choices of one or two hung branches that leave at most CAP nodes on top"""
        T=s.T;n=s.num(kids);B=[];st=list(kids)
        while st:
            u=st.pop()
            if T.size[u]>1: B.append(u);st+=T.ch[u]
        B.sort(key=lambda u:-T.size[u]);R=[(u,) for u in B if n-T.size[u]<=CAP]
        if TOP2:
            for i,u in enumerate(B):
                if 2*T.size[u]<n-CAP: break
                for w in B[i+1:]:
                    if T.size[u]+T.size[w]<n-CAP: break
                    x=w
                    while x!=u and x!=b: x=T.par[x]
                    if x!=u and T.size[w]>3: R.append((u,w))
        return R
    def full(s,b,kids): return s.sg.get(s.key(b,kids),0)==(1<<s.far(kids))-1 and s.gr.get(s.key(b,kids),0)==(1<<s.num(kids))-1
    def tops(s,b,kids,budget=60):
        T=s.T;key=s.key(b,kids)
        if ('t',key) in s.done: return
        s.done.add(('t',key));H=s.hangs(b,kids)
        if len(H)>budget: H=H[:budget//2]+(s.r or random).sample(H[budget//2:],budget//2)
        for cs in H:
            if s.full(b,kids) or b==T.v and s.gr.get(key,0)&1: return
            s.top(b,kids,cs)
    def top(s,b,kids,cs):
        """P = b + kids without the branches cs; one branch C, or two, hung on P"""
        T=s.T;key=s.key(b,kids);far=s.far(kids);n=s.num(kids);N=s.table(b,kids,cs);P=s.par(N);ix={u:i+1 for i,u in enumerate(N)};f1=sum(1 for u in N if T.col[u]==T.col[b])
        for t in range(f1 if b!=T.v else 1):
            S0,G0=s.get(b,kids)
            if S0>>t&1: continue
            if len(cs)==1:
                c=cs[0];p=T.par[c];m,w=profile(P,t,ix[p])
                x=m&s.S[c]
                if x: d=bits(x)[0];s.add(key,t,('top',N,w[d],[(p,c,d,'S')]),far,n);continue
                x=m&s.G[c]
                if x and not G0>>t&1: d=bits(x)[0];s.addG(key,t,('top',N,w[d],[(p,c,d,'G')]),n)
            else:
                for c,e in ((cs[0],cs[1]),(cs[1],cs[0])):
                    p,q=T.par[c],T.par[e];sh=s.F[c] if T.col[c]==T.col[q] else s.N[c];hit=None
                    for (d,f),w in profile2(P,t,ix[p],ix[q]).items():
                        if s.S[c]>>d&1:
                            if s.S[e]>>(f+sh)&1: hit=(d,f+sh,w,'S');break
                            if not hit and s.G[e]>>(f+sh)&1: hit=(d,f+sh,w,'G')
                    if hit:
                        r=('top',N,hit[2],[(p,c,hit[0],'S'),(q,e,hit[1],hit[3])])
                        if hit[3]=='S': s.add(key,t,r,far,n);break
                        s.addG(key,t,r,n)
    # ---- segments -----------------------------------------------------------------------------------------------
    def cnt(s,b,kids,c):
        """nodes of the segment on b's side, and on p's side"""
        T=s.T;p=T.par[c];same=(T.col[c]==T.col[b]);f=s.far(kids)-(s.F[c] if same else s.N[c]);n=s.num(kids)-T.size[c]
        return f,(f if T.col[p]==T.col[b] else n-f)
    def segs(s,b,kids,wide=True):
        """J for b + kids and every c below (wide), or only on the way down in the largest branch; then slots of b from them"""
        T=s.T;key=s.key(b,kids);
        if ('j',key) in s.done or not kids: return
        s.done.add(('j',key));c0=max(kids,key=lambda c:T.size[c]);path=[];c=c0;far=s.far(kids);n=s.num(kids)
        while T.size[c]>1:
            path.append(c)
            if not T.br[c]: break
            c=T.br[c][-1]
        if wide and WIDE:                                 # upper nodes first; branches of 2 nodes are left to the tables
            path=[c for c in kids if T.size[c]>2]
            for c in path: path+=[w for w in T.br[c] if T.size[w]>2]
            path.sort(key=lambda c:-T.size[c]);at={c:i for i,c in enumerate(path)};top=set(sorted(kids,key=lambda c:-T.size[c])[:3])
        else: at={c:i for i,c in enumerate(path)};top={c0}
        small=[];rows=1 if b==T.v else None
        for i,c in enumerate(path):
            f,g=s.cnt(b,kids,c);J=np.zeros((f,g),bool);src=np.full((f,g),-1,int);ops=[];p=T.par[c]
            def put(M,op):
                nonlocal J
                new=M&~J
                if new.any(): ops.append(op);src[new]=len(ops);J|=new
                fl=J[::-1,::-1]&~J
                if fl.any(): src[fl]=0;J|=fl
            m=n-T.size[c]
            if m<=CAP:
                N=s.table(b,kids,(c,));P=s.par(N);ip=N.index(p)+1;M=np.zeros((f,g),bool)
                for t in range(rows or f):
                    for d in bits(profile(P,t,ip)[0]): M[t,d]=True
                put(M,('base',N,ip))
            elif p==b and c in top:
                k=[w for w in kids if w!=c];X=s.branch(b,k,False)[0];M=np.zeros((f,g),bool)
                for t in bits(X): M[t,f-1-t]=True
                put(M,('root',k))
            if m>CAP and p!=b or m>CAP and b!=T.v:
                for S in s.sides(b,kids,c,m-CAP):
                    N=s.table(b,kids,(c,S));q=T.par[S];ix={u:j+1 for j,u in enumerate(N)};P=s.par(N);sh=s.F[S] if T.col[S]==T.col[p] else s.N[S];M=np.zeros((f,g),bool)
                    for t in range(min(f,rows or sum(1 for u in N if T.col[u]==T.col[b]))):
                        for d,e in profile2(P,t,ix[q],ix[p]):
                            if s.S[S]>>d&1: M[t,e+sh]=True
                    put(M,('side',N,S,sh))
            up=[];u=p
            while u!=b: up.append(u);u=T.par[u]
            for c1 in up[::-1]:                           # outer part down to c1, inner part from c1 to c
                if c1 not in at: continue
                j=at[c1]
                a=s.J.get((key,c1));k1=s.key(c1,T.ch[c1]);z=s.J.get((k1,c))
                if a is None or z is None or J.all(): continue
                if n-T.size[c1]<=2*CAP or T.size[c1]-T.size[c]<=2*CAP or j in small: w=min(a[0].shape[1],z[0].shape[0]);W=np.zeros((f,g),bool);R=(a[0][:,:w].astype(np.float32)@z[0][:w].astype(np.float32))>0;W[:R.shape[0],:R.shape[1]]=R;put(W,('comp',c1))
            if J.any():
                s.J[key,c]=(J,src,ops)
                if m<=CAP: small.append(i)
                if not s.full(b,kids):
                    x=np.array([s.S[c]>>d&1 for d in range(g)],bool);y=np.array([s.G[c]>>d&1 for d in range(g)],bool)
                    for t in np.nonzero((J&x).any(1))[0]: s.add(key,int(t),('seg',c,int(np.nonzero(J[t]&x)[0][0]),'S'),far,n)
                    for t in np.nonzero((J&y).any(1))[0]: s.addG(key,int(t),('seg',c,int(np.nonzero(J[t]&y)[0][0]),'G'),n)
    def sides(s,b,kids,c,least):
        T=s.T;on=set();u=c
        while u!=b: on.add(u);u=T.par[u]
        R=[];st=[w for w in kids if w!=c]
        while st:
            u=st.pop()
            if u==c or T.size[u]-(T.size[c] if u in on else 0)<least: continue
            if u not in on: R.append(u)
            st+=T.ch[u]
        return R[:12]
    def seg(s,b,kids,c,t,d):
        T=s.T;key=s.key(b,kids);J,src,ops=s.J[key,c];p=T.par[c];o=src[t,d]
        if o==0: A,B=s.seg(b,kids,c,J.shape[0]-1-t,J.shape[1]-1-d);return A[::-1],B[::-1]
        r=ops[o-1]
        if r[0]=='base': return s.two(b,r[1],profile(s.par(r[1]),t,r[2])[1][d])
        if r[0]=='root': return s.line(b,r[1],t)
        if r[0]=='side':
            _,N,S,sh=r;q=T.par[S];ix={u:j+1 for j,u in enumerate(N)}
            for (x,e),w in profile2(s.par(N),t,ix[q],ix[p]).items():
                if e+sh==d and s.S[S]>>x&1: break
            A,B=s.two(b,N,w);return s.inner(b,A,B,q,s.line(S,T.ch[S],x))
        c1=r[1];Z=s.J[s.key(c1,T.ch[c1]),c][0];Q=s.J[key,c1][0];w=min(Q.shape[1],Z.shape[0]);d1=int(np.nonzero(Q[t,:w]&Z[:w,d])[0][0])
        A,B=s.seg(b,kids,c1,t,d1);return s.inner(b,A,B,T.par[c1],s.seg(c1,T.ch[c1],c,d1,d))
    def inner(s,b,A,B,p,XY):
        X,Y=XY;return (A+Y,B+X) if s.T.col[p]==s.T.col[b] else (A+X,B+Y)
    def branch(s,b,ch,wide=True):
        T=s.T;key=s.key(b,ch);far=s.far(ch);n=s.num(ch)
        if n<=CAP:
            s.exact(b,ch)
            if SEG and b!=T.v and n>1: s.segs(b,ch,wide)
            return s.get(b,ch)
        if b!=T.v:
            w=T.halfcomb(b)
            if w and max(w)<=2:
                for t in range((far+1)//2):
                    if arm(''.join(map(str,w)),t): s.add(key,t,('arm',w,t),far,n)
                if not any(w):
                    for t in range((n+1)//2): s.addG(key,t,('leg',),n)
        ks=sorted(ch,key=lambda w:T.size[w]);small=[];r=1
        for w in ks:
            if r+T.size[w]<=CAP: small.append(w);r+=T.size[w]
        s.tops(b,ch)
        if SEG: s.segs(b,ch,wide)
        if s.full(b,ch) or b==T.v and s.get(b,ch)[1]&1: return s.get(b,ch)
        starts=[]
        for k in range(len(small),-1,-1): a=tuple(small[:k]);s.exact(b,a);starts.append(a)
        big=[c for c in ks if c not in small] or ks[-1:]
        for c in big[-3:]:
            sm=[w for w in small if w!=c]
            for k in range(len(sm),-1,-1):
                a=tuple(sm[:k])+(c,)
                if len(a)<len(ch): s.tops(b,a,20);starts.append(a)
        for c,e in itertools.combinations(big[-3:],2):
            a=tuple(w for w in small if w not in(c,e))+(c,e)
            if len(a)<len(ch): s.tops(b,a,20);starts.append(a)
        seen=set()
        for a in starts:
            todo=[w for w in ks if w not in a]
            os=[todo] if len(todo)<2 else list(itertools.permutations(todo)) if len(todo)<4 else [todo,todo[::-1]]+([s.r.sample(todo,len(todo)) for _ in range(4)] if s.r else [])
            for o in os:
                k=a
                if s.full(b,ch): break
                for c in o:
                    k2=k+(c,);h=(frozenset(k),c)
                    if h not in seen:
                        seen.add(h);X,Y=s.get(b,k);fx=s.far(k);K=s.key(b,k2);n2=s.num(k2);f2=s.far(k2)
                        for d in bits(X&s.S[c]): s.add(K,fx-1-d,('join',k,c,d,'S','S'),f2,n2)
                        for d in bits(X&s.G[c]): s.addG(K,fx-1-d,('join',k,c,d,'S','G'),n2)
                        for d in bits(Y&s.S[c]): s.addG(K,s.N[c]+d,('join',k,c,d,'G','S'),n2)
                    k=k2
        return s.get(b,ch)
    # ---- recipes to lines ---------------------------------------------------------------------------------------
    def line(s,b,kids,t):
        """a line with a throat as two lists, b's side first, outermost first"""
        r=s.rec['S',s.key(b,kids),t];T=s.T
        if r[0]=='flip': A,B=s.line(b,kids,r[1]);return A[::-1],B[::-1]
        if r[0]=='arm':
            a=arm(''.join(map(str,r[1])),t);N=[];u=b
            for k in r[1]: N.append(u);l=T.lv[u][:k];N+=l;nx=T.br[u] or T.lv[u][k:k+1];u=nx[0] if nx else None
            return [N[j] for j in a[0]],[N[j] for j in a[1]]
        if r[0]=='tab': return s.two(b,r[1],r[2])
        if r[0]=='top':
            A,B=s.two(b,r[1],r[2])
            for p,c,d,_ in r[3]:
                X,Y=s.line(c,T.ch[c],d)
                if T.col[p]==T.col[b]: B=B+X;A=A+Y
                else: A=A+X;B=B+Y
            return A,B
        if r[0]=='seg': A,B=s.seg(b,kids,r[1],t,r[2]);return s.inner(b,A,B,T.par[r[1]],s.line(r[1],T.ch[r[1]],r[2]))
        _,k,c,d,_,_=r;A,B=s.line(b,k,s.far(k)-1-d);X,Y=s.line(c,T.ch[c],d);return A+Y,B+X
    def two(s,b,N,o):
        T=s.T;return [u for _,u in sorted((o[i],u) for i,u in enumerate(N) if T.col[u]==T.col[b])][::-1],[u for _,u in sorted((o[i],u) for i,u in enumerate(N) if T.col[u]!=T.col[b])]
    def whole(s,b,kids,t):
        """any graceful line of the branch as one list, with t slots before b"""
        K=s.key(b,kids);r=s.rec['G',K,t];T=s.T
        if r[0]=='flipG': return s.whole(b,kids,r[1])[::-1]
        if r[0]=='S': A,B=s.line(b,kids,t);return A+B[::-1]
        if r[0]=='leg':
            n=s.num(kids);o=[None]*n;u=b
            for x in pathline(n,t): o[x]=u;u=(T.ch[u] or [None])[0]
            return o
        if r[0]=='tab': return [u for _,u in sorted(zip(r[2],r[1]),reverse=True)]
        if r[0]=='top':
            A,B=s.two(b,r[1],r[2])
            for p,c,d,k in r[3]:
                if k=='S':
                    X,Y=s.line(c,T.ch[c],d)
                    if T.col[p]==T.col[b]: B=B+X;A=A+Y
                    else: A=A+X;B=B+Y
                else:
                    X=s.whole(c,T.ch[c],d)                # d slots before c = on the side away from p
                    return A+(X[::-1] if T.col[p]==T.col[b] else X)+B[::-1]
        if r[0]=='seg':
            c=r[1];A,B=s.seg(b,kids,c,t,r[2]);X=s.whole(c,T.ch[c],r[2]);return A+(X[::-1] if T.col[T.par[c]]==T.col[b] else X)+B[::-1]
        _,k,c,d,x,y=r
        if x=='S': A,B=s.line(b,k,s.far(k)-1-d);return A+s.whole(c,T.ch[c],d)[::-1]+B[::-1]
        X,Y=s.line(c,T.ch[c],s.F[c]-1-d);return Y+s.whole(b,k,d)+X[::-1]      # C outside, its root at depth d; b with d slots of its own before it
    def finish(s):
        T=s.T;v=T.v;L=T.lv[v]
        for lv in range(0,min(4,len(L)+1)):
            kids=T.br[v]+L[:lv]
            if s.branch(v,kids)[1]&1: return s.whole(v,kids,0)+L[lv:]
        return None
def mk(adj,v=0):
    T=Tree(adj,v);T.col=[0]*T.n
    for u in T.order[1:]: T.col[u]=1-T.col[T.par[u]]
    return T
def solve_slots(adj,v):
    T=mk(adj,v);s=Slots(T);o=s.finish()
    if o: assert check(T,o),'WRONG LINE'
    return o,s
def solve_trim(adj,v,tries=16,seed=1,tl=20):
    """legs first, leaves last: some leaves and small tips wait; the rest by slot sets; then they go in at sorted gaps, alone or in pairs.  Returns (order, try, number that waited)"""
    import time
    T=mk(adj,v);n=T.n;t0=time.time()
    for k in range(tries):
        r=random.Random(seed*100+k);out=set();cap=(99,1,2,3)[k%4]
        for u in range(n):
            if u!=v and len(T.lv[u])>cap: out|=set(T.lv[u][cap:])
        for _ in range((k+3)//4):
            c=[u for u in range(n) if u!=v and u not in out and T.size[u]<=3]
            if not c: break
            u=r.choice(c);st=[u]
            for w in st: st+=T.ch[w]
            out|=set(st)
        keep=[u for u in T.order if u not in out];ix={u:i for i,u in enumerate(keep)}
        o,_=solve_slots([[ix[w] for w in adj[u] if w in ix] for u in keep],0)
        if not o: 
            if time.time()-t0>tl: break
            continue
        o=[keep[i] for i in o]
        if len(o)<n:
            z=(I*n)();c=I(0);m=L_.tail(n,(I*n)(*T.par),(I*len(o))(*o),len(o),20 if n<120 else 6,r.randint(1,10**8),1,z,ctypes.byref(c));o=list(z)[:m]
        if len(o)==n: assert check(T,o),'WRONG LINE';return o,k+1,len(out)
        if time.time()-t0>tl: break
    return None,tries,0
if __name__=='__main__':
    import time
    from models import gen,KINDS
    from concurrent.futures import ProcessPoolExecutor
    n,cnt=int(sys.argv[1]),int(sys.argv[2])
    if 'one' in sys.argv: TOP2=False
    if 'heavy' in sys.argv: WIDE=False
    if 'noseg' in sys.argv: SEG=False
    def job(a):
        k,i=a;r=random.Random(k+str(n)+'x'+str(i));A,v=gen(k,n,r);t=time.time();o,s=solve_slots(A,v);big=[u for u in range(n) if u!=v and s.T.size[u]>12]
        return k,o is not None,sum(bin(s.S[u]).count('1') for u in big),sum(s.F[u] for u in big),time.time()-t
    J=[(k,i) for i in range(cnt) for k in KINDS]
    with ProcessPoolExecutor(4) as ex: D=list(ex.map(job,J))
    print('n =',n,' kind, built %, slots reached % (branches of 13 or more nodes), seconds each')
    for k in KINDS:
        l=[d for d in D if d[0]==k];print('%-12s %6.1f %6.1f %6.2f'%(k,100*sum(d[1] for d in l)/len(l),100*sum(d[2] for d in l)/max(1,sum(d[3] for d in l)),sum(d[4] for d in l)/len(l)))
