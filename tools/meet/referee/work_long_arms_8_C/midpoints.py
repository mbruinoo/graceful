# Independent test. Edges carry no boundary: midpoints of edges must be exactly the boundaries (as multisets).
import random,sys
from fractions import Fraction as Fr
from collections import Counter
from bisect import bisect_right
R=random.Random(int(sys.argv[2]) if len(sys.argv)>2 else 1)
class N:pass
def tree(h,H,thm,e,wtop):
    # returns a branch of height h; parent stretch w; sizes in NODES obey the theorem at (or near) its limits
    ctl=CTL
    f=8 if thm==1 else 4
    W=wtop*f**(H-1); L=100*W*(8**H if thm==1 else 1)
    def mk(h,w,target):
        x=N();x.h=h
        if h==0: x.len=x.nodes=target;x.w=0;return x
        # split target-w-1 nodes in S,B
        rest=target-w-1
        if thm==1: r=R.choice([Fr(1),Fr(29,10),Fr(1)+Fr(19*R.randrange(100),1000)]); S=-(-rest//(1+r)); B=rest-S
        else:
            hs=0 if R.random()<.5 else h-1
            m=R.randrange(3)
            if ctl: S=rest//2;B=rest-S
            elif m==0: S=(rest-6*W)//2;B=rest-S           # B-S = 6W (or +1)
            elif m==1 and hs: S=-(-(rest+10*W)//3);B=rest-S # B = 2S-10W
            else: S=-(-2*(rest+6*W)//5);B=rest-S           # B = 1.5S-6W
        S,B=int(S),int(B)
        a,b=h-1,(h-1 if thm==1 else hs)
        if thm==1:
            b=R.randrange(h); 
            if R.random()<.5:a,b=b,a
        elif S<L: a=b=0
        need=lambda g:L*(3 if thm==1 else Fr(5,2))**g*1  # room to split further
        x.kids=[mk(min(b,h-1) if S>=need(b) else 0,w*f,S), mk(a if B>=need(a) else 0,w*f,B)]
        x.w=w;x.len=w+sum(k.len for k in x.kids);x.nodes=w+1+sum(k.nodes for k in x.kids)
        assert x.nodes==target
        return x
    T=mk(H,wtop,int(L*(Fr(4) if thm==1 else Fr(3))**H*Fr(R.randrange(100,140),100)))
    # l and conditions rechecked
    ends=[];ws=[]
    def walk(x):
        if x.h==0 or not hasattr(x,'kids'): ends.append(x.nodes);x.h=0;return
        ws.append(x.w);[walk(k) for k in x.kids]
        x.h=1+max(k.h for k in x.kids);S,B=sorted(k.nodes for k in x.kids)
        if thm==1: assert 10*B<=29*S
        elif not ctl:
            assert B-S>=6*W and B<=2*S-10*W
            s=min(x.kids,key=lambda k:k.nodes)
            if s.h==0: assert 2*B<=3*S-12*W
        for k in x.kids:
            if k.h: assert k.w>=f*x.w
    walk(T);W2=max(ws);assert min(ends)>=W2*100*(8**T.h if thm==1 else 1)
    T.W=W2;T.wmin=min(ws);mu=Fr(T.wmin,20)
    def mm(x,m):
        x.m=m
        if x.h:[mm(k,m+x.w) for k in x.kids]
    mm(T,mu);T.mu=mu
    return T
# --- top-down: can root position t be reached? returns recipe, or None (budgeted random rows)
def on(x,t,thm):
    if x.h==0:
        s,m=x.len,x.m
        if t==s:return('one',)
        if (s+m)/2<=t<=s-m:return('hi',)
        if m<=t<=(s-m)/2:return('lo',)
        return None
    w=x.w;rows=[(p,ab) for p in(0,1) for ab in(0,1)];R.shuffle(rows)
    for p,ab in rows:
        P,F=x.kids[p],x.kids[1-p]
        tp=t-w-(0 if ab else F.len)
        if not 0<tp<=P.len:continue
        xx=(P.len+w-tp) if ab else F.len-tp
        if not 0<xx<F.len:continue
        f=free(F,xx,thm)
        if f is None:continue
        a=on(P,tp,thm)
        if a is None:continue
        return('j',p,ab,tp,xx,a,f)
    return None
def free(F,x,thm):
    if F.h==0:return('f',) if F.m<=x<=F.len-F.m else None
    w,m=F.w,F.m
    offs=[Fr(w,2)] if thm==1 else [m,w-m,Fr(w,2)]+[m+(w-2*m)*Fr(R.randrange(100),100) for _ in range(3)]
    for o in offs:
        if x+o<=F.len:
            r=on(F,x+o,thm)
            if r:return('jf',x+o,r)
    return None
# --- build. block=[len,kind,obj]; end=[block,offset,'p'/'f'/'u',rim]; returns line, edges, root end
def build(x,t,r):
    if x.h==0:
        s=x.len
        if r[0]=='one':
            b=[s,'z',{}];rt=[b,s,'p'];un=[b,None,'u'];b[2]['e']=[rt,un];return[b],[],rt
        A=[t,'z',{}];B=[s-t,'z',{}];rt=[A,t,'p'];un=[B,None,'u']
        if r[0]=='hi':a=[A,2*t-s,'f'];b=[B,s-t,'p']
        else:a=[A,Fr(0),'p'];b=[B,t,'f']
        A[2]['e']=[rt,a];B[2]['e']=[b,un];return[A,B],[[a,b]],rt
    _,p,ab,tp,xx,a,f=r;w=x.w
    LP,EP,rp=build(x.kids[p],tp,a);F=x.kids[1-p]
    if f[0]=='f':
        b=[F.len,'z',{}];rf=[b,xx,'f'];un=[b,None,'u'];b[2]['e']=[rf,un];LF,EF=[b],[]
    else:
        LF,EF,rf=build(F,f[1],f[2]);rf[1]=xx-(f[1]-F.w);rf[2]='f'
    i=[id(b) for b in LP].index(id(rp[0]))
    pos=posn(LP);gap=pos[id(rp[0])]+rp[0][0];assert gap==tp and rp[1]==rp[0][0]
    idx={id(b):k for k,b in enumerate(LP)}
    for ed in EP:
        lo,hi=sorted(ed,key=lambda q:idx[id(q[0])])
        if idx[id(lo[0])]<=i<idx[id(hi[0])]:
            s=pos[id(lo[0])]+lo[1]+pos[id(hi[0])]+hi[1]; mid=Fr(s)/2
            fr=[q for q in ed if q[2]=='f'];assert fr,'(a) fails'
            fr[0][1]+= w if mid>=gap else -w
    u=[0,'j',{}];ue=[u,Fr(0),'p'];u[2]['e']=[ue]
    Rb=[w,'z',{}];lo=[Rb,Fr(0),'p'];rt=[Rb,w,'p'];Rb[2]['e']=[lo,rt]
    LP=LP[:i+1]+[u,Rb]+LP[i+1:]
    return (LP+LF if ab else LF+LP),EP+EF+[[rp,ue],[ue,lo],[ue,rf]],rt
def posn(L):
    p={};a=Fr(0)
    for b in L:p[id(b)]=a;a+=b[0]
    return p
def check(T,L,E,rt,mu,e,stat):
    pos=posn(L);idx={id(b):k for k,b in enumerate(L)}
    bd=[pos[id(b)] for b in L[1:]]
    pt=lambda q:pos[id(q[0])]+q[1]
    assert sorted((pt(a)+pt(b))/2 for a,b in E)==sorted(bd),'midpoints'
    for b in L:
        if b[1]=='z':
            assert b[0]>=mu
            en=b[2]['e'];assert sum(q[2]=='f' for q in en)<=1
            for q in en:
                if q[2]=='f':assert mu<=q[1]<=b[0]-mu
                if q[2]=='p':assert q[1] in(0,b[0])
            if all(q[2]=='p' for q in en):assert {q[1] for q in en}=={0,b[0]}
    for a,b in E:
        if a[2]==b[2]=='p':assert abs(idx[id(a[0])]-idx[id(b[0])])==1
    # real sizes, adverse colours
    mode=R.randrange(3);cnt={}
    for b in L:
        if b[1]=='j':d=R.choice([1,-1]);b[2]['col']=0 if d==1 else 1;cnt[id(b)]=(1,0) if d==1 else (0,1)
        else:
            n=int(b[0])+R.choice([-1,0,1,2] if b[0].denominator==1 else [-1,0,1,2])
            d=R.choice([2*e,-2*e]) if mode==0 else (2*e if mode==1 else R.randint(-2*e,2*e))
            if (n-d)%2:d-=1 if d>0 else -1
            cnt[id(b)]=((n+d)//2,(n-d)//2)
    below={};a=[0,0]
    for b in L:below[id(b)]=tuple(a);a=[a[0]+cnt[id(b)][0],a[1]+cnt[id(b)][1]]
    ask={}
    used=[]
    for a,b in E:
        if a[2]=='p'and b[2]=='p':x,y=(a,b) if a[0][1]=='j' else(b,a);
        else:x,y=(a,b) if a[2]=='p' else(b,a)
        cx=x[0][2]['col'] if x[0][1]=='j' else R.randrange(2);cy=1-cx
        M_r=(pt(a)+pt(b))/2
        ks=[k for k in range(1,len(L)) if pos[id(L[k])]==M_r and min(idx[id(x[0])],idx[id(y[0])])<k<=max(idx[id(x[0])],idx[id(y[0])])]
        assert ks
        k=ks[0] if len(ks)==1 else None
        if k is None: # doubled position beside a junction: adjacent pair or the one not at a junction edge
            k=max(idx[id(x[0])],idx[id(y[0])]) if x[2]==y[2]=='p' else None
            assert k is not None,'ambiguous'
        used.append(k)
        M=sum(below[id(L[k])])
        cntx=cnt[id(x[0])][cx]
        if x[0][1]=='j':px=0
        else:px=1 if x[1]==0 else cntx-2
        if y[2]=='p':
            py=0 if y[1]==0 else cnt[id(y[0])][cy]-1
        else:py=M-1-(below[id(x[0])][cx]+px)-below[id(y[0])][cy]
        assert below[id(x[0])][cx]+px+below[id(y[0])][cy]+py==M-1,'sum'
        ask[id(x)]=(px,cx) if x[0][1]!='j' else None
        ask[id(y)]=(py,cy)
    assert sorted(used)==list(range(1,len(L)))
    for b in L:
        if b[1]!='z':continue
        en=b[2]['e'];r=[]
        for q in en:
            if id(q) in ask:r.append(ask[id(q)])
            else:r.append(None)
        if None in r:
            j=r.index(None);o=en[1-j];c=R.randrange(2)
            bottom = not(o[2]=='p' and o[1]==0)
            r[j]=(1,c) if bottom else (cnt[id(b)][c]-2,c)
        (p,cp),(q,cq)=r;A,B=cnt[id(b)][cp],cnt[id(b)][cq]
        assert 0<=p<A and 0<=q<B
        ok=lambda s,t:(min(s,t)<=4 and (min(s,t)>0 or max(s,t)>=5))
        assert (cp!=cq or p!=q) and (ok(p,q) or ok(A-1-p,B-1-q)),('D',p,q,A,B)
        for z in en:
            if z[2]=='f':
                p,c=ask[id(z)];stat['minplace']=min(stat.get('minplace',9**99),p,cnt[id(b)][c]-1-p)
CTL=0
def cd(x):
    if x.h==0:return x.m,x.m
    s=min(x.kids,key=lambda k:k.nodes);a,b=cd(s);return x.w+a,b
for thm in(1,2):
  tot=Counter();st={}
  for it in range(int(sys.argv[1])):
    e=R.choice([1,5,40]);H=R.randrange(1,6 if thm==1 else 7)
    T=tree(H,H,thm,e,2**H*(320*e+1200))
    if thm==2:
        lo,hi=cd(T);hi=T.len-hi
        ks=sorted(k.len for k in T.kids);base=[lo,hi]+[c+d for c in(T.w+ks[0],T.w+ks[1],T.w+ks[0]/2,T.w+ks[1]+Fr(ks[0],2),T.w+Fr(ks[1],2),Fr(T.len,2)) for d in(-3*T.W,-Fr(T.W,2),0,1,Fr(T.W,2),3*T.W)]
        zs=[z for z in base if lo<=z<=hi]+[lo+(hi-lo)*Fr(R.randrange(10**6),10**6) for _ in range(8)]
    else: zs=[T.len*Fr(R.randrange(10**6),10**6) for _ in range(12)]
    for z in zs:
        z=Fr(z);r=on(T,z,thm);tot['asked']+=1
        if r is None:tot['missed']+=1;continue
        L,E,rt=build(T,z,r);p=posn(L);assert p[id(rt[0])]+rt[1]==z
        check(T,L,E,rt,T.mu,e,st);tot['h%d'%T.h]+=1
  print('theorem',thm,dict(tot),st,flush=True)
CTL=1;tot=Counter()
for it in range(30):
    H=3;T=tree(H,H,2,1,2**H*1520)
    lo,hi=cd(T);hi=T.len-hi;ks=[k.len for k in T.kids]
    for z in [T.w+ks[0]+d*T.W for d in(-1,0,1)]+[T.w+Fr(ks[0],2),T.len-Fr(ks[0],2)]:
        tot['asked']+=1;tot['missed']+= on(T,Fr(z),2) is None
print('control thm2 with equal branches',dict(tot))
