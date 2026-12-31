"""Referee A2: own builder for Theorem 8 (WEAVE.md section 10), written from the text.
Every stage asserts that it uses the next places. Final check uses only edges and the given tree.
Expected before running: every tree comes out if the exchange rows are kept further apart than the size of the correction."""
import sys,random,time
import numpy as np
from collections import deque,defaultdict
class Lines:
    def __init__(s,k):
        s.k=k;s.w=3**k;s.q=(s.w-1)//2
        dig=lambda x,j:x//3**j%3
        s.dig=dig
        s.P=[sum((dig(x,j)+1)%3*3**j for j in range(k)) for x in range(s.w)]
        s.I=[sum((dig(x,j)-1)%3*3**j for j in range(k)) for x in range(s.w)]
        s.mem={}
    def up(s,x,j,e): d=s.dig(x,j);return x+((d+e)%3-d)*3**j
    def moves(s,t):
        for x in t:
            for j in range(s.k):
                for e in(1,-1): yield (j,x-s.dig(x,j)*3**j,e)
    def act(s,g,y):
        j,b,e=g;return s.up(y,j,e) if y-s.dig(y,j)*3**j==b else y
    def word(s,x,p,z):
        """line cycles whose product moves x->p->z->x"""
        if (x,p,z) in s.mem:return s.mem[x,p,z]
        t=(x,p,z);seen={t:None};Q=deque([t])
        while Q:
            u=Q.popleft()
            for g in s.moves(u[:1]):
                if tuple(s.act(g,y) for y in u)==(u[1],u[2],u[0]):
                    pre=[];v=u
                    while seen[v]: v,h=seen[v];pre.append(h)
                    r=pre[::-1]+[g]+[(j,b,-e) for j,b,e in pre];s.mem[x,p,z]=r;return r
            for g in s.moves(u):
                v=tuple(s.act(g,y) for y in u)
                if v not in seen: seen[v]=(u,g);Q.append(v)
class B:
    def __init__(s,Ln,side):
        s.L=Ln;s.w=Ln.w;s.q=Ln.q;s.lo=[];s.hi=[];s.par={};s.n=0;s.mark={};s.maxroute=0
        w,q=s.w,s.q;s.side=side;s.A=[0,0];s.F=0;s.row=0
        for i in range(2*q):                       # rows i -> i+1 of Lemma 6
            if i%2==0: h=i//2+1;e=[(h-1+t,t) for t in range(h)]+[(t,h+t) for t in range(h)]
            else:
                h=(i+1)//2;e=[(t,h+1+t) for t in range(h)]+[(h+t,t) for t in range(h)]
                if h==q:e=[(Ln.P[x],x) for x in range(w) if x!=q]
            s.raw(e,i+1)
        s.tok=[None]*w;grp={}
        for x in range(w):
            if x!=q: y=Ln.P[x];grp.setdefault(min(y,w-2-y),[]).append(x)
        for a,b in grp.values(): s.tok[a],s.tok[b]=s.arc()
        assert s.F==s.A[0]+s.A[1]+q
    def raw(s,e,size):
        a,b=s.A[s.side],s.A[1-s.side];e=np.array(e);X=a+e[:,0];Y=b+e[:,1]
        assert (np.sort(X+Y)==np.arange(s.F,s.F+len(e))).all() and e[:,0].max()<size
        s.F+=len(e);l,h=(X,Y) if s.side==0 else (Y,X);s.lo.append(l);s.hi.append(h)
        s.A[s.side]+=size;s.side^=1;s.row+=1
    def arc(s): a,b=s.n,s.n+1;s.n+=2;s.par[a]=b;s.par[b]=a;return a,b
    def end(s,st,v): a=s.n;s.n+=1;s.par[a]=('E',st,v);return a
    def isarc(s,t): return not isinstance(s.par[t],tuple)
    def join(s,t,u):
        a,b=s.par.pop(t),s.par.pop(u);assert a!=u,'cycle'
        ta,tb=isinstance(a,tuple),isinstance(b,tuple)
        if ta and tb: assert a[1]==b[1] and a[2]!=b[2],'wrong ends'
        if not ta:s.par[a]=b
        if not tb:s.par[b]=a
    def stop(s,t,st,v): a=s.par.pop(t);assert not isinstance(a,tuple);s.par[a]=('E',st,v)
    def perm(s,m):
        t=[None]*s.w
        for x in range(s.w):t[m[x]]=s.tok[x]
        s.raw(list(enumerate(m)),s.w);s.tok=t
    def cyc(s,g):
        j,b,e=g;m=list(s.L.P if e==1 else s.L.I)
        for d in range(3): x=b+d*3**j;m[x]=s.L.up(s.L.up(m[x],j,-e),j,-e)
        s.perm(m);s.perm(s.L.I if e==1 else s.L.P)
    def pad(s,n):
        assert n==0 or n>=2,n
        if n%2: [s.perm(s.L.P) for _ in range(3)];n-=3
        for _ in range(n//2): s.perm(s.L.P);s.perm(s.L.I)
    def route(s,want,n=None,side=None):
        """want {position: token}; exactly n plain stages, or as few as possible ending on the given side"""
        r0=s.row;fix=set()
        for p,t in want.items():
            x=s.tok.index(t)
            if x!=p:
                z=[z for z in range(s.w) if z not in fix and z not in(x,p)];assert z,'odd permutation'
                g=min((s.L.word(x,p,y) for y in z[:3]),key=len)
                for c in g:s.cyc(c)
            fix.add(p)
        u=s.row-r0;s.maxroute=max(s.maxroute,u)
        if n is None: s.pad(2 if side is None or side==s.side else 3)
        else: assert n-u==0 or n-u>=2,('route',n,u);s.pad(n-u)
        assert all(s.tok[p]==t for p,t in want.items())
    def arcs(s,num,r):
        o=[t for t in s.tok if s.isarc(t) and t<s.par[t]];r.shuffle(o);return o[:num]
    def special(s,vs,centre=False):
        """rows 3.1 / 3.2. vs=[(v,stretches of v,own leaves [(x,st)],other leaves [(x,st)])]; tokens in place"""
        w,q,P=s.w,s.q,s.L.P;src=list(range(w));low={}
        if len(vs)==1: spots=[(q,0,[])]
        else: spots=[(q-4,2,[q-3]),(q-1,2,[q-2])]
        down={}
        for (v,sts,own,oth),(pos,j0,pre) in zip(vs,spots):
            l=list(pre)
            for j in range(j0,j0+(len(own)-len(pre))//2): l+=[pos-3**j,pos+3**j]
            assert len(l)==len(own) and (len(vs)==1 or not oth)
            for x in l: src[x]=pos
            for x,(lf,st) in zip(l,own): s.stop(s.tok[x],st,lf);s.mark[lf]=(s.side,s.A[s.side]+x);s.tok[x]=None
            sts=list(sts)
            if not centre: s.stop(s.tok[pos],sts.pop(0),v)
            s.mark[v]=(s.side,s.A[s.side]+pos);down[pos]=[s.end(st,v) for st in sts]
        oth=vs[0][3] if len(vs)==1 else [];b=len(oth)
        e=[];t=[None]*(w+b)
        for x in range(w): e.append((src[x],P[x]));t[P[x]]=down[src[x]].pop() if src[x] in down else s.tok[x]
        for i in range(b): e.append((q,w+i));t[w+i]=down[q].pop()
        assert not any(down.values());s.raw(e,w)
        if b:
            for i,(lf,st) in enumerate(oth): s.stop(t[i],st,lf);s.mark[lf]=(s.side,s.A[s.side]+i)
            s.tok=[None]*w
            for p in range(b,w+b): s.tok[P[p-b]]=t[p]
            s.raw([(p,P[p-b]) for p in range(b,w+b)],w+b)
        else: s.tok=t
    def two_more(s):
        w,q=s.w,s.q;s.join(s.tok[q],s.tok[q+1]);a,b=s.arc();o=s.tok+[b]
        e=[(q,0),(w,q+1)]+[(i,q+2+i) for i in range(q)]+[(q+1+i,i) for i in range(q+1)];t=[None]*(w+1)
        for x,y in e:
            if y:t[y]=o[x]
        t[q+1]=a
        s.raw(e,w+1);s.tok=[None]*w
        for p in range(1,w+1): s.tok[s.L.P[p-1]]=t[p]
        s.raw([(p,s.L.P[p-1]) for p in range(1,w+1)],w+1)
    UP=[(0,4),(0,5),(3,3),(3,7),(4,8),(5,6),(6,1),(7,2),(8,0)];DN=[(1,3),(1,4),(2,5),(2,7),(4,8),(5,6),(6,0),(7,1),(8,2)]
    def exchange(s):
        """tokens to be joined are at positions given by exch_pos; returns the 2 new arcs"""
        w,q=s.w,s.q;o=q-4;ob=o//9
        # upwards: this row x -> other row I[x]; so from above y -> P[y]
        c=s.L.I[o]//9*9;e=[(y,s.L.P[y]) for y in range(w) if s.L.P[y]//9!=ob]+[(c+y,o+x) for x,y in s.UP]
        t=defaultdict(list)
        for y,x in e:t[x].append(s.tok[y])
        s.raw(e,w)
        for u in(0,3): s.join(*t.pop(o+u))
        for v in(1,2): t[o+v]=list(s.arc())
        new=[t[o+1][0],t[o+2][0]]
        c=s.L.P[o]//9*9;e=[(x,s.L.P[x]) for x in range(w) if x//9!=ob]+[(o+x,c+y) for x,y in s.DN]
        s.tok=[None]*w
        for x,y in e:s.tok[y]=t[x].pop()
        s.raw(e,w);assert None not in s.tok;return new
    def exch_pos(s): c=s.L.I[s.q-4]//9*9;return [c+4,c+5,c+3,c+7]
def lemma3(br,lv,side):
    """one part. br {v:d}, lv leaves. returns centre, give{v:[leaves]} , following the text of section 10"""
    lv=list(lv);z=lv.pop();give={}
    for v in br: give[v]=[lv.pop() for _ in range(br[v]-2)]
    assert not lv
    own=lambda v:[x for x in give[v] if side[x]==side[v]]
    oth=lambda v:[x for x in give[v] if side[x]!=side[v]]
    def sw(v,x,u,y): give[v].remove(x);give[u].remove(y);give[v].append(y);give[u].append(x)
    while 1:
        odd=[v for v in br if len(own(v))%2];hit=False
        for v in odd:
            for u in odd:
                if u!=v and side[u]!=side[v]: sw(v,own(v)[0],u,own(u)[0]);hit=True
                elif u!=v and oth(v): sw(v,oth(v)[0],u,own(u)[0]);hit=True
                if hit:break
            if hit:break
        if not hit:break
    pairs=[tuple(odd[i:i+2]) for i in range(0,len(odd)-1,2)];c=None
    if len(odd)%2:
        v=odd[-1]
        if side[z]!=side[v]: x=own(v)[0];give[v].remove(x);give[v].append(z);z=x
        elif oth(v): x=oth(v)[0];give[v].remove(x);give[v].append(z);z=x
        else: give[v].append(z);c=v
    return (c,None) if c is not None else (None,z),pairs,give
def upper(Ln,part,S,side,H,s3,r,mend=None):
    """part = set of special nodes"""
    adj=defaultdict(list)
    for i,(u,v,_) in enumerate(S): adj[u].append(i);adj[v].append(i)
    lv=[x for x in sorted(part) if len(adj[x])==1];br={x:len(adj[x]) for x in sorted(part) if len(adj[x])>1};r.shuffle(lv)
    (cv,z),pairs,give=lemma3(br,lv,side);info=(('centre branch' if cv is not None else 'centre leaf'),)
    f=lambda v,t:[(x,adj[x][0]) for x in give[v] if (side[x]==side[v])==t]
    b=B(Ln,side[cv if cv is not None else z])
    if cv is not None: b.tok[b.q]=None;assert not f(cv,False);b.special([(cv,adj[cv],f(cv,True),[])],True)
    else: b.tok[b.q]=b.end(adj[z][0],z);b.mark[z]=(b.side,b.A[b.side]+b.q)
    pv={v for p in pairs for v in p}
    for g in [(v,) for v in br if v!=cv and v not in pv]+pairs:
        vs=[(v,adj[v],f(v,True),f(v,False)) for v in g];info+=(tuple((len(x[2]),len(x[3])) for x in vs),);q=b.q
        if len(g)==1:
            pos=[q]+[q+e*3**j for j in range(len(vs[0][2])//2) for e in(-1,1)]+[Ln.I[i] for i in range(len(vs[0][3]))]
        else:
            pos=[q-4,q-3,q-1,q-2]
            for v,c in zip(vs,(q-4,q-1)): pos+=[c+e*3**j for j in range(2,2+(len(v[2])-1)//2) for e in(-1,1)]
        a=b.arcs(len(pos),r);assert len(a)==len(pos);b.route(dict(zip(pos,a)),side=side[g[0]]);b.special(vs)
    for _ in range(s3): b.route(dict(zip((b.q,b.q+1),b.arcs(2,r))));b.two_more()
    return b,info
def colours(S):
    ad=defaultdict(list)
    for u,v,l in S: ad[u].append((v,l));ad[v].append((u,l))
    c={S[0][0]:0};st=[S[0][0]]
    while st:
        u=st.pop()
        for v,l in ad[u]:
            if v not in c:c[v]=(c[u]+l)%2;st.append(v)
    return c,ad
def plan(mu,R,D,used,rnd,seam):
    """list of (row counted from S's own end, +1 begins / -1 ends an arc of S / 'r'); p"""
    for _ in range(1500):
        if mu<=.75*R:
            p=0;d=rnd.randint(int(mu/10),int(mu/5));r=mu-d;a=rnd.randint(max(D,EDGE),r-d-D);ev=[(a,1),(a+d,-1),(r,'r')];ln='a'
        else:
            p=int(mu/R-.25) if seam is None else seam;rho=mu-p*R
            if p==0:
                ln='c';r=rnd.randint(int(.47*R),int(.53*R));rest=rho-r;n=2 if rest>.3*R else rnd.choice((1,2));top=r;ev=[(r,'r')];lo,hi=.03*R,.4*R
            else: ln='b';rest=rho;n=rnd.choice((1,2,3));top=R;ev=[];lo,hi=R/20,R/2
            ds=[]
            for i in range(n-1): ds.append(rnd.randint(int(lo),int(hi)))
            ds.append(rest-sum(ds))
            if not all(lo<=x<=hi for x in ds) or max(ds)>top-2*D-2: continue
            for x in ds: a=rnd.randint(D,int(top-x-D));ev+=[(a,1),(a+x,-1)]
        rows=[e[0] for e in ev]
        if min(rows)<max(D,EDGE) or max(rows)>R-max(D,EDGE): continue
        z=sorted(rows)
        if any(y-x<D for x,y in zip(z,z[1:])) or any(abs(x-y)<D for x in rows for y in used(1)) : continue
        return p,ev,ln
    return None
def build(S,k,seed,D,H=None,verbose=True):
    rnd=random.Random(seed);Ln=build.L.setdefault(k,Lines(k));w=Ln.w;N=sum(l for *_,l in S);side,ad=colours(S);m=len(S)
    H=max(range(m),key=lambda i:S[i][2]) if H is None else H
    st=[S[H][0]];T1={S[H][0]}
    while st:
        u=st.pop()
        for i,(a,b,_) in enumerate(S):
            if i!=H and u in(a,b):
                v=a+b-u
                if v not in T1:T1.add(v);st.append(v)
    T2=set(ad)-T1
    if len(T1)==1:T1,T2=T2,T1
    sd=rnd.random()
    t0,_=upper(Ln,T1,S,side,H,0,random.Random(sd));t2,i2=upper(Ln,T2,S,side,H,0,random.Random(sd+1))
    s3=next(s for s in range(w) if (N-t0.F-t2.F-2*s)%w==0)
    def first(): return upper(Ln,T1,S,side,H,s3,random.Random(sd))
    t1,i1=first();R=(N-t1.F-t2.F)//w;assert (N-t1.F-t2.F)%w==0
    S1=[i for i in range(m) if i!=H and S[i][0] in T1];S2=[i for i in range(m) if i!=H and S[i][0] in T2]
    pl={};keep={};kinds=[];corr={i:0 for i in range(m)}
    def layout():
        for t in range(60):
            rows=[];kinds.clear();ok=True
            for i in sorted(S1+S2,key=lambda i:S[i][2]):
                fl=i in S2;used=lambda _:[(R-x if fl else x) for x in rows]
                z=plan(S[i][2]//2+corr[i],R,D,used,rnd,keep.get(i))
                if not z: ok=False;break
                p,ev,ln=z;pl[i]=[p,ev];kinds.append((i,ln,p,round((S[i][2]/2+corr[i])/R-p,3)));rows+=[(R-e[0] if fl else e[0]) for e in ev]
            if ok:return
        raise SystemExit('no places: R %d'%R)
    layout()
    minH=[w]
    def middle():
        b,_=first();lab={}
        for t in b.tok:
            if not b.isarc(t): lab[t]=b.par[t][1]
        free=[t for t in b.tok if b.isarc(t) and t<b.par[t]]
        def take(i,n):
            for _ in range(n): t=free.pop();lab[t]=lab[b.par[t]]=i
        for i in S1: take(i,max(pl[i][0]-1,0))
        for i in S2: take(i,pl[i][0])
        take(H,len(free));E=[]
        for i in S1: E+=[(r,i,e==1) for r,e in pl[i][1]]
        for i in S2: E+=[(R-r,i,e!=1) for r,e in pl[i][1]]       # seen from above the roles are exchanged
        base=b.row
        def pick(i,n,rn):                                       # n pairs, all from different pieces
            out=[];pc=set();c=[t for t in b.tok if lab[t]==i];rn.shuffle(c);c.sort(key=lambda t:b.isarc(t),reverse=True)
            if i!=H and len(c)==2: return c                       # row r: E with E'
            for t in c:
                key=min(t,b.par[t]) if b.isarc(t) else t
                if key not in pc: pc.add(key);out.append(t)
                if len(out)==2*n:return out
            raise SystemExit('too few strands of %d: %d'%(i,len(c)))
        rn=random.Random(sd+2)
        for r,i,plus in sorted(E):
            minH[0]=min(minH[0],sum(lab[t]==H for t in b.tok))
            q=pick(H,2,rn) if plus else pick(i,1,rn)+pick(H,1,rn)
            b.route(dict(zip(b.exch_pos(),q)),base+r-1-b.row);n1,n2=b.exchange()
            for t,x in((n1,i if plus else H),(n2,H)): lab[t]=lab[b.par[t]]=x
        # joint: bottom strands of the turned-over part
        c=t2.par;bot={x:w-1-x for x in range(w)};pos={t:bot[x] for x,t in enumerate(t2.tok)}
        spec=defaultdict(list);caps=[]
        for t in t2.tok:
            if isinstance(c[t],tuple): spec[c[t][1]].append(pos[t])
            elif t<c[t]: caps.append((pos[t],pos[c[t]]))
        if len(T2)==1: assert len(caps)==Ln.q and list(spec)==[H]
        want={}
        for i in S1+S2+[H]:
            mine=[t for t in b.tok if lab[t]==i];ends=[t for t in mine if not b.isarc(t)];a=[t for t in mine if b.isarc(t) and t<b.par[t]]
            seq=ends[:1]+[x for t in a for x in(t,b.par[t])]+ends[1:]
            be=spec[i];nc=(len(seq)-len(be))//2;assert len(seq)==len(be)+2*nc,(i,len(seq),len(be))
            cs=[caps.pop() for _ in range(nc)]
            down=be[:1]*(i in S2)+[x for y in cs for x in y]+(be[1:] if i in S2 else be)
            for t,x in zip(seq,down):want[x]=t
        assert not caps
        cur=[want[x] for x in range(w)];ps={t:x for x,t in enumerate(b.tok)};pm=[ps[t] for t in cur];sn=set();odd=0
        for x in range(w):
            n=0
            while x not in sn:sn.add(x);x=pm[x];n+=1
            odd^=(n>0 and n%2==0)
        if odd:
            t=next(t for t in b.tok if lab[t]==H and b.isarc(t));u=b.par[t];x,y=[next(x for x in want if want[x]==z) for z in(t,u)];want[x],want[y]=u,t
        b.route(want,base+R-b.row)
        assert b.side==t2.side,'side of T2 wrong'
        a,ap=b.A[b.side],b.A[1-b.side];a2,a2p=t2.A[t2.side],t2.A[1-t2.side]
        l2,h2=np.concatenate(t2.lo),np.concatenate(t2.hi)
        fx=lambda x:a+a2+w-1-x
        fy=lambda y:ap+a2p-1-y
        l2,h2=(fx(l2),fy(h2)) if b.side==0 else (fy(l2),fx(h2))
        mk=dict(b.mark)
        for v,(sx,x) in t2.mark.items(): mk[v]=(sx,fx(x) if sx==b.side else fy(x))
        return np.concatenate(b.lo+[l2]),np.concatenate(b.hi+[h2]),mk,b.maxroute
    big=res=0
    for it in range(3):
        lo,hi,mk,mr=middle();got=stretch(lo,hi,N,S,mk);err={i:S[i][2]-got[i] for i in range(m)}
        assert all(e%2==0 for e in err.values()),err
        x=max(abs(err[i])//2 for i in err if i!=H)
        if DBG: print('  pass',it,'errors',err)
        if it==0:                 # what the text would shift; then plan again with the known part taken off
            big=x
            for i in S1+S2:corr[i]=err[i]//2;keep[i]=pl[i][0]     # p stays, also when mu crosses a seam
            layout()
        elif it==1:
            res=x
            for i in S1+S2:
                ev=pl[i][1];j=next((j for j,e in enumerate(ev) if e[1]=='r'),len(ev)-1);ev[j]=(ev[j][0]+err[i]//2,ev[j][1])
    ok=final(lo,hi,N,S)
    if verbose: print('OK ' if ok else 'BAD',[l for *_,l in S],'w',w,'N',N,'R',R,'H',H,'s',s3,'cases',kinds,i1,i2,'| longest route',mr,'shift needed, first plan',big,'after replanning',res,'least H strands',minH[0],flush=True)
    return ok
build.L={};DBG=0;EDGE=0
def adjm(lo,hi,N):
    x=np.concatenate([lo,N-hi]);y=np.concatenate([N-hi,lo]);o=np.argsort(x,kind='stable');x,y=x[o],y[o]
    return np.searchsorted(x,np.arange(N+2)),y
def walk(lo,hi,N):
    st,y=adjm(lo,hi,N);st=st.tolist();y=y.tolist();out=[];tot=0
    for v in range(N+1):
        if st[v+1]-st[v]!=2:
            for c in y[st[v]:st[v+1]]:
                p,l=v,1
                while st[c+1]-st[c]==2:
                    a=y[st[c]];n=a if a!=p else y[st[c]+1];p,c=c,n;l+=1
                if v<c:out.append((v,c,l))
    return out
def stretch(lo,hi,N,S,mk):
    f=lambda z:z[1] if z[0]==0 else N-z[1];d={(a,b):l for a,b,l in walk(lo,hi,N)};r=[]
    for u,v,_ in S:
        a,b=sorted((f(mk[u]),f(mk[v])));r.append(d[a,b])
    return r
def final(lo,hi,N,S):
    if len(lo)!=N or lo.max()+1+hi.max()+1!=N+1:return False
    if not (np.sort(N-hi-lo)==np.arange(1,N+1)).all():return False
    if len(np.unique(np.concatenate([lo,N-hi])))!=N+1:return False
    w=walk(lo,hi,N)
    if sum(l for *_,l in w)!=N:return False        # no cycle of nodes of degree 2
    def canon(T):
        ad=defaultdict(list)
        for u,v,l in T:ad[u].append((v,l));ad[v].append((u,l))
        c=lambda x,p:tuple(sorted((l,c(y,x)) for y,l in ad[x] if y!=p))
        return min(c(x,None) for x in ad)
    # connected: N edges, N+1 nodes, contracted graph connected
    seen={w[0][0]};ch=True
    while ch:
        ch=False
        for a,b,_ in w:
            if (a in seen)!=(b in seen):seen|={a,b};ch=True
    return len(seen)==len({x for a,b,_ in w for x in(a,b)}) and canon(w)==canon(S)
SP=lambda *l:[(0,i+1,x) for i,x in enumerate(l)]
if __name__=='__main__':
    t=time.time()
    build(SP(90000,90000,90000),3,1,1500)
    build(SP(30001,30000,400001),3,2,1500)
    print('time',time.time()-t)
