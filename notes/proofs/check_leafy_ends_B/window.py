"""Builds the window of leafy_ends_B.md section 5 with numbers of 3t+2 digits in base 3 and checks it.
Only changed edges are stored.  Usage: window.py seed count t
Wider than the page: T and U anywhere in shares 0.1 to 0.45, ladder steps up to 0.07w."""
import sys,random,os
from collections import Counter
from small import rule,step,cleanrule,ok,P as PP,TURN
from fractions import Fraction as Fr
seed,count,t=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
rnd=random.Random(seed)
K=3*t+2; w=3**K; q=(w-1)//2
FIX=PP[4]
if os.environ.get('NOTURN'): TURN=FIX          # no turning cells: the proof does not apply, the result may still be right
def cells(x):               # list of (nine digit, mark) low to high; last (nine,None)
    o=[]
    for _ in range(t):
        x,c=divmod(x,27); o.append((c%9,c//9))
    return o,x
def num(c,top):
    x=top
    for a,b in reversed(c): x=27*x+a+9*b
    return x
def mark(x): return tuple(b for a,b in cells(x)[0])
def inv(p): return tuple(p.index(i) for i in range(9))
FIXi,TURNi=inv(FIX),inv(TURN)
class Stage:
    def __init__(s,l,M): s.l,s.M=l,M
    def th(s,x):
        c,top=cells(x); return num([((TURN if i%(s.M+1)==s.l else FIX)[a],(b+1)%3) for i,(a,b) in enumerate(c)],FIX[top])
    def ph(s,y):
        c,top=cells(y); return num([((TURNi if i%(s.M+1)==s.l else FIXi)[a],(b+2)%3) for i,(a,b) in enumerate(c)],FIXi[top])
    # edges of the ladders: default, but top digits add up to 8
    def down(s,x): y=s.th(x); T=27**t; return y%T+(8-x//T)*T
    def up(s,y): x=s.ph(y); T=27**t; return x%T+(8-y//T)*T
def isbase(x,y):
    if not(0<=x<w and 0<=y<w): return False
    c,a=cells(x); d,b=cells(y)
    return 4<=a+b<=12 and all((v[1]-u[1])%3==1 and 4<=u[0]+v[0]<=12 for u,v in zip(c,d))
def near(share,width=0.004): return int((share+rnd.uniform(-width,width))*10**6)*w//10**6+rnd.randrange(w//10**4)
def xs(p): return range(max(0,p-4),min(8,p+4)+1)
def exchange(A,B,H):
    """numbers are hats (sum minus q)"""
    G=B+H-A
    da,db,dh=[cells(v) for v in (A,B,H)]
    inc=(0,)*5; E=[[] for _ in range(6)]; ends=[[] for _ in range(6)]  # B H y s r m : (x digit, y digit)
    SPL={0:(0,1),1:(2,0),2:(1,2)}
    for i in range(t+1):
        top=i==t
        d=tuple((u[1] if top else u[0][i][0]) for u in (da,db,dh))
        ch=None
        if top:
            ch=cleanrule(d,inc)
            if not ch or step(d,inc,ch)!=0: return None
        else:
            if rnd.random()<.8:
                want=rnd.randrange(3)
                for _ in range(60):
                    y=rnd.randrange(9);oy=rnd.choice((0,0,-1,1)); T=d[1]+d[2]+inc[0]+inc[1]-y-9*oy
                    m,om=T%9,T//9; s=rnd.randrange(9); os_=rnd.choice((0,0,-1,1))
                    o=(om-oy-os_)%3   # needed: om+or = oy+os mod 3
                    or_=(oy+os_-om)%3; or_=or_ if or_<2 else -1
                    r=rnd.randrange(9)
                    c=(y,m,s,r,oy,om,or_,os_)
                    if abs(om)>1: continue
                    oA=step(d,inc,c)
                    if oA is not None and (oy!=om if want==0 else or_!=oA if want==1 else True): ch=c;break
            if not ch: ch=rule(d,inc)
        oA=step(d,inc,ch); assert oA is not None
        y,m,s,r,oy,om,or_,os_=ch; ky,km,kA,kr,ks=inc
        def split(p,pp,raw):   # raw = x1+y2-4
            dd=raw-pp
            c=[x for x in xs(p) if x-dd in xs(pp)]; x=rnd.choice(c); z=x-dd
            return (x,p+4-x),(z,pp+4-z)
        e=[None]*6
        e[0],e[1]=split(d[1],d[2],y+9*oy-ky)
        Rr=r+9*or_-kr
        e[2],e[3]=split(y,s,y+s-Rr)
        e[4],e[5]=split(r,m,s+9*os_-ks)
        for j in range(6): E[j].append(e[j])
        inc=(oy,om,oA,or_,os_)
        if top: 
            if inc!=(0,)*5: return None
            break
        a,b,h=da[0][i][1],db[0][i][1],dh[0][i][1]; ky,km,kA,kr,ks=inc
        y=(-b-h+ky)%3; m=(-b-h+km)%3; s=(-a-y+kA)%3; r=(-y-s+kr)%3
        assert (-r-m+ks-s)%3==0
        dg=[b,h,y,s,r,m]
        for j in range(6): ends[j].append(SPL[dg[j]])
        u=lambda j:SPL[dg[j]][0]
        v=lambda j:SPL[dg[j]][1]-1 if dg[j]!=1 else -1
        raw=[u(0)+v(1)+ky-y,u(1)+v(0)+km-m,u(2)+v(3)+kA-a,u(3)+v(2)+kr-r,u(4)+v(5)+ks-s]
        assert all(z%3==0 for z in raw); inc=tuple(z//3 for z in raw)
    ed=[]
    for j in range(6):
        x=num([(E[j][i][0],ends[j][i][0]) for i in range(t)],E[j][t][0])
        yy=num([(E[j][i][1],ends[j][i][1]) for i in range(t)],E[j][t][1])
        ed.append((x,yy))
    eB,eH,ey,es,er,em=ed
    ins=[(eB[0],eH[1]),(eH[0],eB[1]),(ey[0],es[1]),(es[0],ey[1]),(er[0],em[1]),(em[0],er[1])]
    S=lambda z:z[0]+z[1]-q
    assert S(eB)==B and S(eH)==H and S(ins[2])==A and S(ins[5])==G
    assert S(ins[0])==S(ey) and S(ins[1])==S(em) and S(ins[3])==S(er) and S(ins[4])==S(es)
    return ed,ins,G
def rows_for(sp):           # Lemma 11: small rows by search
    n=len(sp)
    for _ in range(10**6):
        a=rnd.randrange(2); R=2*n+4
        rs=[2*rnd.randrange(1,R//2+2)+(s+a)%2 for e,s in sp]
        if len(set(rs))==n and min(rs)>=2 and sum(e*r for (e,s),r in zip(sp,rs))==0: return rs
def window(sp):
    rs=rows_for(sp)
    if rs is None: return 'no rows'
    M=max(rs)+3; r=[0]*(M+1)
    for (e,s),x in zip(sp,rs): r[x]=e
    if t<4*(M+1): return 'too few cells'
    eps=[];c=0
    for i in range(M): c+=r[i]; eps.append(c)
    v=[1+e for e in eps]; assert sum(v)==0
    Cc=max(map(abs,eps))+max(map(abs,r))+2
    dl=[0]*M; dl[0]=1
    for i in range(1,M-1): dl[i]=Cc+(Cc+v[i])%2
    im=min(range(M),key=lambda i:v[i]); assert v[im]<0
    while sum(a*b for a,b in zip(v,dl))>0: dl[im]+=2
    while sum(a*b for a,b in zip(v,dl))<0: dl[1]+=2
    assert sum(a*b for a,b in zip(v,dl))==0
    D=[w+x for x in dl]; Dm=[w-1]+D
    W=[(Dm[i]+Dm[i+1]-r[i])//2 for i in range(M)]+[w]; o=[(Dm[i]+(eps[i-1] if i else 0))//2 for i in range(M)]
    assert all((Dm[i]+Dm[i+1]-r[i])%2==0 for i in range(M)) and W[0]==w and o[0]==q
    X=[q]
    for i in range(M): X.append(X[i]+W[i]*(W[i]-1)//2+W[i+1]*(W[i+1]-1)//2+r[i]*o[i]-D[i]*o[i]-D[i]*(D[i]-1)//2)
    assert X[M]==0                                        # Lemma 10
    TT=[[] for _ in range(M+1)];UU=[[] for _ in range(M+1)]
    for i in range(1,M):
        k=W[i]-Dm[i]; x=X[i]/w
        n=8
        while True:
            nt,nu=n+max(k,0),n+max(-k,0); done=False
            for _ in range(200):
                up=rnd.uniform(.12,.43); ta=(x+nu*up)/nt
                if .12<=ta<=.43: done=True;break
            if done: break
            n+=2
        T=[near(ta) for _ in range(nt)]; U=[near(up) for _ in range(nu-1)]
        U.append(sum(T)-sum(U)-X[i]); assert .08*w<U[-1]<.47*w and len(set(T+U))==nt+nu
        TT[i],UU[i]=T,U
    stages=[];tot=0
    for i in range(M):
        st=Stage(i,M); sh=o[i]-q
        gu=[x-sh for x in TT[i]]+[-j for j in range(1,sh+1)]+list(range(w,W[i]-sh))
        lu=[x-sh for x in UU[i]]
        if i==0: gu.append(q)
        if r[i]>0: gu+=[q]*r[i]
        if r[i]<0: lu.append(q)
        gl=UU[i+1]+list(range(w,W[i+1])); ll=list(TT[i+1])
        assert len(gu)-len(lu)==len(gl)-len(ll)==dl[i]
        out,ins=[],[]
        extra=[]
        for j in range(1,dl[i]+1):
            x=near(.75); y=3*q+j-x; ins.append((x,y)); extra.append(3*q+j); lu.append(x); ll.append(y)
        A,Bb=[],[]
        def ladder(a,b,lower):
            n=max(3,int(abs(a-b)/(.055*w))+1)
            z=[a]+[near(float(Fr(a,w)+Fr(b-a,w)*Fr(j,n))) for j in range(1,n)]+[b]
            for p,pn in zip(z,z[1:]):
                if lower: x=st.up(p); out.append((x,p)); ins.append((x,pn)); A.append(x+p);Bb.append(x+pn)
                else:
                    y=st.th(p) if p==q else st.down(p)
                    out.append((p,y)); ins.append((pn,y)); A.append(p+y);Bb.append(pn+y)
        for a,b in zip(sorted(lu),sorted(gu)): ladder(a,b,False)
        for a,b in zip(sorted(ll),sorted(gl)): ladder(a,b,True)
        assert sum(A)==sum(Bb)
        # Lemma 7: repair
        pairs=[(a-q,b-q) for a,b in zip(A,Bb)]
        pos=[p for p in pairs if p[1]>=p[0]];neg=[p for p in pairs if p[1]<p[0]]; order=[];s=0
        while pos or neg:
            p=(neg if (s>0 and neg) or not pos else pos).pop(); order.append(p); s+=p[1]-p[0]
        z=[a+rnd.randrange(w//10**7) for a,b in order]
        J=[(a,zz) for (a,b),zz in zip(order,z)]+[(zz,b) for (a,b),zz in zip(order,z)]
        R=len(J); ws=[near(.5,.003) for _ in range(R)]
        be=z0=near(.5,.003)
        for j,(a,h) in enumerate(J):
            for (AA,HH) in ((a,h),(ws[j],ws[j-1])):
                e=exchange(AA,be,HH)
                if e is None: return 'range'
                out+=e[0]; ins+=e[1]; be=e[2]
        assert be==z0
        if os.environ.get('CONTROL')=='sum' and i==1: del out[-6:],ins[-6:]                  # one exchange left out
        if os.environ.get('CONTROL')=='edge' and i==1: x,y=ins[-1]; ins[-1]=(x+1,y-1)      # one edge moved, same sum
        # ---- checks of the stage
        assert all(isbase(*e) for e in out)
        mk={}
        for x,y in out:
            m=mark(x)
            if m in mk: return 'equal marks'
            mk[m]=(x,y)
        # prescribed classes: every other edge of the class of a prescribed mark follows that edge's rule; default for q
        cu=Counter(x for x,y in ins); cu.subtract(x for x,y in out)
        cl=Counter(y for x,y in ins); cl.subtract(y for x,y in out)
        want=Counter([x-sh for x in TT[i]]); want.update(range(-sh,0)); want.update(range(w,W[i]-sh)); want.subtract([x-sh for x in UU[i]]); want[q]+=r[i]+(i==0)
        wl=Counter(UU[i+1]); wl.update(range(w,W[i+1])); wl.subtract(TT[i+1])
        cs=Counter(x+y for x,y in ins); cs.subtract(x+y for x,y in out)
        nz=lambda c:{k:v for k,v in c.items() if v}
        assert nz(cu)==nz(want) and nz(cl)==nz(wl) and nz(cs)=={s:1 for s in extra}
        stages.append((st,sh,mk,set(out),ins)); tot+=len(out)
    # ---- the graph.  nodes (row, true place)
    dn=[];upn=[]
    for st,sh,mk,out,ins in stages:
        a,b={},{}
        for x,y in ins: a.setdefault(x+sh,[]).append(y); b.setdefault(y,[]).append(x+sh)
        dn.append(a);upn.append(b)
    def cls(st,mk,x=None,y=None):     # base edge at x or at y, or None if its class is prescribed for another edge
        if x is None: x=st.ph(y); 
        else: y=st.th(x)
        m=mark(x)
        if m in mk and mk[m]!=(st_def:=(x,y)):
            e=mk[m]
            if e[0]!=x and e[1]!=y and st.th(e[0])==e[1]: return x,y      # class follows the default (q)
            raise AssertionError('path runs into a prescribed class')
        return x,y
    def nb(node):
        i,p=node; res=[]
        if i<M:
            st,sh,mk,out,ins=stages[i]; x=p-sh
            res+=[(i+1,y) for y in dn[i].get(p,[])]
            if 0<=x<w:
                m=mark(x)
                if not(m in mk and mk[m][0]==x):
                    e=cls(st,mk,x=x); res.append((i+1,e[1]))
        if i>0:
            st,sh,mk,out,ins=stages[i-1]
            res+=[(i-1,x) for x in upn[i-1].get(p,[])]
            if 0<=p<w:
                m=tuple((b+2)%3 for b in mark(p))
                if not(m in mk and mk[m][1]==p):
                    e=cls(st,mk,y=p); res.append((i-1,e[0]+sh))
        elif p!=q:
            Pp=lambda x:sum(((x//3**j)%3+1)%3*3**j for j in range(K))
            Pi=lambda x:sum(((x//3**j)%3+2)%3*3**j for j in range(K))
            res.append((0,Pi(w-2-Pp(p))))
        return res
    spn={(x,o[x]):e for x,(e,s) in zip(rs,sp)}
    def comp(s):
        seen={s};todo=[s];deg=0
        while todo:
            n=todo.pop(); z=nb(n); deg+=len(z)
            want=2+spn.get(n,0)-(n[0]==M); assert len(z)==want,('degree',n,len(z),want)
            for y in z:
                if y not in seen: seen.add(y);todo.append(y)
            assert len(seen)<20000
        assert deg==2*(len(seen)-1),'cycle'
        return seen
    for s,e in spn.items():
        c=comp(s); assert sum(n in spn for n in c)==1,'two special nodes'
        assert sum(n[0]==M for n in c)==e+2
    for i in range(1,M):
        for p in UU[i]+TT[i]:
            c=comp((i,p)); assert not any(n in spn for n in c),'special with T or U'
            assert sum(n[0]==M for n in c)==2
    return 'right: %d special nodes, rows %s, M=%d, %d edges changed'%(len(sp),sorted(rs),M,tot)
good=0
for _ in range(count):
    while True:
        n=rnd.randint(1,4); sp=[(rnd.choice((1,1,2,3)),rnd.randrange(2)) for _ in range(n)]
        sp+=[(-1,rnd.randrange(2)) for _ in range(sum(e for e,s in sp)+1)]+[(0,rnd.randrange(2)) for _ in range(rnd.randrange(3))]
        if len(sp)<=7: break
    while True:
        try: x=window(sp)
        except AssertionError as e:
            if not (os.environ.get('NOTURN') or os.environ.get('CONTROL')): raise
            import traceback; e=str(e) or traceback.extract_tb(e.__traceback__)[-1].line[:60]
            x='refused: %s'%e
        if x!='too few cells': break       # more than t/4 rows: draw the rows again
    print(sp,x,flush=True); good+=x.startswith('right')
print('t=%d: %d of %d right'%(t,good,count))
