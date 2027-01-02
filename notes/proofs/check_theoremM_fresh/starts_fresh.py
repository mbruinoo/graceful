#!/usr/bin/env python3
"""Fresh reader, Theorem M, sections 4.1 to 4.3: the written case list as a decision procedure on real
finite trees. W = the nodes of even degree, N = n-1, both read off the tree (so N = |W|+1 mod 2 is not put in).
choose() follows the page. check() knows only the tree, the marks and the numbers.
Toy: 'bad' is a mark on a node with 3 or 4 good children; f has 7 or 8 usable neighbours (leaves here)."""
import sys, random, itertools
from collections import Counter
import networkx as nx
sys.setrecursionlimit(10000)

class T:
    def __init__(s): s.a=[]
    def new(s,p=None):
        s.a.append([]); i=len(s.a)-1
        if p is not None: s.a[p].append(i); s.a[i].append(p)
        return i

class NoLine(Exception): pass

def setup(t,v,f,bad):
    a=t.a; n=len(a); par=[-1]*n; par[v]=v; q=[v]
    for x in q:
        for y in a[x]:
            if par[y]<0: par[y]=x; q.append(y)
    way=[f]
    while way[-1]!=v: way.append(par[way[-1]])
    way.reverse()
    return par,way

def choose(t,v,f,bad,usable):
    """returns (name, left dict, right dict, edges listed in order of place; '.' = usable neighbour of f)"""
    a=t.a; par,way=setup(t,v,f,bad); d=len(way)-1
    W={x for x in range(len(a)) if len(a[x])%2==0}; w_=lambda x:x in W
    big=len(W)>=12
    ch=lambda x:[y for y in a[x] if y!=par[x] or x==v and True] if x!=v else list(a[x])
    onway=set(way)
    leaf=lambda x:len(a[x])==1
    def kids(x,*no): return [y for y in ch(x) if y not in no]
    def pick(l):
        if not l: raise NoLine('no node to pick')
        return l[0]
    def good(z,k):
        g=[y for y in a[z] if y!=par[z] and y not in onway and not leaf(y) and y not in bad and (big or y not in W)
           and (big or not any(x in W for x in a[y] if x!=z))]
        if len(g)<k: raise NoLine('good children')
        return g[:k]
    U_=usable
    def S(name,L,R): return name,L,R
    N=len(a)-1
    def free(st):
        return bool(W-{x for x in st[1]+st[2] if isinstance(x,int)})
    def sig(st):
        return (sum(i for i,x in enumerate(st[1]) if isinstance(x,int) and x in W)
               +sum(N-j for j,x in enumerate(st[2]) if isinstance(x,int) and x in W))%2
    ok=lambda st: free(st) or sig(st)==0
    def first(*sts):
        for st in sts:
            if ok(st): return st
        raise NoLine('parity '+'/'.join(s[0] for s in sts))
    o='.'; e='-'
    if f==v: return S('v=f',[v],[])
    if v in bad:
        w,tt=good(v,2); k=kids(w)
        s1=S('1a',[v,f,k[0]],[w,tt])
        if ok(s1): return s1
        return S('1b',[v,k[0],f,e,k[1]],[w,o,tt])
    if d==1:
        st=S('2a',[f],[v])
        if ok(st): return st
        others=[y for y in a[v] if y!=f]; s=others[0]
        if len(others)>1 or leaf(s) or any(c not in bad for c in kids(s)): return S('2b',[s,f],[v])
        b=pick(kids(s)); c,c2=good(b,2); return S('2c',[v,b,f,pick(kids(c))],[s,c,c2])
    zs=[z for z in a[v] if z in bad]
    if zs:
        z=zs[0]; u=pick([y for y in a[v] if y!=z]); g1,g2=good(z,2); r=kids(g1)[0]; r2=kids(g2)[0]
        A=S('3a',[z,f,u],[v,g1]); B=S('3b',[z,r,f,u],[v,g1]); C=S('3c',[u,z,f,r],[v,g1,g2]); D=S('3d',[u,z,r2,f,r],[v,g1,g2])
        if big: return A
        if w_(f): return first(C,D)
        if not w_(v) or N%2==0: return first(A)
        if W-{v,z,u}: return first(A)
        return C if w_(z) else B
    w=way[1]
    ts=[y for y in a[v] if y!=w]; tn=[y for y in ts if not leaf(y)]
    if d==2:
        q=(tn or ts)[0]
        A=S('4a',[v,f],[w])
        if w_(w): return first(A,S('4b',[v,f],[q,w]))
        if not w_(f) or W-{v,f,w}: return first(A)
        return S('4c',[v,pick(kids(w,f)),f],[w])
    U=lambda p,q,u:S('U',[v,f,u],[p,q])
    if tn:                                                            # 5A
        q=tn[0]
        if big: return U(w,q,kids(w)[0])
        if w_(w)!=w_(q): return first(U(w,q,kids(w)[0]),U(q,w,kids(q)[0]))
        if w_(w) and w_(f): return first(U(w,q,kids(w)[0]))
        if not w_(w) and not w_(f): return first(U(w,q,kids(w)[0]))
        if not w_(w):
            y,b=kids(w)[:2]
            if W-{v,f,y,b}: return first(U(w,q,y))
            if w_(y): return first(U(w,q,b))
            if w_(b): return first(U(w,q,y))
            return S('5Ab',[v,y,f,e,b],[w,o,q])
        if W-{v,w,q}:
            for p,r in ((w,q),(q,w)):
                for k in kids(p):
                    if free(U(p,r,k)): return U(p,r,k)
            raise NoLine('5A x')
        u=way[2]
        if u in bad: c=good(u,1)[0]; return S('5Aa',[v,u,f,kids(q)[0]],[w,o,q,c])
        if d==3: return S('5Ap',[w,f],[v,u])
        return S('M',[w,f,q],[v,u])
    q=ts[0]; u=way[2]
    def beta(b):
        c,c2=good(b,2); r=kids(c)[0]
        return S('b1',[v,b,f,r],[w,c,c2]),S('b2',[v,b,f,r],[q,w,c,c2])
    def pis():
        L=[S('pi0',[w,f],[v,u]),S('pi1',[q,w,f],[v,u])]
        k=kids(w,u)
        if k: L.append(S('pi2',[w,f],[v,k[0],u]))
        k=kids(u,f)
        if k: L.append(S('pi3',[w,k[0],f],[v,u]))
        return first(*L)
    if len(a[w])>=3:                                                  # 5B
        bc=[b for b in kids(w) if b in bad]
        if bc:
            b=bc[0]
            if big: return beta(b)[0]
            if w_(w): return first(*beta(b))
            if not w_(b): return first(beta(b)[0])
            return first(U(w,q,pick(kids(w,b))))
        if d==3: return pis()
        if big: return U(w,q,kids(w)[0])
        if W-{v,w,f}:
            for k in kids(w):
                if free(U(w,q,k)): return U(w,q,k)
            raise NoLine('5B U')
        if not sig(U(w,q,kids(w)[0])): return U(w,q,kids(w)[0])
        d1=lambda:S('d1',[w,kids(u)[0],f,q],[v,u])
        if W=={f} or W=={v,w,f}: return d1()
        if W=={v,f}: return S('M',[w,f,q],[v,u])
        if W=={v,w}: return S('d4',[q,w,f,kids(u)[0]],[v,u,pick(kids(w,u))])
        raise NoLine('5B table')
    if u in bad: return first(*beta(u)) if not big else beta(u)[0]    # 5C
    if d==3: return pis()
    M=S('M',[w,f,q],[v,u])
    if ok(M): return M
    if W in ({w,f},{w,v,f}): return S('d1',[w,kids(u)[0],f,q],[v,u])
    if W not in ({w,v},{w,v,u}): raise NoLine('5C table')
    if len(ts)>=2: return S('e1',[ts[0],w,f,ts[1]],[v,u])
    bc=[b for b in kids(u) if b in bad]
    if bc: b=bc[0]; c,c2=good(b,2); return S('e2',[q,w,b,f,kids(c)[0]],[v,u,c,c2])
    s=way[3]
    if d==4: return S('e3',[v,u,f],[q,w,s])
    if len(a[u])>=3: return S('e4',[v,u,f,kids(s)[0]],[q,w,s,pick(kids(u,s))])
    bc=[b for b in kids(s) if b in bad]
    if bc: b=bc[0]; c,c2=good(b,2); return S('e6',[v,u,b,f,kids(c)[0]],[q,w,s,c,c2])
    g=way[4]
    if d==5: return S('e7',[q,w,s,f],[v,u,g])
    return S('e8',[q,w,s,f,kids(g)[0]],[v,u,g,pick(kids(s,g))])

def check(t,v,f,bad,usable,st):
    """None if all of Lemma S holds, else the reason"""
    a=t.a; N=len(a)-1; name,L,R=st; us=list(usable); L=list(L); R=list(R)
    for j,x in enumerate(R):
        if x=='.': R[j]=us.pop()
    pos={}
    for i,x in enumerate(L):
        if x!='-':
            if x in pos: return 'node twice'
            pos[x]=('L',i)
    for j,x in enumerate(R):
        if x in pos: return 'node twice'
        pos[x]=('R',j)
    if pos.get(v) not in (('L',0),('R',0)): return 'v not at 0'
    X=pos[f][1]
    if pos[f][0]!='L' or X>3: return 'f'
    if '-' in L[:X]: return 'left end not filled'
    if any(x in bad for x in R): return 'bad node high'
    if len(pos)>10+1: return 'too many'
    places=[];low=[]
    for x in pos:
        for y in a[x]:
            if y in pos and x<y:
                p,q=pos[x],pos[y]
                if p[0]==q[0]=='R': return 'edge high-high'
                if p[0]==q[0]: low.append((x,y))
                else: places.append(p[1]+q[1])
    if sorted(places)!=list(range(X+len(R))): return 'places %s'%sorted(places)
    if len(low)>1 or any(f not in e for e in low): return 'low edges'
    W=[x for x in range(len(a)) if len(a[x])%2==0]
    if all(x in pos for x in W):
        if sum(pos[x][1] if pos[x][0]=='L' else N-pos[x][1] for x in W)%2: return 'odd sum'
    # T_v without f, and the spare
    seen={v,f}; q=[v] if v!=f else []
    for x in q:
        for y in a[x]:
            if y not in seen: seen.add(y); q.append(y)
    if sum(len(a[x])>1 for x in q)>100:
        hi=any(p[0]=='R' and p[1]<=4 and any(y not in pos and y!=f for y in a[x]) for x,p in pos.items() if x not in usable)
        lo=False
        for x,p in pos.items():
            if p[0]=='L' and p[1]<X:
                # page: 'left a' is the number itself, a<X
                aa=p[1]; z=2*X-aa
                if (z>=len(L) or L[z]=='-') and any(y not in pos and y!=f and y not in bad and f not in a[y] for y in a[x]): lo=True
        if not(hi or lo): return 'no spare'
        return 'ok-'+('high' if hi else 'LOW')
    return 'ok'

def build(edges,nc,extra,v,f,bad,ef,eb,big,rng=None,gl=2):
    t=T()
    for _ in range(nc): t.new()
    for x,y in edges: t.a[x].append(y); t.a[y].append(x)
    for x in range(nc):
        for _ in range(extra[x]): t.new(x)
    for z in bad:
        for _ in range(3+eb): 
            g=t.new(z)
            for _ in range(gl): t.new(g)
    us=[t.new(f) for _ in range(7+ef)]
    if big is not None:
        x=big
        for _ in range(102): x=t.new(x); t.new(x)
        t.new(x)
    return t,us

def one(stat,ex,*args):
    edges,nc,extra,v,f,bad,ef,eb,big=args[:9]
    t,us=build(*args)
    if len(t.a[v])<2: return
    if len(args)>10 and args[10]==1 and bad and sum(len(x)%2==0 for x in t.a)<=11:
        stat['(left out: bad node with children in W, |W|<=11)']+=1; return
    try: st=choose(t,v,f,bad,us)
    except (NoLine,IndexError,ValueError) as e: r='NO LINE: '+repr(e); st=('?',)
    else: r=check(t,v,f,bad,us,st)
    W=sum(len(x)%2==0 for x in t.a)
    stat[st[0]]+=1
    stat['result '+r.split(':')[0]]+=1
    if r[:2]=='ok' and st[0]!='?' and all(x in st[1]+st[2] for x in range(len(t.a)) if len(t.a[x])%2==0): stat['all of W in the start']+=1
    if r[:2]!='ok' and len(ex)<8: ex.append((r,st,edges,extra,v,f,bad,ef,eb,big,W))

def main():
    nmax=int(sys.argv[1]); rnd=int(sys.argv[2]); stat=Counter(); ex=[]
    for nc in range(2,nmax+1):
        for G in nx.nonisomorphic_trees(nc) if nc>2 else [nx.path_graph(2)]:
            E=list(G.edges()); 
            for extra in itertools.product((0,1,2) if nc<=4 else (0,1),repeat=nc):
                for v in range(nc):
                    for f in range(nc):
                        bs=[()]+[(x,) for x in range(nc)]+([p for p in itertools.combinations(range(nc),2)] if nc<=5 else [])
                        for bad in bs:
                            for ef in (0,1):
                                for eb in ((0,1) if bad else (0,)):
                                    for big in [None]+[x for x in range(nc) if x!=f]:
                                        one(stat,ex,E,nc,extra,v,f,bad,ef,eb,big)
        print('core',nc,sum(v for k,v in stat.items() if k.startswith('result')),flush=True)
    rng=random.Random(5)
    for k in range(rnd):
        nc=rng.randint(5,14); deep=rng.random()<.6
        E=[(i,rng.randint(max(0,i-2) if deep else 0,i-1)) for i in range(1,nc)]
        extra=[rng.choice((0,0,1,1,1,2,3)) for _ in range(nc)]
        if rng.random()<.6:                      # push degrees to odd, so that W is small
            dg=Counter(x for e in E for x in e)
            for x in range(nc):
                if rng.random()<.93: extra[x]=dg[x]%2==0 and 1 or 0
        v,f=rng.randrange(nc),rng.randrange(nc)
        if rng.random()<.6: v,f=rng.choice((0,1)),rng.randint(nc//2,nc-1)
        bad=tuple(rng.sample(range(nc),rng.choice((0,0,1,1,2,3))))
        one(stat,ex,E,nc,extra,v,f,bad,rng.randint(0,1),rng.randint(0,1),rng.choice([None]+[x for x in range(nc) if x!=f]),None,rng.choice((1,2,2,2)))
    # every way v ... f with side branches: leaf L, cherry C (a node with 2 leaves), bad B, at each node of the way
    opts=['','L','C','B','LL','LC','LB']; before=sum(c for k,c in stat.items() if k.startswith('result'))
    for d in range(1,8):
        inner=[opts if d<=4 else (['','L'] if i==0 else opts if d==5 or i<3 else ['','L','C']) for i in range(d-1)]
        for vo in ['L','C','B','LL','LC'] if d<=5 else ['L','LL']:
            for side in itertools.product(*inner):
                E=[(i,i+1) for i in range(d)]; nc=d+1; extra=[0]*nc; bad=[]; spots=[]
                for i,o in enumerate((vo,)+side):
                    for c in o:
                        E.append((i,nc)); extra.append({'L':0,'C':2,'B':0}[c]); spots.append(nc)
                        if c=='B': bad.append(nc)
                        nc+=1
                for ef in (0,1):
                    for eb in ((0,1) if bad else (0,)):
                        for big in [None,rng.choice(spots),rng.randrange(d)]:
                            one(stat,ex,E,nc,extra,0,d,tuple(bad),ef,eb,big)
    # line 2c: v next to f, its only other neighbour s has bad children only
    for k in (1,2,3,4):
        for big in [None]+list(range(3,3+k)):
            for ef in (0,1):
                for eb in (0,1):
                    for xs in itertools.product((0,1),repeat=k):
                        one(stat,ex,[(0,1),(0,2)]+[(2,3+i) for i in range(k)],3+k,[0,0,0]+list(xs),0,1,tuple(range(3,3+k)),ef,eb,big)
    print('ways and line 2c: cases',sum(c for k,c in stat.items() if k.startswith('result'))-before)
    for k,c in sorted(stat.items()): print('%-28s %d'%(k,c))
    for x in ex: print(x)
main()
