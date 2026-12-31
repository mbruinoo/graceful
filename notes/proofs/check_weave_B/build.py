"""Reader B: whole trees, built as weave_B.md sections 3 to 9 say, in ONE pass: the lengths are made exact by the choice of
the rows, nothing is corrected afterwards.  Differences from the page: w may be smaller than 40m^2, and in place of K a route
gets as many stages as its number of strands needs (D rows for 4 strands, DE rows for the last route of all strands)."""
import sys,random,time
import numpy as np
from words import cycle_word
from lemma import give_out
class Stop(Exception):pass
class Maps:
    c={}
    def __init__(s,k):
        s.k=k;s.w=w=3**k;s.q=(w-1)//2;x=np.arange(w)
        f=lambda e:sum((x//3**j%3+e)%3*3**j for j in range(k))
        s.P=f(1);s.I=f(-1);s.id=x;s.low=np.arange(w)+s.q
        q=s.q;UP=[(0,4),(0,5),(3,3),(3,7),(4,8),(5,6),(6,1),(7,2),(8,0)];DN=[(1,3),(1,4),(2,5),(2,7),(4,8),(5,6),(6,0),(7,1),(8,2)]
        s.up=[(y,int(s.P[y])) for y in range(9,w)]+[(y,q-4+a) for a,y in UP]
        s.dn=[(y,int(s.P[y])) for y in range(w) if not q-4<=y<=q+4]+[(q-4+a,w-9+y) for a,y in DN]
class Rows:
    """a part from the fan on: edges, strands, pieces.  end[t] = other strand of the arc, or ('S',v): the special node v.
    A piece whose strands reach row r has (number of strands)*r + off edges."""
    def __init__(s,M,side,size):
        s.M=M;s.w=M.w;s.q=M.q;s.side=side;s.A=[0,0];s.F=0;s.row=0;s.lo=np.empty(size,np.int32);s.hi=np.empty(size,np.int32);s.n=0;s.end={};s.off={};s.node={};s.row_start=[(side,0)]
        q=s.q;P=M.P
        for i in range(2*q):
            h=i//2+1
            if i%2==0:e=[(h-1+t,t) for t in range(h)]+[(t,h+t) for t in range(h)]
            elif h<q:e=[(t,h+1+t) for t in range(h)]+[(h+t,t) for t in range(h)]
            else:e=[(int(P[x]),x) for x in range(s.w) if x!=q]
            s.edges(e,i+1)
        s.t=np.full(s.w,-1);g={}
        for x in range(s.w):
            if x!=q:g.setdefault(min(int(P[x]),s.w-2-int(P[x])),[]).append(x)
        # the arc through y and w-2-y of row 2q-1 turns in row 2(q-1-y)
        for y,(a,b) in g.items():
            u,v=s.arc(2*(q-1-y));s.t[a],s.t[b]=u,v
        assert s.F==s.A[0]+s.A[1]+q
    def edges(s,e,size):
        e=np.asarray(e);s.stage(e[:,0],e[:,1],size)
    def stage(s,x,y,size):
        z=np.sort(x+y);m=len(z);assert z[0]+s.A[0]+s.A[1]==s.F and z[-1]-z[0]==m-1 and (np.diff(z)==1).all()
        a,b=s.A[s.side]+x,s.A[1-s.side]+y
        if s.side: a,b=b,a
        s.lo[s.F:s.F+m]=a;s.hi[s.F:s.F+m]=b;s.F+=m;s.A[s.side]+=size;s.side^=1;s.row+=1
    def arc(s,row): a=s.n;s.n+=2;s.end[a]=a+1;s.end[a+1]=a;s.off[a]=s.off[a+1]=-2*row;return a,a+1
    def isarc(s,t): return not isinstance(s.end[t],tuple)
    def arcs(s): return [int(t) for t in s.t if s.isarc(t) and t<s.end[t]]
    def strand(s,v): a=s.n;s.n+=2;s.end[a]=('S',v);s.off[a]=-s.row;return a
    def join(s,t,u):
        """t and u meet at a node of the present row"""
        a,b=s.end.pop(t),s.end.pop(u);o=s.off.pop(t)+s.off.pop(u)+2*s.row;assert a!=u
        for c,d in((a,b),(b,a)):
            if not isinstance(c,tuple): s.end[c]=d;s.off[c]=o
        return o,a,b
    def stop(s,t,v,row=None):
        """arc strand t ends in the special node v at the present row: the other strand is now a strand of v"""
        a=s.end.pop(t);o=s.off.pop(t);assert not isinstance(a,tuple);s.end[a]=('S',v);s.off[a]=o+s.row
    def plain(s,m): u=np.empty_like(s.t);u[m]=s.t;s.stage(s.M.id,m,s.w);s.t=u
    def turn(s,g):
        j,b,e=g;m,n=(s.M.P,s.M.I) if e==1 else (s.M.I,s.M.P);m=m.copy();b-=b//3**j%3*3**j
        for d in range(3): x=b+d*3**j;m[x]=n[x]//3**j%3*3**j+m[x]-m[x]//3**j%3*3**j
        s.plain(m);s.plain(n)
    def fill(s,n):
        assert n==0 or n>=2
        if n%2:
            for _ in range(3): s.plain(s.M.P)
            n-=3
        for _ in range(n//2): s.plain(s.M.P);s.plain(s.M.I)
    def route(s,want,n=None,side=None):
        """want {position: strand} (at most w-2 of them, or all with an even permutation)"""
        r0=s.row;fixed=set();where={int(t):x for x,t in enumerate(s.t)}
        for p,t in want.items():
            x=where[t]
            if x!=p:
                z=next((z for z in range(s.w) if z not in fixed and z!=x and z!=p),None);assert z is not None,'odd'
                for g in cycle_word(s.M.k,x,p,z): s.turn(g)
                where={int(t):x for x,t in enumerate(s.t)}
            fixed.add(p)
        u=s.row-r0
        if n is None: s.fill(2 if side is None or side==s.side else 3)
        elif n-u==1 or n<u: raise Stop('route of %d strands: %d stages for %d'%(len(want),n,u))
        else: s.fill(n-u)
        assert all(s.t[p]==t for p,t in want.items());return u
    def strands_down(s,e,up,size):
        """e: edges (x,y); up[x]: list of strands leaving x downwards"""
        t=np.full(size,-1)
        for x,y in e:t[y]=up[x].pop()
        return t
    def branch(s,group,centre):
        """rows 5.1, 5.2.  group: [(v,d,own leaves,other leaves)]; the strands are at their places"""
        q,w,P=s.q,s.w,s.M.P;src={};nodes=[(q,)+group[0]] if len(group)==1 else [(q-4,)+group[0],(q-1,)+group[1]];down={x:[int(t)] for x,t in enumerate(s.t)};b=0
        for (r,v,d,own,oth) in nodes:
            pl=places(q,r,len(own),len(group));assert not oth or len(group)==1
            if not centre: s.stop(int(s.t[r]),v)
            for x,l in zip(pl,own): src[x]=r;s.stop(int(s.t[x]),l);s.node[l]=(s.side,s.A[s.side]+x)
            s.node[v]=(s.side,s.A[s.side]+r);down[r]=[s.strand(v) for _ in range(d-(not centre))];b=len(oth)
        e=[(src.get(x,x),int(P[x])) for x in range(w)]+[(q,w+i) for i in range(b)]
        t=s.strands_down(e,down,w+b);s.edges(e,w)
        if b:
            for i,l in enumerate(nodes[0][4]): s.stop(int(t[i]),l);s.node[l]=(s.side,s.A[s.side]+i)
            u=np.empty(w,int);u[P]=t[b:];s.edges([(p,int(P[p-b])) for p in range(b,w+b)],w+b);t=u
        s.t=t
    def two_more(s):
        q,w,P=s.q,s.w,s.M.P;up={x:[int(t)] for x,t in enumerate(s.t)};up[w]=list(s.arc(s.row))
        e=[(w,q+1)]+[(i,q+2+i) for i in range(q)]+[(q+1+i,i) for i in range(1,q+1)]
        a,b=int(s.t[q]),int(s.t[q+1]);t=s.strands_down(e,up,w+1);s.edges(e+[(q,0),(q+1,0)],w+1);s.join(a,b)
        u=np.empty(w,int);u[P]=t[1:];s.edges([(p,int(P[p-1])) for p in range(1,w+1)],w+1);s.t=u
    def exchange(s):
        """joins the strands at 4,5 and at 3,7; returns the two arcs that begin"""
        up=np.array(s.M.up);u={int(y):[] for y in range(s.w)}
        for x,y in s.M.up:u[y].append(int(s.t[x]))
        s.stage(up[:,0],up[:,1],s.w);o=s.q-4
        for x in(0,3): s.join(*u.pop(o+x))
        n=[s.arc(s.row) for _ in range(2)];u[o+1],u[o+2]=list(n[0]),list(n[1])
        s.t=s.strands_down(s.M.dn,u,s.w);d=np.array(s.M.dn);s.stage(d[:,0],d[:,1],s.w);return n
def places(q,r,n,g):
    if g==1: return [q+e*d for d in range(1,n//2+1) for e in(-1,1)]
    return [q-3 if r==q-4 else q-2]+[r+9*e*d for d in range(1,(n-1)//2+1) for e in(-1,1)]
def upper(M,part,S,adj,side,seed,s33,size):
    rnd=random.Random(seed);lv=[v for v in sorted(part) if len(adj[v])==1];rnd.shuffle(lv);br={v:len(adj[v]) for v in sorted(part) if len(adj[v])>1}
    assert len(lv)==1+sum(d-2 for d in br.values());z,c,pairs,g=give_out(br,lv,side)
    own=lambda v:[x for x in g[v] if side[x]==side[v]];oth=lambda v:[x for x in g[v] if side[x]!=side[v]]
    b=Rows(M,side[z if c is None else c],size);q=b.q
    if c is None: b.t[q]=b.strand(z);b.node[z]=(b.side,b.A[b.side]+q);b.plain(M.P);info=['centre leaf']
    else: b.branch([(c,br[c],own(c),[])],True);info=['centre branch, %d own'%len(own(c))]
    pv={v for p in pairs for v in p}
    for gr in [(v,) for v in br if v!=c and v not in pv]+pairs:
        G=[(v,br[v],own(v),oth(v)) for v in gr];pos=[]
        for r,x in zip([q] if len(gr)==1 else [q-4,q-1],G): pos+=[r]+places(q,r,len(x[2]),len(gr))
        if len(gr)==1:pos+=[int(M.I[i]) for i in range(len(G[0][3]))]
        info.append('+'.join('%d own %d other'%(len(x[2]),len(x[3])) for x in G))
        a=b.arcs();rnd.shuffle(a);assert len(set(pos))==len(pos)<=len(a);b.route(dict(zip(pos,a)),side=side[gr[0]]);b.branch(G,False)
    for _ in range(s33): a=b.arcs();rnd.shuffle(a);b.route({q:a[0],q+1:a[1]});b.two_more()
    return b,info
def colour(S):
    ad={}
    for i,(u,v,l) in enumerate(S): ad.setdefault(u,[]).append(i);ad.setdefault(v,[]).append(i)
    c={S[0][0]:0};st=[S[0][0]]
    while st:
        u=st.pop()
        for i in ad[u]:
            v=S[i][0]+S[i][1]-u
            if v not in c:c[v]=(c[u]+S[i][2])%2;st.append(v)
    return ad,c
def plan(M,lam,R,p,rnd,free,D,top,bot):
    """rows of one stretch counted from its own end; M = r+intervals or pR+intervals"""
    for _ in range(20000):
        if p==0 and lam/2<=.75*R:
            d=rnd.randint(-(-M//10),M//5);r=M-d;iv=[d]
        elif p==0:
            r=rnd.randint(int(.48*R),R//2);iv=[(M-r)//2,(M-r+1)//2]
        else: r=None;x=M-p*R;iv=[x//3,(x+1)//3,(x+2)//3]
        e=[(r,'r')] if r is not None else [];lim=(r-D if r is not None else R-bot)
        if min(iv)<D or any(lim-d<top for d in iv): continue
        for d in iv: a=rnd.randint(top,lim-d);e+=[(a,'+'),(a+d,'-')]
        z=sorted(x for x,_ in e)
        if z[0]>=top and z[-1]<=R-bot and all(y-x>=D for x,y in zip(z,z[1:])) and all(free(x) for x in z): return e
    raise Stop('no places, R = %d'%R)
def build(S,k,seed=1,D=None,DE=None,H=None,ask_s=False):
    M=Maps.c.setdefault(k,Maps(k));w=M.w;N=sum(l for *_,l in S);adj,side=colour(S);m=len(S);rnd=random.Random(seed)
    D=D or 4*(8*k+2)+4;DE=DE or (w-2)*(8*k+2)*2//3
    H=max(range(m),key=lambda i:S[i][2]) if H is None else H
    T1={S[H][0]};st=[S[H][0]]
    while st:
        u=st.pop()
        for i in adj[u]:
            v=S[i][0]+S[i][1]-u
            if i!=H and v not in T1:T1.add(v);st.append(v)
    T2=set(adj)-T1
    if len(T2)>len(T1):T1,T2=T2,T1
    small=w*w+4*w*w*50+w*w*(8*k+8)*2*len(adj)
    t2,i2=upper(M,T2,S,adj,side,seed+1,0,small);f=upper(M,T1,S,adj,side,seed,0,small)[0].F
    s33=(N-f-t2.F)*pow(2,-1,w)%w
    if ask_s:return s33
    b,i1=upper(M,T1,S,adj,side,seed,s33,N);assert (N-b.F-t2.F)%w==0;R=(N-b.F-t2.F)//w;base=b.row
    if R<2*DE: raise Stop('R = %d'%R)
    # strands of special nodes to stretches; arcs and caps to stretches, fixed now
    lab={};cap=[t for t in t2.arcs()];top=b.arcs();lab2={}
    def hand(x,part,lb):
        for v in part:
            tk=[int(t) for t in x.t if x.end[int(t)]==('S',v)];assert len(tk)==len(adj[v])
            for t,i in zip(tk,adj[v]):lb[t]=i
    hand(b,T1,lab);hand(t2,T2,lab2);hi=[i for i in range(m) if i!=H];P={};caps={};ev=[];used=[];kinds=[];full=lambda x,t:(1 if not x.isarc(t) else 2)*x.row+x.off[t]
    for i in sorted(hi,key=lambda i:S[i][2]):
        one=S[i][0] in T1;lam=S[i][2];p=max(0,int(np.floor(lam/2/R-.25))) if lam/2>.75*R else 0
        x,lb=(b,lab) if one else (t2,lab2);E=[t for t in lb if lb[t]==i and not x.isarc(t)];assert len(E)==2
        while True:                                    # the page has R large against the upper parts; here p is lowered if they weigh too much
            na,nc=(max(p-1,0),p) if one else (p,max(p-1,0));A=top[:na];C=cap[:nc]
            const=sum(full(x,t) for t in E)+sum(full(b,t) for t in A)+sum(full(t2,t) for t in C);assert (lam-const)%2==0,'parity';Mi=(lam-const)//2
            if p==0 or Mi-p*R>=.2*R: break
            p-=1
        del top[:na],cap[:nc];caps[i]=C
        for t in A: lab[t]=lab[b.end[t]]=i
        t0,b0=(D,DE) if one else (DE,D)
        e=plan(Mi,lam,R,p,rnd,lambda r:all(abs((r if one else R-r)-u)>=D for u in used),D,t0,b0)
        kinds.append((i,1 if one else 2,p,round(Mi/R-p,3)))
        for r,c in e:
            if one: used.append(r);ev.append((r,i,c=='+'))
            else: used.append(R-r);ev.append((R-r,i,c!='+'))
    for t in top: lab[t]=lab[b.end[t]]=H
    caps[H]=cap;least=w;mx=0
    def pick(i,c):
        """c strands of c different pieces, arcs last to be refused; for a stretch: never both special pieces unless nothing else is left"""
        o=[];s=set()
        for t in sorted((int(t) for t in b.t if lab[int(t)]==i),key=lambda t:not b.isarc(t)):
            y=min(t,b.end[t]) if b.isarc(t) else t
            if y not in s:s.add(y);o.append(t)
            if len(o)==c:return o
        raise Stop('strands')
    for r,i,plus in sorted(ev):
        nH=sum(lab[int(t)]==H for t in b.t);least=min(least,nH)
        if nH<9: raise Stop('H has %d strands'%nH)
        q4=pick(H,4) if plus else pick(i,2)+pick(H,2)
        mx=max(mx,b.route(dict(zip((4,5,3,7),q4)),base+r-1-b.row));x,y=b.exchange()
        for t in x: lab[t]=i if plus else H
        for t in y: lab[t]=H
    # the common row
    pos={int(t):w-1-x for x,t in enumerate(t2.t)};want={}
    for i in range(m):
        E=[int(t) for t in b.t if lab[int(t)]==i and not b.isarc(int(t))];A=[int(t) for t in b.t if lab[int(t)]==i and b.isarc(int(t)) and t<b.end[int(t)]]
        up=E[:1]+[x for t in A for x in(t,b.end[t])]+E[1:];F=[t for t in lab2 if lab2[t]==i and not t2.isarc(t)];C=[x for t in caps[i] for x in(t,t2.end[t])]
        dn=C+F if len(F)<2 else F[:1]+C+F[1:]
        assert len(up)==len(dn),(i,len(up),len(dn))
        for t,x in zip(up,dn):want[pos[x]]=t
    ps={int(t):x for x,t in enumerate(b.t)};pm=[ps[want[x]] for x in range(w)];seen=set();odd=0
    for x in range(w):
        n=0
        while x not in seen:seen.add(x);x=pm[x];n+=1
        odd^=n>0 and n%2==0
    if odd:
        t=next(int(t) for t in b.t if lab[int(t)]==H and b.isarc(int(t)));u=b.end[t];x,y=(next(x for x in want if want[x]==z) for z in(t,u));want[x],want[y]=u,t
    last=b.route(want,base+R-b.row);assert b.side==t2.side,'side of T2'
    a,ap,a2,a2p=b.A[b.side],b.A[1-b.side],t2.A[t2.side],t2.A[1-t2.side];lo2,hi2=t2.lo[:t2.F],t2.hi[:t2.F]
    fx=lambda x:a+a2+w-1-x
    fy=lambda y:ap+a2p-1-y
    l,h=(fx(lo2),fy(hi2)) if b.side==0 else (fy(lo2),fx(hi2))
    assert b.F+t2.F==N;b.lo[b.F:]=l;b.hi[b.F:]=h
    return b.lo,b.hi,N,dict(w=w,R=R,s=s33,parts=(i1,i2),stretches=kinds,least_H=least,routes=(mx,last))
