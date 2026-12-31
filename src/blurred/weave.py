"""Weave (PATHLIKE.md section 4.3): builds an alpha-labelling of a tree with given bare stretches, by hand rules only, width w=3^k.
Tree: list of stretches (u,v,length in edges).  Rows of w numbers, low and high by turns; edges only between neighbouring rows; every row-to-row matching uses consecutive places.
Expected before the first run: every tree whose stretches are all long enough comes out, and the final check (independent: numbers, lengths, tree, stretch lengths) passes."""
import sys,random,itertools
from collections import deque,Counter,defaultdict
al=(1,2,0);ia=(2,0,1)
class W:
    def __init__(s,k,tree,reserved,plan,seed=0):
        s.k=k;s.w=w=3**k;s.q=q=(w-1)//2;s.R=random.Random(seed)
        s.a=[s.dig(x,al) for x in range(w)];s.b=[s.dig(x,ia) for x in range(w)]
        s.tr=[(x,x+3**j,x+2*3**j) for j in range(k) for x in range(w) if x//3**j%3==0]
        s.gid=0
    def dig(s,x,m): return sum(m[x//3**j%3]*3**j for j in range(s.k))
class Abort(Exception):pass
# arbitrary 3-cycles as words in line 3-cycles
class Router:
    def __init__(s,G):
        s.G=G;s.mem={}
        s.at=defaultdict(list)
        for t in G.tr:
            for x in t: s.at[x]+= [t,(t[0],t[2],t[1])]
    def word(s,a,b,c):
        """line 3-cycles g1..gr, h with: conjugating brings a,b,c into one line; returns list of cycles (x->y->z->x) moving token a->b->c->a"""
        st=(a,b,c)
        if st in s.mem:return s.mem[st]
        seen={st:None};Q=deque([st]);L=set(s.G.tr)
        while Q:
            u=Q.popleft()
            if tuple(sorted(u)) in L:
                p=[];v=u
                while seen[v]: v,g=seen[v];p.append(g)
                p=p[::-1];r=p+[u]+[(g[0],g[2],g[1]) for g in p[::-1]];s.mem[st]=r;return r
            for x in u:
                for g in s.at[x]:
                    m={g[0]:g[1],g[1]:g[2],g[2]:g[0]};v=tuple(m.get(y,y) for y in u)
                    if v not in seen: seen[v]=(u,g);Q.append(v)
class Build:
    def __init__(s,k,seed=0):
        s.G=W(k,None,None,None);s.w=s.G.w;s.q=s.G.q;s.rt=Router(s.G);s.R=random.Random(seed);s.E=[];s.ng=0;s.mark={}
        J=s.q;s.J=J
    # tokens: [stretch, group]; group None = its other end is a special node of that stretch
    def new(s,st=None): s.ng+=1;return [st,s.ng]
    def fan(s,side,centre):
        """rows 0..2J; last stage by digits.  centre: function(node)->token list for the middle number"""
        J=s.J;w=s.w;s.base=[0,0];s.row=0;s.side=side;nodes=lambda sd,a,x:(sd,a+x)
        lay=[];A=[0,0]
        for i in range(2*J+1): lay.append(((i+side)%2,A[i%2]));A[i%2]+=i+1
        for h in range(1,J+1):
            (sa,a),(sb,b),(sc,c)=lay[2*h-2:2*h+1]
            for i in range(h): s.E+=[((sa,a+h-1+i),(sb,b+i)),((sa,a+i),(sb,b+h+i))]
            if h<J:
                for i in range(h): s.E+=[((sc,c+h+1+i),(sb,b+i)),((sc,c+i),(sb,b+h+i))]
            else:
                for x in range(w):
                    if x!=s.q: s.E.append(((sc,c+x),(sb,b+s.G.a[x])))
        s.A=[0,0];s.A[side]=J*J;s.A[1-side]=J*(J+1)
        g={};s.tok=[None]*w
        for x in range(w):
            if x!=s.q:
                y=s.G.a[x];p=min(y,2*J-1-y)
                if p not in g:g[p]=s.new()
                s.tok[x]=list(g[p])
        s.row=2*J
    def node(s,p): return (s.side,s.A[s.side]+p)
    def step(s,edges,size,tok):
        """edges (p in this row, p' in next row); size of this row; tokens of next row"""
        o=1-s.side;s.E+=[(s.node(p),(o,s.A[o]+y)) for p,y in edges]
        s.A[s.side]+=size;s.side=o;s.tok=tok;s.row+=1
    def plain(s,m,shift=0,size=None):
        t=[None]*s.w
        for x in range(s.w): t[m[x]]=s.tok[x+shift]
        s.step([(x+shift,m[x]) for x in range(s.w)],size or s.w,t)
    def pad(s,n):
        # n>=2 stages, identity
        assert n==0 or n>=2
        while n>=5 or n in(2,4): s.plain(s.G.a);s.plain(s.G.b);n-=2
        if n==3:
            for _ in range(3): s.plain(s.G.a)
    def cyc(s,g):
        """tokens g0->g1->g2->g0 in two stages: first digits up with one line turned the other way, then digits down"""
        m=list(s.G.a);j=next(j for j in range(s.G.k) if 3**j in(abs(g[0]-g[1]),abs(g[1]-g[2]),abs(g[0]-g[2])))
        # line: x digit d -> al(d) normally; use ia(d)
        L=sorted(g);up=[s.G.a[x] for x in L];  # al: 0->1,1->2,2->0
        pos={0:up[2],1:up[0],2:up[1]}          # target with digit value
        up_perm={L[d]:pos[ia[d]] for d in range(3)}   # after the way back: x digit d -> digit ib(ia(d))
        dn={L[d]:pos[al[d]] for d in range(3)}
        # composite of ia then ia^: digit d->ia(d)->ia(ia(d))=al(d): 0->1->2->0
        inc=(g[0]<g[1])+(g[1]<g[2])+(g[2]<g[0])==2
        if inc:
            for x in L:m[x]=up_perm[x]
            s.plain(m);s.plain(s.G.b)
        else:
            # digit d->al(d)->al(al(d))=ia(d)
            s.plain(s.G.a);m=list(s.G.b)
            for d in range(3): m[pos[d]]=L[al[d]]
            s.plain(m)
    def route(s,want,n,even):
        """want: list (position, test(token,all chosen)->bool); exactly n stages (or n+1 if side must change: caller handles)"""
        r0=s.row;fixed=[]
        for p,test in want:
            c=[x for x in range(s.w) if x not in fixed and test(s.tok[x])]
            if not c: raise Abort('no token')
            if p not in c:
                x=c[0];free=[y for y in range(s.w) if y not in fixed and y not in(x,p)]
                z=min(free,key=lambda z:len(s.rt.word(x,p,z))) if len(free)<4 else min(free[:4],key=lambda z:len(s.rt.word(x,p,z)))
                for g in s.rt.word(x,p,z): s.cyc(g)
            fixed.append(p)
        used=s.row-r0
        if n-used<2: raise Abort('route too long %d %d'%(used,n))
        s.pad(n-used)
    def merge(s,t1,t2):
        """two strands joined in one node; relabel"""
        assert t1[0]==t2[0] and not(t1[1] is None and t2[1] is None) and t1[1]!=t2[1]
        a,b=t1[1],t2[1]
        if a is None:a,b=b,a
        for t in s.tok:
            if t and t[1]==a: t[1]=b
    # ---- gadgets; each starts at the present row, tokens already in place
    def shift(s):
        w,q=s.w,s.q;T=s.new();x1,x2=s.tok[q],s.tok[q+1];old=s.tok+[list(T)];s.merge(x1,x2)
        e=[(q,0),(w,q+1)]+[(i,q+2+i) for i in range(q)]+[(q+1+i,i) for i in range(q+1)]
        t=[None]*(w+1);deg=Counter(y for _,y in e)
        for x,y in e:
            if y: t[y]=list(old[x])
        s.step(e,w+1,t);s.tok=t;s.plain(s.G.a,1,w+1)
    def branch(s,B,H,infan=False):
        """B: list of (position, [stretch ids], back token used); all in this row: B=[dict(pos,out=[stretch...],low=[(leaf pos,stretch)...])], H: stretches of the leaves in the next row (attached count = len(H) ends of the node at q)"""
        a=s.G.a;w=s.w;low={};E=[]
        ends=defaultdict(list)
        rep={}
        for v in B:
            for (p1,p2) in v.get('lines',[]):
                rep[p1]=v['pos'];rep[p2]=v['pos']
            for p,r in v.get('swap',[]): rep[p]=r
        for x in range(w): E.append((rep.get(x,x),a[x],x))
        assert sorted(x+y for x,y,_ in E)==sorted(range(s.q,3*s.q+1))
        b=len(H);t=[None]*(w+b);out={v['pos']:list(v['out']) for v in B}
        for x,y,_ in E:
            t[y]=[out[x].pop(0),None] if x in out else list(s.tok[x])
        for i in range(b): t[w+i]=[out[s.q].pop(0),None];E.append((s.q,w+i,None))
        assert all(not z for z in out.values()),out
        s.step([(x,y) for x,y,_ in E],w,t)
        if b:
            for i in range(b): s.mark[s.hn[i]]=s.node(i);s.closeleaf(s.tok[i],H[i]);s.tok[i]=None
            s.plain(a,b,w+b)
    def closeleaf(s,t,st):
        """strand t ends here in a leaf of stretch st"""
        g=t[1];assert g is not None
        for z in s.tok:
            if z is not None and z is not t and z[1]==g: z[0]=st;z[1]=None
    def swap(s,mb,mf,U,T,sts):
        """row reached by mb: U nodes take two strands, T nodes none; then mf"""
        w=s.w;o=(w//3) if w>9 else 0
        o=s.q-4  # block of 9 around the middle
        em=[(x,s.G.b[x]) for x in range(w) if s.G.b[x]//9!=o//9]
        em+=[(s.G.a[o+p]-s.G.a[o]//9*9+s.G.a[o]//9*9,None) for p in ()]
        src=[x for x in range(w) if s.G.b[x]//9==o//9];sb=src[0]//9*9
        em+=[(sb+y,o+x) for x,y in mb]
        t=[None]*w;join=defaultdict(list)
        for y,x in em:
            join[x].append(s.tok[y])
        for x,l in join.items():
            if len(l)==1:t[x]=l[0]
        s.step(em,w,t)
        for x,l in join.items():
            if len(l)==2:
                s.tok=[z for z in t]+l;s.merge(*l);s.tok=t
        new=[s.new(st) for st in sts]
        for p,n in zip(T,new): t[o+p]=n
        ef=[(x,s.G.a[x]) for x in range(w) if x//9!=o//9];ob=s.G.a[o]//9*9
        ef+=[(o+x,ob+y) for x,y in mf]
        t2=[None]*w
        for x,y in ef: t2[y]=list(t[x])
        s.step(ef,w,t2)
    def close(s):
        """mirrored fan"""
        J=s.J;sd=s.side;a,b=s.A[sd]+J*J+2*J,s.A[1-sd]+J*(J+1)-1
        lay=[];A=[0,0]
        for i in range(2*J+1): lay.append(A[i%2]);A[i%2]+=i+1
        for h in range(1,J+1):
            x0,y0,c=lay[2*h-2:2*h+1]
            for i in range(h):
                for x,y in((x0+h-1+i,y0+i),(x0+i,y0+h+i),(c+h+1+i,y0+i),(c+i,y0+h+i)): s.E.append(((sd,a-x),(1-sd,b-y)))
        s.last=(sd,a-(J*J+J));s.size=[0,0];s.size[sd]=a+1;s.size[1-sd]=b+1
def find_swap():
    """matchings [0,9) -> multiset with sums 4..12; op1 removes A adds B, op2 removes B adds A"""
    def sols(X):
        X=sorted(X);Y=range(9);res=[];
        def rec(i,uy,us,acc):
            if i==9: res.append(tuple(acc));return True
            for y in Y:
                z=X[i]+y
                if y not in uy and 4<=z<=12 and z not in us:
                    if rec(i+1,uy|{y},us|{z},acc+[(X[i],y)]):return True
            return False
        return res if rec(0,frozenset(),frozenset(),[]) else None
    for A in itertools.combinations(range(9),2):
        for B in itertools.combinations(range(9),2):
            if A<B and not set(A)&set(B) and sum(A)==sum(B):
                f=[x for x in range(9) if x not in A]+list(B);g=[x for x in range(9) if x not in B]+list(A)
                r1,r2=sols(f),sols(g)
                if r1 and r2: return A,B,r1[0],r2[0]
if __name__=='__main__':
    r=find_swap();print('swap row in a block of 9: U,T =',r[0],r[1]);print(r[2]);print(r[3])
    # smoke test: fan, routing, shift, close
    B=Build(3);B.fan(0,None);B.tok[B.q]=[None,None]
    for _ in range(3):
        c=[t for t in B.tok if t[1] is not None];g1=c[0][1];g2=next(t[1] for t in c if t[1]!=g1)
        B.route([(B.q,lambda t:t[1]==g1),(B.q+1,lambda t:t[1]==g2)],60,0);B.shift()
    B.pad(5);B.close();P=sorted(x[1]+y[1] for x,y in B.E);print('places all once:',P==list(range(len(P))),'edges',len(P),'numbers',B.size)
    d=Counter(z for e in B.E for z in e);print('degrees',Counter(d.values()),'all numbers used',len(d)==sum(B.size))
