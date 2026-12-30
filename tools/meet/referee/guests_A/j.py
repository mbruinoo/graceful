exec(open('t.py').read())
def rev(items):
    out=[]
    for x in reversed(items):
        if isinstance(x,list): out.append([ch[::-1] for ch in reversed(x)])
        else: out.append(x)
    return out
def nodes_of(items):
    s=[]
    for x in items:
        if isinstance(x,list):
            for c in x: s+=ids_of(c)
        else: s+=list(x[1])
    return s
def ends(items): return items[0][0][0][1][0], items[-1][-1][-1][1][0]
class B_:  # builder
    def __init__(s,t,M,n1): s.t=t;s.M=M;s.n1=n1;s.maxg=2
    def run(s,prev,sizes,prefix=None):
        chs=[]
        sz=[]
        for m in sizes:
            while m>230:
                q=max(175 if m>=175+s.n1 else m-s.n1,67); sz.append(q);m-=q
            sz.append(m)
        for m in sz:
            ch,prev=chunk(s.t,word(m),prev);chs.append(ch)
        return chs,prev
    def guest_at(s,prev,g):
        sp=s.t.node(1-s.t.col[prev]);s.t.edge(prev,sp);return embed(s.t,sp,g),sp
    def stretch(s,prev,free_first=None,free_last=None,k=None):
        """items in order from prev; free_first/free_last: chunk sizes of the outer runs"""
        t=s.t;n1=s.n1
        k=rnd.randrange(0,s.maxg+1) if k is None else k
        gs=[guest(s.M) for _ in range(k)]
        def pd(g):
            adj,col,f,u=g;z=sum(c==col[u] for c in col);p=min(f[u],z-1-f[u]);return p,z-1-p
        items=[]
        for i in range(k+1):
            sizes=[]
            if i==0 and free_first: sizes+=free_first
            if i==k and free_last: sizes+=free_last
            if not sizes: sizes=[n1]
            if 0<i<k:
                a,b=pd(gs[i-1]),pd(gs[i])
                # tight in either reading direction
                if (a[1]>4 and b[0]>4) or (b[1]>4 and a[0]>4): sizes=[n1,n1+3]
            r,prev=s.run(prev,sizes);items.append(r)
            if i<k:
                g,prev=s.guest_at(prev,gs[i]);items.append(g)
        return items,prev
def lab_plain(t,items,first,last):
    return stack(t,chain(t,items[0],first,last))
def L1(t,items,p,e):  # first end place p, last end depth e
    if len(items)==1: return lab_plain(t,items,('p',p),('d',e))
    return thm(t,items,p,('d',e))
def near_depth(t,items,x):  # items ordered from the junction; near end at depth x
    return L1(t,rev(items),0 if x!=0 else 5,x)
def count(t,ids,c): return sum(t.col[v]==c for v in ids)
def A_label(t,items,beta,x):  # items from a (near u) to far end: a on place beta, far end depth x
    if len(items)==1:
        return lab_plain(t,items,('p',beta),('d',x))
    r=rev(items); ids=nodes_of(r); a=ends(items)[0]
    N=count(t,ids,t.col[a])
    return turn(t,thm(t,r,x,('q',N-1-beta)))
def split_first(items):  # first letter of the first run, and the rest
    ch=items[0][0];letter=ch[0];rest=[[ch[1:]]+items[0][1:]]+items[1:]
    return letter,rest
def U_label(t,u,letter):
    c,ids=letter;d=[0,0,1,1][c]
    ids_=[u]+ids
    lab=solve(t,ids_,[(u,'p',d),(ids[0],'d',0)])
    return lab,d,side(t,lab,u)-1-d
def do_u(t,u,S,Blab_fn,Bids,A_far_depth,Y=None,Tdash=None,R=None,e=None):
    """blocks [T'] U B A [Y]; returns labelling, d"""
    letter,A=split_first(S)
    U,d,p=U_label(t,u,letter)
    B=turn(t,Blab_fn(p))
    a=ends(A)[0]; x=letter[1][0]; beta=count(t,Bids,t.col[x])
    Al=A_label(t,A,beta,A_far_depth)
    blocks=[]
    if Tdash: blocks.append(Tdash(d))
    blocks+=[U,B,Al]
    if Y: blocks.append(Y)
    return stack(t,blocks),d
def trial(shape,M,n1):
    t=T();b=B_(t,M,n1)
    R0,z=b.stretch(None)
    u=t.node(1-t.col[z]);t.edge(z,u)
    info={'u':u}
    Bit,_=b.stretch(u,k=rnd.randrange(0,2));Bids=nodes_of(Bit);nb=len(Bids)
    free=lambda nB:[max(n1,3*nB+10),n1+3]   # from chooser: a chunk, then b chunk
    Blab=lambda p:near_depth(t,Bit,p)
    if shape=='b0':   # S ends at a spine end
        S,_=b.stretch(u,free_first=free(nb))
        e=rnd.randrange(5)
        Q,d=do_u(t,u,S,Blab,Bids,1)
    else:
        if shape=='bQ':
            S,z2=b.stretch(u,free_first=free(nb))
            w=t.node(1-t.col[z2]);t.edge(z2,w)
            B2,_=b.stretch(w,k=rnd.randrange(0,2));B2ids=nodes_of(B2)
            S2,_=b.stretch(w,free_first=free(len(B2ids)))
            Qw,dw=do_u(t,w,S2,lambda p:near_depth(t,B2,p),B2ids,1)
            Q,d=do_u(t,u,S,Blab,Bids,dw,Y=Qw)
        else:  # 'cut': S chosen by both u and w
            # upper piece: shortest beginning with >= 3|B|+44 nodes
            up=[];m=3*nb+44
            upr,prev=b.run(u,[m]);upper=[upr]
            low_mid,prev=b.stretch(prev,free_last=None)
            # w-side free part: chunks ordered from w are (a, b), so built from the cut as (b, a)
            B2n=rnd.choice([n1,n1+20])
            tail,prev=b.run(prev,[n1+3,max(n1,3*(B2n+40)+10)])
            low_mid[-1]=low_mid[-1]+tail
            w=t.node(1-t.col[prev]);t.edge(prev,w)
            B2,_=b.stretch(w,k=0)
            B2ids=nodes_of(B2)
            assert len(B2ids)<=B2n+40
            C2,_=b.stretch(w,k=rnd.randrange(0,2))
            R=rev(low_mid)          # ordered from w towards the cut
            def Pw(e_):
                return do_u(t,w,R,lambda p:near_depth(t,B2,p),B2ids,e_,Tdash=lambda d:near_depth(t,C2,d))[0]
            Y=turn(t,Pw(1))
            Q,d=do_u(t,u,upper,Blab,Bids,1,Y=Y)
    # (P) for u with the parent stretch R0 (read from the root)
    e=rnd.randrange(5)
    Rl=L1(t,R0,e,d)
    lab=turn(t,stack(t,[Rl,Q]))
    root=ends(R0)[0]
    return t,lab,root,e
good=bad=nf=ctl=0;why={};big=0
shape=sys.argv[1];NT=int(sys.argv[3])
for it in range(NT):
    M=rnd.choice([2,8,10,14]);n1=max(67,3*M+16)
    try: t,lab,root,e=trial(shape,M,n1)
    except Fail as ex: nf+=1;why[str(ex)[:60]]=1;continue
    ids=list(lab);n=len(ids);big=max(big,n)
    ok=check(t,lab) and lab[root]==sum(t.col[v]==t.col[root] for v in ids)-1-e
    # whole tree: every node reachable from root must be labelled
    seen={root};st=[root]
    for v in st:
        for q in t.adj[v]:
            if q not in seen: seen.add(q);st.append(q)
    ok=ok and seen==set(ids)
    good+=ok;bad+=not ok
    l2=dict(lab);x,y=rnd.sample([v for v in ids if t.col[v]==0],2);l2[x],l2[y]=l2[y],l2[x];ctl+=not check(t,l2)
print(shape,'right',good,'wrong',bad,'notfound',nf,'controls rejected',ctl,'largest',big,list(why)[:4],flush=True)
