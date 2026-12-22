#!/usr/bin/env python3
"""slots.py : slot sets.  For a rooted branch (B,b): Sig(B) = slots of b (counted from outside on its side) for which a throat line is known.  far = nodes at even distance from b, near = the rest.
Rules (WRITEUP.md section 5), each keeps a recipe so that the line can be written out:
  tab   exact table, at most CAP nodes
  arm   half-combs, src/hub
  flip  inside out: t -> far-1-t
  join  roots of X and C joined by an edge, d in Sig(X) and Sig(C): the root of X on far(X)-1-d (and, inside out, on near(C)+d)
  top   a piece P of at most CAP nodes with the root on slot t and a node p at depth d, d in Sig(C), C hung on p: root on t
v on slot 0 of the whole tree is the question 'is 0 in Sig(T,v)'; the last branch at v (or at p) needs no throat."""
import sys,itertools
from e2e import *
L_.profile.restype=ctypes.c_ulonglong
CAP=12;LIM=150000
def bits(x):
    r=[]
    while x: b=x&-x;r.append(b.bit_length()-1);x^=b
    return r
_prof={}
def profile(par,t,p):
    """par: parents of nodes 1..M (root 1, parent 0).  mask of depths of p, witnesses"""
    k=(tuple(par),t,p)
    if k not in _prof:
        M=len(par)-1;w=(I*((M+1)*(M+2)))();dn=I(0);m=L_.profile(M,t,(I*(M+1))(*par),p,ctypes.c_long(LIM),w,ctypes.byref(dn))
        _prof[k]=(m,{d:[w[d*(M+1)+i] for i in range(1,M+1)] for d in bits(m)})
    return _prof[k]
class Slots:
    def __init__(s,T):
        s.T=T;s.sig={};s.rec={};s.known={};s.done=set()                            # node -> mask of slots of its whole branch; (node,key,t) -> recipe
        s.F=[0]*T.n;s.N=[0]*T.n
        for u in reversed(T.order):
            s.F[u]=1+sum(s.N[w] for w in T.ch[u]);s.N[u]=sum(s.F[w] for w in T.ch[u])
        for u in reversed(T.order):
            if u!=T.v: s.sig[u]=s.branch(u,T.ch[u])
    # a "part" is (b, tuple of children of b that are in): all lines have b as root
    def table(s,b,kids,hang=None):
        """nodes of b + whole branches kids, minus the branch of `hang`'s child c"""
        N=[b];
        for u in N: N+=[w for w in (kids if u==b else s.T.ch[u]) if w!=hang]
        return N
    def key(s,b,kids): return b,frozenset(kids)
    def add(s,key,t,r,far):                               # a recipe is never replaced, so recipes only lean on older ones
        for x,y in ((t,r),(far-1-t,('flip',t))):
            if not s.known.get(key,0)>>x&1: s.known[key]=s.known.get(key,0)|1<<x;s.rec[key,x]=y
    def par(s,N): ix={u:i+1 for i,u in enumerate(N)};return [0]+[ix.get(s.T.par[u],0) if i else 0 for i,u in enumerate(N)]
    def exact(s,b,kids):
        key=s.key(b,kids)
        if key in s.done: return s.known.get(key,0)
        s.done.add(key);N=s.table(b,kids)
        far=1+sum(s.N[w] for w in kids);P=s.par(N)
        for t in range((far+1)//2):
            m,w=profile(P,t,1)
            if m: s.add(key,t,('tab',N,w[bits(m)[0]]),far)
        return s.known.get(key,0)
    def tops(s,b,kids,c0,small):
        """P = b + small kids + a way down into the big kid c0, a big branch C hung on its last node"""
        T=s.T;all_=tuple(small)+(c0,);key=s.key(b,all_);far=1+sum(s.N[w] for w in all_);c=c0;p=b
        while True:                                      # C = whole branch of c, hung on p
            N=s.table(b,all_,c)
            if len(N)>CAP: break
            if 1:
                P=s.par(N);ip=N.index(p)+1;f1=sum(1 for u in N if T.col[u]==T.col[b])
                for t in range(f1):
                    if s.known.get(key,0)>>t&1: continue
                    m,w=profile(P,t,ip);m&=s.sig[c]
                    if m: d=bits(m)[0];s.add(key,t,('top',N,w[d],p,c,d),far)
            if not T.br[c] : break
            p=c;c=T.br[c][-1]
        return all_,s.known.get(key,0)
    def branch(s,b,ch):
        T=s.T;key=s.key(b,ch);far=1+sum(s.N[w] for w in ch)
        if 1+sum(T.size[w] for w in ch)<=CAP: return s.exact(b,ch)
        if b!=T.v:
            w=T.halfcomb(b)
            if w and max(w)<=2 and sum(1+k for k in w)==T.size[b]:
                for t in range(far):
                    if arm(''.join(map(str,w)),t): s.add(key,t,('arm',w,t),far)
        ks=sorted(ch,key=lambda w:T.size[w]);small=[];r=1
        for w in ks:
            if r+T.size[w]<=CAP: small.append(w);r+=T.size[w]
        rest=[w for w in ks if w not in small]
        starts=[(tuple(small),s.exact(b,small),rest)]
        for c in rest or ks[-1:]:
            sm=[w for w in small if w!=c]
            for k in range(len(sm),-1,-1):
                if k in (len(sm),0,len(sm)//2):
                    a,m=s.tops(b,ch,c,sm[:k]);starts.append((a,m,[w for w in ks if w not in a]))
        for a,m,todo in starts:
            os=[todo] if len(todo)<2 else list(itertools.permutations(todo)) if len(todo)<4 else [todo,todo[::-1]]
            for o in os:
                k,x=a,m
                for c in o:
                    k2=k+(c,);fx=1+sum(s.N[w] for w in k)
                    for d in bits(x&s.sig[c]): s.add(s.key(b,k2),fx-1-d,('join',k,c,d),fx+s.N[c])
                    k,x=k2,s.known.get(s.key(b,k2),0)
                    if not x: break
        return s.known.get(key,0)
    def line(s,b,kids,t):
        """two lists, b's side first, outermost first"""
        r=s.rec[s.key(b,kids),t];T=s.T
        if r[0]=='flip': A,B=s.line(b,kids,r[1]);return A[::-1],B[::-1]
        if r[0]=='arm':
            a=arm(''.join(map(str,r[1])),t);N=[];u=b
            for k in r[1]: N.append(u);l=T.lv[u][:k];N+=l;nx=T.br[u] or T.lv[u][k:k+1];u=nx[0] if nx else None
            return [N[j] for j in a[0]],[N[j] for j in a[1]]
        if r[0] in('tab','top'):
            N,o=r[1],r[2];A=[u for _,u in sorted((o[i],u) for i,u in enumerate(N) if T.col[u]==T.col[b])][::-1];B=[u for _,u in sorted((o[i],u) for i,u in enumerate(N) if T.col[u]!=T.col[b])]
            if r[0]=='top':
                _,_,_,p,c,d=r;X,Y=s.line(c,T.ch[c],d)     # c on the side away from p
                if T.col[p]==T.col[b]: B=B+X;A=A+Y
                else: A=A+X;B=B+Y
            return A,B
        if r[0]=='join':
            _,k,c,d=r;A,B=s.line(b,k,len_far(s,b,k)-1-d);X,Y=s.line(c,T.ch[c],d);return A+Y,B+X
    def finish(s):
        """v on slot 0: a throat line of everything, or a throat line of all but one branch C at v, and C last without a throat"""
        T=s.T;v=T.v;ch=T.br[v]
        for lv in range(0,min(4,len(T.lv[v])+1)):
            kids=ch+T.lv[v][:lv];rest=T.lv[v][lv:]
            m=s.branch(v,kids)
            if m&1: A,B=s.line(v,kids,0);return A+B[::-1]+rest
            for c in ch:
                k=[w for w in kids if w!=c];x=s.branch(v,k) if k else 1
                if x&1:
                    if not k: A,B=[v],[]
                    else: A,B=s.line(v,k,0)
                    t=len(A)-1;n=T.size[c];C=s.anyline(c,t)
                    if C: return A+C+B[::-1]+rest
        return None
    def anyline(s,c,t):
        """graceful line of the branch c, read from v's side, with t slots beyond its root"""
        T=s.T;n=T.size[c]
        if t>=n: return None
        if s.sig[c]>>t&1: X,Y=s.line(c,T.ch[c],t);return Y+X[::-1]
        if s.sig[c]>>(n-1-t)&1: X,Y=s.line(c,T.ch[c],n-1-t);return X+Y[::-1]
        w=T.halfcomb(c)
        if w and not any(w):
            p=pathline(n,t);o=[None]*n;u=c
            for x in p: o[n-1-x]=u;u=(T.ch[u] or [None])[0]
            return o
        if n<=12:
            N=s.table(c,T.ch[c]);P=s.par(N);r=fill(P,t,0,[0]*(n+1),[0]*(n+1),[0]*16,lim=LIM)[1]
            if r: return [u for _,u in sorted((r[i+1],u) for i,u in enumerate(N))]
        return None
def len_far(s,b,k): return 1+sum(s.N[w] for w in k)
def mk(adj,v=0):
    T=Tree(adj,v);T.col=[0]*T.n
    for u in T.order[1:]: T.col[u]=1-T.col[T.par[u]]
    return T
def solve_slots(adj,v):
    T=mk(adj,v);s=Slots(T);o=s.finish()
    if o: assert check(T,o),'WRONG LINE'
    return o,s
if __name__=='__main__':
    import random,time
    from models import gen,KINDS
    from concurrent.futures import ProcessPoolExecutor
    n,cnt=int(sys.argv[1]),int(sys.argv[2])
    def job(a):
        k,i=a;r=random.Random(k+str(n)+'x'+str(i));A,v=gen(k,n,r);t=time.time();o,s=solve_slots(A,v);big=[u for u in s.sig if s.T.size[u]>12]
        return k,o is not None,sum(bin(s.sig[u]).count('1') for u in big),sum(s.F[u] for u in big),time.time()-t
    J=[(k,i) for i in range(cnt) for k in KINDS]
    with ProcessPoolExecutor(4) as ex: D=list(ex.map(job,J))
    print('n =',n,' kind, built %, slots reached % (branches of 13 or more nodes), seconds each')
    for k in KINDS:
        l=[d for d in D if d[0]==k];print('%-12s %6.1f %6.1f %6.2f'%(k,100*sum(d[1] for d in l)/len(l),100*sum(d[2] for d in l)/max(1,sum(d[3] for d in l)),sum(d[4] for d in l)/len(l)))
