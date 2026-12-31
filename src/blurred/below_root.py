"""Whole trees by BELOW_ROOT.md: wide start (branch nodes make the rows grow), special rows for many nodes at once, exchanges on tracks.
One pass, nothing corrected.  Rows, fan, sorting and the final check: notes/proofs/check_weave_B, check_spread_B.
Difference from the page: smaller width and height than its constants; few strands are moved by 3-cycles instead of a sorting."""
import sys,os,random,time,collections
_d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','notes','proofs')
for x in('check_weave_B','check_spread_B'): sys.path.insert(0,os.path.join(_d,x))
from build import Maps,Stop,colour
from spread import Rows2
from sorting import dig
from lemma import give_out
from final import final
import numpy as np
def M(k): return Maps.c.setdefault(k,Maps(k))
def lg(x): return round(np.log(x)/np.log(3))
def blow(e,g):
    """Lemma 1: every edge X -> Y of a small stage becomes g edges"""
    P=M(lg(g)).P if g>1 else [0];return [(x*g+a,y*g+int(P[a])) for x,y in e for a in range(g)]
class W(Rows2):
    def width(s,k): s.M=M(k);s.w=s.M.w;s.q=s.M.q
    def at(s,p,g): return [p*g+a for a in range(g)]
    def bring(s,pos,side=None):
        """strands of different arcs to the positions pos"""
        assert len(set(pos))==len(pos);a=s.arcs();RND.shuffle(a)
        if len(a)<len(pos): raise Stop('arcs')
        s.move(dict(zip(pos,a)),side=side)
    def move(s,want,n=None,side=None):
        few=len(want)*(8*s.M.k+2)<30*s.M.k**2 and len(want)<=s.w-2
        (s.route if few else s.fullsort)(want,n=n,side=side)
    def go(s,e,up,size,width):
        """a stage with edges e; up[x]: strands leaving position x downwards; returns the strands at the next row"""
        t=[[] for _ in range(width)]
        for x,y in e:t[y].append(up[x].pop())
        assert not any(up.values());s.edges(e,size);return t
    def ups(s): return {x:[int(t)] for x,t in enumerate(s.t)}
    def leafed(s,t,l): s.stop(int(t),l)
    def grow(s,u,vs,d,own,oth,lastleaf,lastown):
        """width u*g -> 3*u*g.  vs: g branch nodes of degree d (on this side); own/oth: leaves for each; one more leaf each at the end"""
        g=len(vs);k=lg(u);P=[int(x) for x in M(k).P];q=(u-1)//2;assert s.w==u*g;th=dict(enumerate(P));a=len(own[0]);b=len(oth[0]);src={}
        if a%2==0: r=q;pl=[q+e*c for c in range(1,a//2+1) for e in(1,-1)]
        else:                                                     # page, 3.2 (c)
            r=q+1;pl=[q+2]+[r+9*e*c for c in range(1,(a-1)//2+1) for e in(1,-1)];X=np.arange(u)
            th={x:sum(((dig(x,j)+1)%3 if j!=1 else (dig(x,1)+(-1 if x%3==1 else 1))%3)*3**j for j in range(k)) for x in range(u)};src[q]=r
        for x in pl:src[x]=r
        inv={y:x for x,y in th.items()};last=inv[q+b]
        pos=[y for x in [r]+pl+[inv[i] for i in range(b)]+([] if lastown else [last]) for y in s.at(x,g)]
        s.bring(pos,side=SIDE[vs[0]]);up=s.ups()
        for i,v in enumerate(vs):
            t=up[r*g+i].pop();s.stop(t,v);up[r*g+i]=[s.strand(v) for _ in range(d-1)]
            for x,l in zip(pl,own[i]): s.leafed(up[x*g+i].pop(),l)
        e=[(src.get(x,x),th[x]) for x in range(u)]+[(q if a%2 else r,u+i) for i in range(b+1)]
        t=s.go(blow(e,g),up,u*g,(u+1+b)*g)
        for i in range(b*g): s.leafed(t[i][0],oth[i%g][i//g]);t[i]=[]
        first=True
        for h in range(q+1,(3*u-1)//2+1):
            c=b if first else 0
            if not first:                                         # row 2h-2: the middle nodes begin arcs
                for x in s.at(h-1,g): assert not t[x];t[x]=list(s.arc(s.row))
                e=[(h-1+i,i) for i in range(h)]+[(i,h+i) for i in range(h)];t=s.go(blow(e,g),dict(enumerate(t)),(2*h-1)*g,2*h*g)
            e=[(c+i,h+1+i) for i in range(h)]+[(c+h+i,i) for i in range(h)]
            up=dict(enumerate(t));t=s.go(blow(e,g),up,(2*h+c)*g,(2*h+1)*g);first=False
        s.width(k+1+lg(g));q=(3*u-1)//2;P=[int(x) for x in M(k+1).P];U=3*u
        if lastown:
            for x,l in zip(s.at(q,g),lastleaf): t[x]=[s.strand(l)]
            t=s.go(blow(list(enumerate(P)),g),dict(enumerate(t)),U*g,U*g)
        else:
            for x in s.at(q,g): t[x]=list(s.arc(s.row))
            t=s.go(blow(list(enumerate(P))+[(q,U)],g),dict(enumerate(t)),U*g,(U+1)*g)
            for x,l in zip(range(g),lastleaf): s.leafed(t[x][0],l);t[x]=[]
            t=s.go(blow([(p,P[p-1]) for p in range(1,U+1)],g),dict(enumerate(t)),(U+1)*g,U*g)
        s.t=np.array([x[0] for x in t])
    def many(s,groups,g):
        """g copies of a row 5.1 or 5.2; groups: g lists of (v,d,own,oth)"""
        U=s.w//g;P=[int(x) for x in M(lg(U)).P];I=[int(x) for x in M(lg(U)).I];q=(U-1)//2;G=groups[0];one=len(G)==1;b=len(G[0][3]) if one else 0;src={};R=[]
        for j,(v,d,own,oth) in enumerate(G):
            a=len(own);r=q if one else (q-4,q-1)[j]
            pl=[q+e*c for c in range(1,a//2+1) for e in(1,-1)] if one else [q-3 if j==0 else q-2]+[r+9*e*c for c in range(1,(a-1)//2+1) for e in(1,-1)]
            for x in pl:src[x]=r
            R.append((r,pl))
        assert max(list(src)+[0])<U and min(list(src)+[0])>=0
        pos=[y for r,pl in R for x in [r]+pl for y in s.at(x,g)]+[y for i in range(b) for y in s.at(I[i],g)]
        s.bring(pos,side=SIDE[G[0][0]]);up=s.ups()
        for i in range(g):
            for (r,pl),(v,d,own,oth) in zip(R,groups[i]):
                s.stop(up[r*g+i].pop(),v);up[r*g+i]=[s.strand(v) for _ in range(d-1)]
                for x,l in zip(pl,own): s.leafed(up[x*g+i].pop(),l)
        t=s.go(blow([(src.get(x,x),P[x]) for x in range(U)]+[(q,U+i) for i in range(b)],g),up,U*g,(U+b)*g)
        if b:
            for i in range(b*g): s.leafed(t[i][0],groups[i%g][0][3][i//g]);t[i]=[]
            t=s.go(blow([(p,P[p-b]) for p in range(b,U+b)],g),dict(enumerate(t)),(U+b)*g,U*g)
        s.t=np.array([x[0] for x in t])
    def more(s,g):
        """2g more edges: g copies of row 5.3"""
        U=s.w//g;q=(U-1)//2;P=[int(x) for x in M(lg(U)).P];a=[t for t in s.arcs() if s.len(t)<=8*s.row];RND.shuffle(a)
        if len(a)<2*g: raise Stop('short arcs')
        s.move(dict(zip(s.at(q,g)+s.at(q+1,g),a)));up=s.ups()
        for x in range(g): up[U*g+x]=list(s.arc(s.row))
        e=[(q,0),(U,q+1)]+[(i,q+2+i) for i in range(q)]+[(q+1+i,i) for i in range(q+1)]
        t=s.go(blow(e,g),up,(U+1)*g,(U+1)*g)
        for x in range(g): s.join(*t[x]);t[x]=[]
        s.t=np.array([x[0] for x in s.go(blow([(p,P[p-1]) for p in range(1,U+1)],g),dict(enumerate(t)),(U+1)*g,U*g)])
def parts(S,k,a,info):
    """which special nodes go where: the growing steps of both starts, then Lemma 3 for the rest (all in the first part)"""
    adj,side=colour(S);lv=[v for v in adj if len(adj[v])==1];br=[v for v in adj if len(adj[v])>1];RND.shuffle(lv);RND.shuffle(br);deg={v:len(adj[v]) for v in adj}
    need=sum(3**i for i in range(k-a));tau=max((0,1),key=lambda c:sum(side[l]==c for l in lv));types=collections.Counter((deg[v],side[v]) for v in br)
    out=[]
    z2=lv.pop()
    for part in(0,1):
        st=[]
        for i in range(k-a):
            g=3**i;ok=[(d,c) for d,c in types if sum((deg[v],side[v])==(d,c) for v in br)>=g and sum(side[l]==tau for l in lv)>=g*(d-2)]
            if not ok: raise Stop('too few nodes of one kind for the start')
            d,c=max(sorted(ok),key=lambda x:sum((deg[v],side[v])==x for v in br));vs=[v for v in br if (deg[v],side[v])==(d,c)][:g];br=[v for v in br if v not in vs];L=[l for l in lv if side[l]==tau][:g*(d-2)];lv=[l for l in lv if l not in L]
            x=[L[g*j:g*j+g] for j in range(d-2)];lst=x.pop();mine=[[y[i] for y in x] for i in range(g)]
            st.append((vs,d,mine if c==tau else [[]]*g,mine if c!=tau else [[]]*g,lst,c==tau));info['start: degree %d, leaves on %s side'%(d,'its' if c==tau else 'the other')]+=g
        out.append(st)
    z,c,pairs,gv=give_out({v:deg[v] for v in br},lv,side)
    return adj,side,deg,z2,out,z,c,pairs,gv
def start(k0,z,c,own,deg,steps,k,size):
    b=W(M(k0),SIDE[z if c is None else c],size)
    if c is None: b.t[b.q]=b.strand(z);b.plain(b.M.P)
    else: b.node={};b.branch([(c,deg[c],own,[])],True)
    for vs,d,ow,ot,lst,lo in steps: b.grow(3**k0,vs,d,ow,ot,lst,lo)
    assert b.w==3**k;return b
def build(S,k,a,seed=1,low=0):
    global RND,SIDE
    RND=random.Random(seed);info=collections.Counter();N=sum(l for *_,l in S);w=3**k;m=len(S);lam=[l for *_,l in S]
    adj,side,deg,z2,(st1,st2),z,c,pairs,gv=parts(S,k,a,info);SIDE=side;own=lambda v:[x for x in gv[v] if side[x]==side[v]];oth=lambda v:[x for x in gv[v] if side[x]!=side[v]]
    size=N
    t2=start(a,z2,None,None,deg,st2,k,size);pv={v for p in pairs for v in p};state=RND.getstate()
    kinds=collections.defaultdict(list)
    for v in gv:
        if v!=c and v not in pv: kinds[('one',side[v],deg[v],len(own(v)))].append([(v,deg[v],own(v),oth(v))])
    for p in pairs:
        p=sorted(p,key=lambda v:deg[v]);kinds[('two',side[p[0]],deg[p[0]],deg[p[1]])].append([(v,deg[v],own(v),[]) for v in p])
    def first(s,size):
        RND.setstate(state);b=start(a,z,c,own(c) if c is not None else None,deg,st1,k,size);wide=(b.row,b.F)
        for kd in sorted(kinds):
            n=list(kinds[kd]);dm=max(x[1] for x in n[0]);jm=k-3-lg(3**int(np.ceil(np.log(max(1,dm/4))/np.log(3))))
            while n:
                j=min(jm,int(np.log(len(n)+.1)/np.log(3)));g=3**j;b.many(n[:g],g);n=n[g:]
        j=k-2;b.first=b.row
        while s:
            while 3**j>s:j-=1
            b.more(3**j);s-=3**j
        return b,wide
    F=first(0,size)[0].F;s=(N-F-t2.F)*pow(2,-1,w)%w;b,wide=first(s,N);assert (N-b.F-t2.F)%w==0;R=(N-b.F-t2.F)//w;base=b.row
    far=max(b.len(t) for t in b.arcs())/base
    # shares
    lab={};lab2={}
    def hand(x,lb):
        got=collections.defaultdict(list)
        for t in x.t:
            if not x.isarc(int(t)): got[x.end[int(t)][1]].append(int(t))
        for v,tk in got.items():
            assert len(tk)==deg[v]
            for t,i in zip(tk,adj[v]):lb[t]=i
    hand(b,lab);hand(t2,lab2);assert len(lab)+len(lab2)==2*m
    A=b.arcs();C=t2.arcs();RND.shuffle(A);RND.shuffle(C);order=list(range(m));RND.shuffle(order);caps={};Fi=L=0;e={};share={}
    for n_,i in enumerate(order):
        E=[t for t in lab if lab[t]==i];E2=[t for t in lab2 if lab2[t]==i];na=len(E2)//2 if len(E2)==2 else 0;nc=1 if len(E)==2 else 0;assert len(E)+len(E2)==2
        ar=[A.pop() for _ in range(na)];cp=[C.pop() for _ in range(nc)]
        Fi+=sum(b.len(t) for t in E)+sum(t2.len(t) for t in E2)+sum(b.len(t) for t in ar)+sum(t2.len(t) for t in cp)+R*(len(E)+2*na);L+=lam[i]
        while A and C:
            d=2*R+b.len(A[-1])+t2.len(C[-1])
            if n_<m-1 and abs(L-Fi-d)>=abs(L-Fi):break
            ar.append(A.pop());cp.append(C.pop());Fi+=d
        for t in ar:lab[t]=lab[b.end[t]]=i
        caps[i]=cp;share[i]=len(E)+2*len(ar);assert (L-Fi)%2==0;e[i]=(L-Fi)//2
        if abs(e[i])>.8*R: raise Stop('share %.2f R'%(e[i]/R))
    assert not A and not C and e[order[-1]]==0 and L==N==Fi
    # exchanges: rows, then tracks zone by zone
    K=2*(20*k*k-22*k+3)+2;V=4*(K+3);ev=[];op=lambda r:r%V>K+2
    for x_,i in enumerate(order[:-1]):
        for _ in range(20000):
            x=RND.randint(int(.05*R),int(.3*R))*(1 if e[i]>=0 else -1);u=[]
            for d in(e[i]+x,-x):
                lo_,hi=max(K+3,K+3+d),min(R-V-K,R-V-K+d)
                if lo_<=hi: p=RND.randint(lo_,hi);u+=[(p,i,order[x_+1]),(p-d,order[x_+1],i)]
            if len(u)==4 and all(op(y[0]) for y in u):break
        else: raise Stop('no places, R = %d, height %d'%(R,base))
        ev+=u
    ev.sort();low3=(4,5,3,7);most=0;mrow=max(collections.Counter(r for r,_,_ in ev).values());n=0;least=w;P=b.M.P;I=b.M.I
    while n<len(ev):
        z_=ev[n][0]//V;ge=[x for x in ev[n:] if x[0]//V==z_];n+=len(ge);z0=z_*V+K;most=max(most,len(ge))
        if len(ge)>w//9: raise Stop('tracks')
        for _ in range(base+z_*V-b.row): b.plain(P)
        tr=RND.sample(range(w//9),len(ge));want={};skip=set();todo=collections.defaultdict(list)
        for (r,i,j),T in zip(ge,tr):                              # T: the track, a block of 9 positions in row z0, carried on by P
            for _ in range((r-1-z0)%3): T=int(P[T*9])//9
            c_=[t for t in map(int,b.t) if lab[t]==i and b.isarc(t) and t<b.end[t] and t not in skip and b.end[t] not in skip]
            if len(c_)<4: raise Stop('stretch short of arcs')
            tk=RND.sample(c_,4);skip|=set(tk)
            for y,t in zip(low3,tk):
                x=T*9+y                                           # position in row r-1; back to row z0
                for _ in range((r-1-z0)%3): x=int(I[x])
                want[x]=t
            todo[r].append((T,i,j))
        assert len(want)==4*len(ge);b.fullsort(want,n=base+z0-b.row)
        UP=M(3).up;hi=max(todo)
        for r in range(z0+1,hi+2):                                # the stage from row r-1 to row r
            th={x:[int(P[x])] for x in range(w)}
            up=b.ups();mult=[]
            for T,i,j in todo.get(r,[]):                          # up stage of an exchange in row r: block T above
                o=int(P[T*9])//9*9
                for y,x in UPT: th.pop(T*9+y,None)
                for y,x in UPT: th.setdefault(T*9+y,[]).append(o+x)
            for T,i,j in todo.get(r-1,[]):                        # down stage of an exchange in row r-1
                B_=int(P[T*9])//9;o=int(P[B_*9])//9*9
                for y in range(9): th[B_*9+y]=[]
                for x,y in DNT: th[B_*9+x].append(o+y)
                up[B_*9+1]=list(new[T][0]);up[B_*9+2]=list(new[T][1]);up[B_*9]=[];up[B_*9+3]=[]
            t=b.go([(x,y) for x in th for y in th[x]],up,w,w);new={}
            for T,i,j in todo.get(r,[]):
                o=int(P[T*9])//9*9
                for x in(0,3): b.join(*t[o+x]);t[o+x]=[]
                x,y=b.arc(b.row),b.arc(b.row);new[T]=(x,y)
                for q_ in x:lab[q_]=j
                for q_ in y:lab[q_]=i
            b.t=np.array([x[0] if x else -1 for x in t])
        cnt=collections.Counter(lab[int(t)] for t in b.t);least=min(least,min(cnt.values()))
    # the common row
    pos={int(t):w-1-x for x,t in enumerate(t2.t)};want={}
    for i in range(m):
        E=[int(t) for t in b.t if lab[int(t)]==i and not b.isarc(int(t))];ar=[int(t) for t in b.t if lab[int(t)]==i and b.isarc(int(t)) and t<b.end[int(t)]];E2=[t for t in lab2 if lab2[t]==i]
        up=E[:1]+[x for t in ar for x in(t,b.end[t])]+E[1:];cp=[x for t in caps[i] for x in(t,t2.end[t])];dn=cp+E2 if len(E2)<2 else E2[:1]+cp+E2[1:]
        assert len(up)==len(dn)==share[i]
        for t,x in zip(up,dn):want[pos[x]]=t
    ps={int(t):x for x,t in enumerate(b.t)};pm=[ps[want[x]] for x in range(w)];seen=set();odd=0
    for x in range(w):
        n=0
        while x not in seen:seen.add(x);x=pm[x];n+=1
        odd^=n>0 and n%2==0
    if odd: t=b.arcs()[0];u=b.end[t];x,y=(next(x for x in want if want[x]==q_) for q_ in(t,u));want[x],want[y]=u,t
    b.fullsort(want,base+R-b.row);assert b.side==t2.side,'side'
    A1,A2,B1,B2=b.A[b.side],b.A[1-b.side],t2.A[t2.side],t2.A[1-t2.side];l2,h2=t2.lo[:t2.F],t2.hi[:t2.F]
    l,h=(A1+B1+w-1-l2,A2+B2-1-h2) if b.side==0 else (A2+B2-1-l2,A1+B1+w-1-h2);b.lo[b.F:]=l;b.hi[b.F:]=h
    return b.lo,b.hi,N,dict(w=w,first_width=3**a,N=N,m=m,wide_after_rows=wide[0],wide_after_edges=wide[1],fan_edges=(w*w-1)//2,s=s,height=base,longest_arc=round(far,1),R=R,shares=(min(share.values()),max(share.values())),least=least,most_exchanges_in_a_zone=most,in_a_row=mrow,info=dict(info))
UPT=[(4,0),(5,0),(3,3),(7,3),(8,4),(6,5),(1,6),(2,7),(0,8)]       # (above, here)
DNT=[(1,3),(1,4),(2,5),(2,7),(4,8),(5,6),(6,0),(7,1),(8,2)]       # (here, below)
def tree(B,degs,r):
    """random tree with B branch nodes of degrees from degs"""
    d=[r.choice(degs) for _ in range(B)];E=[];free=[0]*d[0];n=B
    for v in range(1,B): i=r.randrange(len(free));u=free.pop(i);E.append((u,v));free+=[v]*(d[v]-1)
    for u in free:E.append((u,n));n+=1
    return E
def alone(k0,k,d,own):
    """the wide start alone, then one row 5.1 and one row 5.2 for many nodes and one 5.3; the graph is checked from its edges only"""
    global RND,SIDE
    RND=random.Random(k0*1000+k*10+d);SIDE=collections.defaultdict(int);b=W(M(k0),0,3**k*(3*(40*k*k+40)+60*3**k0) if k>k0 else 3**k*9**k0);c=100;b.t[b.q]=b.strand(1);b.plain(b.M.P);want=collections.Counter({1:1})
    def new(n):
        nonlocal c;c+=n;return list(range(c-n,c))
    def check(n):
        l,h=b.lo[:b.F],b.hi[:b.F];assert (np.sort(l.astype(int)+h)==np.arange(b.F)).all()
        x=np.bincount(l,minlength=b.A[0]+(b.side==0)*b.w);y=np.bincount(h,minlength=b.A[1]+(b.side==1)*b.w);assert len(x)==b.A[0]+(b.side==0)*b.w and len(y)==b.A[1]+(b.side==1)*b.w
        (x,y)[b.side][-b.w:]+=1;got=collections.Counter(np.concatenate([x,y]).tolist());del got[2];assert got==want,(got,want)
        from scipy.sparse import coo_matrix
        from scipy.sparse.csgraph import connected_components as cc
        V=len(x)+len(y);C,lb=cc(coo_matrix((np.ones(b.F),(l,h.astype(int)+len(x))),shape=(V,V)));assert C==V-b.F                # no cycle
        g=collections.defaultdict(list);o=0 if b.side==0 else len(x)
        for t,p in zip(b.t,range(b.w)): g[lb[o+b.A[b.side]+p]].append(int(t))
        for z in g.values():                                      # pieces as the program thinks they are
            assert (len(z)==2 and b.end[z[0]]==z[1]) or len({b.end[t] for t in z})==1 and not b.isarc(z[0])
        print('  w %d: %s after %d rows, %d edges; a fan of this width has %d'%(b.w,n,b.row,b.F,(b.w**2-1)//2),flush=True)
    print('first width %d, degree %d, leaves on %s side'%(3**k0,d,'their own' if own else 'the other'))
    for i in range(k-k0):
        g=3**i;vs=new(g);L=[[new(1)[0] for _ in range(d-3)] for _ in vs];e=[[]]*g;b.grow(3**k0,vs,d,L if own else e,e if own else L,new(g),own);want[d]+=g;want[1]+=g*(d-2)
    check('start')
    g=3**(k-3);dd=d+d%2 if own else d;a=0 if not own else dd-2
    if a%2==0: vs=new(g);b.many([[(v,dd,new(a),new(dd-2-a))] for v in vs],g);want[dd]+=g;want[1]+=g*(dd-2);check('%d nodes in one row 5.1'%g)
    if k0>=4: g=3**(k-4);b.many([[(new(1)[0],3,new(1),[]),(new(1)[0],5,new(3),[])] for _ in range(g)],g);want[3]+=g;want[5]+=g;want[1]+=4*g;check('%d pairs in one row 5.2'%g)
    g=3**(k-3);b.more(g);check('one row 5.3 with %d more edges'%(2*g))
if __name__=='__main__' and sys.argv[1]=='start':
    for d in(3,4,5,6):
        for own in(True,False): alone(3 if d<5 else 4,6,d,own)
    alone(3,8,3,True);alone(3,9,3,False)
elif __name__=='__main__':
    k,a,B,R,mode,n,seed=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5],int(sys.argv[6]),int(sys.argv[7]);r=random.Random(seed);c=collections.Counter()
    for _ in range(n):
        degs={'cubic':[3],'mixed':[3,3,3,3,4],'four':[4],'five':[5],'six':[6]}[mode.split('-')[0]];E=tree(B,degs,r);N=R*3**k;x=[r.uniform(1,1.3) for _ in E];S=[]
        for (u,v),y in zip(E,x):
            l=int(N*y/sum(x));par={'any':r.randrange(2),'even':0,'oddlegs':int(v>=B)}[mode.split('-')[1]];S.append((u,v,l-l%2+par))
        t=time.time()
        try: o=build(S,k,a,r.randrange(10**6));f=final(*o[:3],S);print(f,o[3],'%ds'%(time.time()-t),flush=True)
        except Stop as e: f='stop';print('stop',e,flush=True)
        c[f]+=1
    print(dict(c))
