"""Referee A (sorting): whole trees for Theorem 11 (SPREAD.md) and Theorem 10 (SORTING.md) with EXACT planning, one construction, no correction.
Grown out of work_weave_A2/build8.py (Lines, B, lemma3, the special rows 3.1/3.2); full sorting by the writer's src/blurred/sorting.py, every
stage tested here for 'the next places'; Lemma 13 rows, choice of pieces, placing of rows and the final check (check.cpp) are mine."""
import sys,os,random,time,subprocess
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));sys.path+=[HERE+'/../work_weave_A2',HERE+'/../../../../src/blurred'];sys.dont_write_bytecode=True
import build8 as b8, sorting
TMP='/tmp/claude-0/s/074123118019/scratchpad'
class NoPlan(Exception): pass
class B(b8.B):
    def raw(s,e,size):
        a,b=s.A[s.side],s.A[1-s.side];e=np.asarray(e,dtype=np.int32);X=a+e[:,0];Y=b+e[:,1]
        assert (np.sort(X+Y)==np.arange(s.F,s.F+len(e),dtype=np.int32)).all() and e[:,0].max()<size
        s.F+=len(e);l,h=(X,Y) if s.side==0 else (Y,X);s.lo.append(l);s.hi.append(h)
        s.A[s.side]+=size;s.side^=1;s.row+=1
    def perm(s,m):
        m=np.asarray(m,dtype=np.int32);t=[None]*s.w
        for x,y in enumerate(m.tolist()):t[y]=s.tok[x]
        s.raw(np.stack([np.arange(s.w,dtype=np.int32),m],1),s.w);s.tok=t
    def step(s,j,rot):
        L=s.L
        if not hasattr(L,'D'): L.D=[(np.arange(L.w)//3**i)%3 for i in range(L.k)]
        x=np.arange(L.w);r=np.zeros(L.w,int)
        for l,v in rot.items(): r[l]=v%3
        d=L.D[j]
        d1=np.array([1,2,1])[r[x-d*3**j]]                                  # rotation 0:(1,2) 1:(2,2) 2:(1,1)
        s.perm(sum(((L.D[i]+1)%3)*3**i for i in range(L.k) if i!=j)+(d+d1)%3*3**j)
        l0=sum(((L.D[i]+2)%3)*3**i for i in range(L.k) if i!=j)           # line that the strand had before stage 1
        s.perm(l0+(d+np.array([2,2,1])[r[l0]])%3*3**j)
    def route(s,want,n=None,side=None):
        r0=s.row;w=s.w;cur={t:x for x,t in enumerate(s.tok)};m=[None]*w
        for p,t in want.items(): m[cur[t]]=p
        used=set(want);free=[x for x in range(w) if m[x] is None]
        for x in free:
            if x not in used: m[x]=x;used.add(x)
        rest=iter([p for p in range(w) if p not in used])
        for x in free:
            if m[x] is None: m[x]=next(rest)
        if not sorting.even(m):
            assert len(free)>=2;a,b=free[:2];m[a],m[b]=m[b],m[a]
        if m!=list(range(w)):
            net,_,_=sorting.sort(s.L.k,tuple(m))
            for j,rot in net.steps: s.step(j,rot)
        u=s.row-r0;s.maxroute=max(s.maxroute,u)
        if n is None: s.pad(2 if side is None or side==s.side else 3)
        else:
            if not(n-u==0 or n-u>=2): raise NoPlan('route of %d stages, room %d'%(u,n))
            s.pad(n-u)
        assert all(s.tok[p]==t for p,t in want.items())
    def lemma13(s,j,chain):
        """Lemma 13 with g=3^j: chain = g+1 arcs (one end token each), right end of each joined to left end of the next"""
        w,q,k=s.w,s.q,s.L.k;g=3**j;W=3**(k-j);Q=W//2;P=s.L.P
        want={}
        for x in range(g): want[Q*g+x]=s.par[chain[x]];want[(Q+1)*g+x]=chain[x+1]
        s.route(want)
        C=[(Q,0),(W,Q+1)]+[(i,Q+2+i) for i in range(Q)]+[(Q+1+i,i) for i in range(Q+1)]
        E=[(X*g+x,Y*g+sum((x//3**i%3+1)%3*3**i for i in range(j))) for X,Y in C for x in range(g)]
        t=[None]*(w+g);ends={};joined=set()
        for x,y in E:
            if x>=w:
                if x not in ends: ends[x]=list(s.arc())
                t[y]=ends[x].pop()
            elif y<g:
                if t[y] is None: t[y]=s.tok[x]
                else: s.join(t[y],s.tok[x]);joined.add(y)
            else: t[y]=s.tok[x]
        assert len(joined)==g
        s.raw(E,w+g);s.tok=[None]*w;e2=[(p,P[p-g]) for p in range(g,w+g)]
        for p,y in e2: s.tok[y]=t[p]
        s.raw(e2,w+g);assert None not in s.tok
        return chain[0]                                              # an end of the merged arc
def pieces(b):
    """lengths of the upper pieces, walked in the graph from the present row: arcs {token: length}, ends {token:(stretch,length)}"""
    lo=np.concatenate(b.lo).tolist();hi=np.concatenate(b.hi).tolist()
    adj=[[] for _ in range(2*max(max(lo),max(hi))+2)]
    for x,y in zip(lo,hi): adj[2*x].append(2*y+1);adj[2*y+1].append(2*x)
    sd=b.side;base=b.A[sd];top={2*(base+x)+sd:x for x in range(b.w)};special={2*n+s:v for v,(s,n) in b.mark.items()}
    arcs={};ends={}
    for x,t in enumerate(b.tok):
        p=None;c=2*(base+x)+sd;l=0
        while True:
            if c in special: assert b.par[t][2]==special[c];ends[t]=(b.par[t][1],l);break
            if p is not None and c in top:
                u=b.tok[top[c]];assert b.par[t]==u
                if t<u: arcs[t]=l
                break
            nx=[n for n in adj[c] if n!=p];assert len(nx)==1;p,c=c,nx[0];l+=1
    return arcs,ends
def upper(Ln,part,S,side,rnd,s,mode):
    """mode: Lemma 13 rows 'keep' (one growing chain) / 'avoid' (no arc merged twice) ; 'short' = s rows W3.3 on the two shortest arcs"""
    b8.B=B
    b,info=b8.upper(Ln,part,S,side,None,0,rnd)
    if s==0: b.pad(2);return b,0
    if mode=='short':
        b.pad(2);A,_=pieces(b);C={t:l-2*b.row for t,l in A.items()}      # length of arc = C + 2*(present row)
        ends=lambda t:min(t,b.par[t])
        for _ in range(s):
            x,y=sorted((t for t in b.tok if b.isarc(t) and t<b.par[t]),key=lambda t:C[t])[:2]
            cx,cy=C[x],C[y];old=set(b.tok);b.lemma13(0,[x,y])
            C[ends(x)]=cx+cy+2*b.row
            for t in b.tok:
                if t not in old and b.isarc(t): C[ends(t)]=-2*b.row
        rows=s
    else:
        rest=s;cs=[]
        for j in range(Ln.k-4,-1,-1): c=rest//3**j;rest-=c*3**j;cs+=[j]*c
        merged=None;used=set();rows=len(cs)
        for j in cs:
            g=3**j;arcs=[t for t in b.tok if b.isarc(t) and t<b.par[t]];rnd.shuffle(arcs)
            mt=None if merged is None else min(merged,b.par[merged])
            if mode=='avoid': arcs=[t for t in arcs if t!=mt and t not in used]
            elif mt is not None: arcs=[mt]+[t for t in arcs if t!=mt]
            ch=arcs[:g+1];assert len(ch)==g+1
            merged=b.lemma13(j,ch);used.add(min(merged,b.par[merged]))
    b.pad(2)
    return b,rows
LINES={}
def build(S,H,k,cfg):
    """S=[(u,v,parity)], H = stretch cut (Thm 11: a leaf stretch, its leaf is z2); cfg: thm, s, mode, D, seed, R and weights/ratios"""
    t0_=time.time();rnd=random.Random(cfg.get('seed',1));Ln=LINES.setdefault(k,b8.Lines(k));w=Ln.w;m=len(S);thm=cfg['thm']
    side,ad=b8.colours(S)
    st=[S[H][0]];T1={S[H][0]}
    while st:
        u=st.pop()
        for i,(a,b,_) in enumerate(S):
            if i!=H and u in(a,b):
                v=a+b-u
                if v not in T1:T1.add(v);st.append(v)
    T2=set(side)-T1
    if len(T1)==1:T1,T2=T2,T1
    if thm==11: assert len(T2)==1
    s=cfg.get('s',13);mode=cfg.get('mode','short');sd=rnd.random()
    first=lambda:upper(Ln,T1,S,side,random.Random(sd),s,mode)
    second=lambda:upper(Ln,T2,S,side,random.Random(sd+1),0,mode)
    (t1,nrows),(t2,_)=first(),second()
    A1,E1=pieces(t1);A2,E2=pieces(t2);par2=dict(t2.par)
    S1=[i for i in range(m) if i!=H and S[i][0] in T1];S2=[i for i in range(m) if i!=H and S[i][0] in T2]
    R=cfg['R'];U=t1.F+t2.F;D=cfg['D'];lam={}
    if thm==11:
        wt=cfg['wt'];N=U+R*w
        for i in range(m):
            if i!=H: l=int(wt[i]*N/sum(wt));lam[i]=l+((l-S[i][2])%2)
    else:
        for i in S1+S2:
            c,plus=cfg['ratio'][i];l=int(round(c*R))+plus;lam[i]=l+((l-S[i][2])%2)
    if (U+R*w-sum(lam.values())-S[H][2])%2: R+=1
    N=U+R*w;lam[H]=N-sum(lam.values());assert lam[H]%2==S[H][2]%2,'parity of the last stretch'
    assert all(lam[i]>0 for i in lam)
    amax=max(A1.values())
    head=('w %d N %d R %d rows-for-N-mod-w %d (s=%d, %s) upper rows %d; longest upper arc %d = %.2f R = %.1f w; shortest stretch %d'
          %(w,N,R,nrows,s,mode,t1.row,amax,amax/R,amax/w,min(lam.values())))
    endsof=lambda E,i:[(t,l) for t,(st,l) in E.items() if st==i]
    ch={};Ev=[];extra=''
    if thm==11:
        P1=list(A1);rnd.shuffle(P1);P2=list(A2);rnd.shuffle(P2)
        order=[i for i in range(m) if i!=H];F=0;Lam=0;es={}
        for i in order:
            Lam+=lam[i];ee=endsof(E1,i);assert len(ee)==2
            F+=sum(l+R for _,l in ee)+A2[P2[0]];own=[];cp=[P2.pop(0)]
            while P1 and P2:
                add=A1[P1[0]]+2*R+A2[P2[0]]
                if abs(Lam-F-add)<abs(Lam-F): F+=add;own.append(P1.pop(0));cp.append(P2.pop(0))
                else: break
            assert (Lam-F)%2==0,'Lambda-F odd'
            es[i]=(Lam-F)//2;ch[i]=dict(own=own,oth=cp)
        ch[H]=dict(own=P1,oth=P2)
        assert len(P1)==len(P2),('left over',len(P1),len(P2))
        cnt={i:2*len(ch[i]['oth']) for i in order};cnt[H]=w-sum(cnt.values())
        extra='strands %s max|e|/R %.3f'%(sorted(cnt.values()),max(abs(e) for e in es.values())/R)
        head+='; '+extra
        if cnt[H]<9 or max(abs(e) for e in es.values())>.6*R-3*D: raise NoPlan(head+' -> shares not met (longest arc of a stretch cannot be matched)')
        nxt={i:(order[n+1] if n+1<len(order) else H) for n,i in enumerate(order)}
        placed=[]
        free=lambda r:D<=r<=R-D and all(abs(r-x)>D for x in placed)
        for i in order:
            e=es[i]
            for e1 in ([e] if abs(e)>=R/50 else [e+R//10,-(R//10)]):
                for att in range(4000):
                    r=rnd.randint(int(.2*R),int(.8*R));r2=r-e1
                    if .2*R<=r2<=.8*R and abs(e1)>D and free(r) and free(r2): break
                else: raise NoPlan(head+' -> no room for a pair')
                placed+=[r,r2];Ev+=[(r,i,nxt[i]),(r2,nxt[i],i)]
    else:
        longb=3*t1.row;P1=[t for t in A1 if A1[t]<=longb or cfg.get('give_long')];P2=list(A2);rnd.shuffle(P1);rnd.shuffle(P2)
        order=sorted(S1+S2,key=lambda i:lam[i])
        if cfg.get('give_long'):
            P1.sort(key=lambda t:-A1[t]);order=sorted(S1,key=lambda i:-lam[i])+S2
        rows=[];cases=[]
        for i in order:
            own,oth,A,Bp=(P1,P2,A1,A2) if i in S1 else (P2,P1,A2,A1)
            ee=endsof(E1 if i in S1 else E2,i);assert len(ee)==2
            known=ee[0][1]+ee[1][1];l=lam[i]
            f=lambda p:known+sum(A[t] for t in own[:p-1])+sum(Bp[t] for t in oth[:p])+2*p*R
            p=0;kind='small'
            if l/2>.75*R:
                while p<=len(own) and p+1<=len(oth) and l-f(p+1)>=R/2: p+=1
                kind='p' if p else 'zero'
            tw=l-(f(p) if p else known);assert tw%2==0;rho=tw//2
            for att in range(4000):
                ev=[]
                if kind=='small':
                    d=rnd.randint(max(int(rho/10),D),max(int(rho/5),D));r=rho-d;ok=r-d-D>=D
                    if ok: a=rnd.randint(D,r-d-D);ev=[(a,1),(a+d,-1),(r,'r')]
                else:
                    if kind=='zero': r=rnd.randint(int(.47*R),int(.53*R));rem=rho-r;top=r;mx=int(.4*R);ns=(1,2);ev=[(r,'r')]
                    else: rem=rho;top=R;mx=int(.45*R);ns=(1,2,3)
                    ds=[rnd.randint(D,mx) for _ in range(rnd.choice(ns)-1)];ds.append(rem-sum(ds))
                    ok=all(D<=x<=mx for x in ds) and max(ds)<=top-2*D-1
                    if ok:
                        for x in ds: a=rnd.randint(D,top-x-D);ev+=[(a,1),(a+x,-1)]
                if not ok: continue
                rr=[(R-e[0] if i in S2 else e[0]) for e in ev];z=sorted(rows+rr)
                if min(z)<D or max(z)>R-D or any(y-x<D for x,y in zip(z,z[1:])): continue
                break
            else:
                took=[A[t] for t in own[:max(p-1,0)]]+[Bp[t] for t in oth[:p]]
                raise NoPlan(head+' -> stretch %d: lambda/R %.3f, case %s p=%d, rho/R %.3f, longest arc taken %.2f R'%(i,l/R,kind,p,rho/R,max(took+[0])/R))
            rows+=rr;o=own[:max(p-1,0)];c=oth[:p];del own[:max(p-1,0)];del oth[:p]
            ch[i]=dict(own=o,oth=c,ev=ev);cases.append((i,kind,p,round(rho/R,3)))
        used=set()
        for i in S1: used|=set(ch[i]['oth'])
        for i in S2: used|=set(ch[i]['own'])
        ch[H]=dict(oth=[t for t in A2 if t not in used])
        for i in S1: Ev+=[((r, H, i) if e==1 else (r, i, H)) for r,e in ch[i]['ev']]
        for i in S2: Ev+=[((R-r, i, H) if e==1 else (R-r, H, i)) if e!='r' else (R-r,H,i) for r,e in ch[i]['ev']]   # roles exchanged from above
        head+='; cases (stretch,kind,p,rho/R) %s; lambda/R %s'%(cases,[round(lam[i]/R,3) for i in range(m)])
    # one construction
    b,_=first();assert b.F==t1.F
    lab={}
    def mark(t,i): lab[t]=i;lab[b.par[t]]=i
    for t,(st,l) in E1.items(): lab[t]=st
    if thm==11:
        for i in ch:
            for t in ch[i]['own']: mark(t,i)
    else:
        for i in S1:
            for t in ch[i]['own']: mark(t,i)
        for i in S2:
            for t in ch[i]['oth']: mark(t,i)
        for t in b.tok:
            if t not in lab: mark(t,H)
    assert all(t in lab for t in b.tok)
    base=b.row;rn=random.Random(5);least={}
    def note():
        c={}
        for t in b.tok: c[lab[t]]=c.get(lab[t],0)+1
        for i in range(m):
            if thm==11 or i==H: least[i]=min(least.get(i,w),c.get(i,0))
    def pick(i,n):
        out=[];pc=set();c=[t for t in b.tok if lab[t]==i];rn.shuffle(c);c.sort(key=lambda t:b.isarc(t),reverse=True)
        if thm==10 and i!=H and len(c)==2: return c
        for t in c:
            key=min(t,b.par[t]) if b.isarc(t) else t
            if key not in pc: pc.add(key);out.append(t)
            if len(out)==2*n:
                if any(lab[x]==lab[y]!=H and not b.isarc(x) and not b.isarc(y) for x,y in zip(out[::2],out[1::2])):
                    raise NoPlan('stretch %d has too few arcs: its two end pieces would be joined (%d strands; rows too narrow)'%(i,len(c)))
                return out
        raise NoPlan('too few strands of %d'%i)
    # (row, from, to): join two of `from`, begin an arc for `to`; second pair: of `from` (Thm 11) / of H (Thm 10)
    for r,fr,to in sorted(Ev):
        note()
        if thm==11: qs=pick(fr,2);second_=fr
        else:
            if fr==H: qs=pick(H,2)
            else: qs=pick(fr,1)+pick(H,1)
            second_=H
        b.route(dict(zip(b.exch_pos(),qs)),base+r-1-b.row);n1,n2=b.exchange()
        lab[n1]=lab[b.par[n1]]=to;lab[n2]=lab[b.par[n2]]=second_
    note()
    bot={t:w-1-x for x,t in enumerate(t2.tok)};flat=lambda cs:[bot[y] for t in cs for y in(t,par2[t])]
    want={}
    for i in range(m):
        mine=[t for t in b.tok if lab[t]==i];ends=[t for t in mine if not b.isarc(t)];a=[t for t in mine if b.isarc(t) and t<b.par[t]]
        seq=ends[:1]+[x for t in a for x in(t,b.par[t])]+ends[1:]
        if i==H: down=flat(ch[H]['oth'])+[bot[t] for t,l in endsof(E2,H)]
        elif i in S1: down=flat(ch[i]['oth'])
        else: e=[bot[t] for t,l in endsof(E2,i)];down=e[:1]+flat(ch[i]['own'])+e[1:]
        assert len(seq)==len(down),('strands at the end',i,len(seq),len(down))
        for t,x in zip(seq,down):want[x]=t
    assert len(want)==w
    cur=[want[x] for x in range(w)];ps={t:x for x,t in enumerate(b.tok)}
    if not sorting.even([ps[t] for t in cur]):
        t=next(t for t in b.tok if lab[t]==H and b.isarc(t));u=b.par[t];x,y=[next(x for x in want if want[x]==z) for z in(t,u)];want[x],want[y]=u,t
    b.route(want,base+R-b.row);assert b.side==t2.side,'side of T2'
    a,ap=b.A[b.side],b.A[1-b.side];a2,a2p=t2.A[t2.side],t2.A[1-t2.side]
    fx=lambda x:a+a2+w-1-x
    fy=lambda y:ap+a2p-1-y
    mk=dict(b.mark)
    for v,(sx,x) in t2.mark.items(): mk[v]=(sx,fx(x) if sx==b.side else fy(x))
    l2=np.concatenate(t2.lo);h2=np.concatenate(t2.hi)
    l2,h2=(fx(l2),fy(h2)) if b.side==0 else (fy(l2),fx(h2))
    mr=b.maxroute;fn=TMP+'/edges%d.bin'%os.getpid()
    ne=sum(len(x) for x in b.lo)+len(l2);assert ne==N,(ne,N)
    with open(fn,'wb') as f:
        np.array([N],dtype=np.int64).tofile(f)
        for blk,last in((b.lo,l2),(b.hi,h2)):
            for x in blk: x.astype(np.int32).tofile(f)
            last.astype(np.int32).tofile(f)
            blk.clear()
    out=subprocess.run([TMP+'/check',fn],capture_output=True,text=True).stdout;os.remove(fn)
    assert not out.startswith('BAD'),out
    got=[tuple(map(int,l.split())) for l in out.split('\n') if l];assert len(got)==m,len(got)
    val=lambda z:z[1] if z[0]==0 else N-z[1]
    d={(u,v):l for u,v,l in got};bad=[]
    for i,(u,v,_) in enumerate(S):
        key=tuple(sorted((val(mk[u]),val(mk[v]))))
        if d.get(key)!=lam[i]: bad.append((i,lam[i],d.get(key)))
    sh=[lam[i] for i in range(m)]
    print('OK ' if not bad else 'WRONG %s'%bad,head,'| m %d, stretches %d..%d, exchange rows %d, D %d, longest route %d, least strands %s (%.0f s)'
          %(m,min(sh),max(sh),len(Ev),D,mr,least,time.time()-t0_),flush=True)
    return not bad
def spider(par): return [(0,i+1,p) for i,p in enumerate(par)]
def cater(L,par):
    """caterpillar of L leaves, all branch nodes of degree 3: m = 2L-3"""
    n=L-2;E=[(i,i+1) for i in range(n-1)];x=n
    for i in range(n):
        for _ in range(3-(i>0)-(i<n-1)): E.append((i,x));x+=1
    return [(u,v,par[j%len(par)]) for j,(u,v) in enumerate(E)]
