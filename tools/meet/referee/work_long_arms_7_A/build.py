# Referee A, LONG_ARMS_7: own builder of the lemma's construction, pushed to its bound on E and Delta.
# usage: python3 build.py MODE n_runs seed   MODE = inner | ends | A
import sys, random, subprocess, math
import cert
import os
ORACLE=os.environ.get('ORACLE','./oracle')
proc=subprocess.Popen('ulimit -s unlimited; exec '+ORACLE,shell=True,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
def oracle(w,p,q):
    proc.stdin.write('%s %d %d\n'%(w,p,q));proc.stdin.flush();r=proc.stdout.readline()
    assert r and not r.startswith('FAIL'),('oracle failed',len(w),p,q,w[:80])
    return [int(x) for x in r.split()]
SZ={'0':1,'1':2,'2':3,'3':4}; SG={'0':1,'1':0,'2':1,'3':2}   # nodes; (spine side) minus (other side)
def sides(w):
    n=sum(SZ[c] for c in w); d=sum(SG[c]*(-1 if i&1 else 1) for i,c in enumerate(w)); return [(n+d)//2,(n-d)//2]
def mixed(w):
    m=w[5:-4]; 
    return '000' not in w and bool(m) and not set(m)<=set('13') and m!=('02'*len(m))[:len(m)] and m!=('20'*len(m))[:len(m)]
def word(nodes,diff,rng,style):
    """a word of about `nodes` nodes whose colour difference (read from the first letter) ends near diff"""
    w=[];n=0;d=0;i=0
    while n<nodes:
        goal=diff*min(1,(n+40)/(0.9*nodes)); s=-1 if i&1 else 1; left=nodes-n
        if i%23==7: c='2'
        else:
            e=(goal-d)*s
            if e>=2: c='3'
            elif e>=1: c=rng.choice('03' if style else '23')
            elif e<=-1: c='1'
            else: c=rng.choice('11130' if style else '1123')
        if c=='0' and w[-2:]==['0','0']: c='1'
        if SZ[c]>left: c='0123'[left-1]
        if c=='0' and w[-2:]==['0','0']: break
        w.append(c);n+=SZ[c];d+=SG[c]*s;i+=1
    return ''.join(w)
def nodes_of(w): return sum(SZ[c] for c in w)
class Bad(Exception): pass
def build(T,share,tau,L,delta,Efrac,rng,t_choice='near'):
    r=cert.solve(T,share,tau)
    if r is None: raise Bad('no rough')
    mu,lam,pts=r
    order=T['order'];K=len(order);pins=T['pins']
    far=('s0',) if order[0]=='s0' else ()
    def Aend(b): return 1 if (order[0]=='s0' and b in ('s0','s2')) else 0      # end index of the end nearer u
    blocks=[b for b in order if b!='u']
    E=int(Efrac*max(0,(L*mu-20-4*K*delta)/2)); each=max(0,(E-1)//len(blocks))
    words={}
    for b in blocks:
        sign=rng.choice((-1,1)); goal=round(L*lam[b])+rng.choice((-1,0,1))*max(0,delta-3)
        words[b]=word(goal,sign*each,rng,rng.random()<.5)
        assert mixed(words[b]),b
    # colours: u is 0
    col={}
    for g,bl in T['groups'].items():
        chain=sorted(bl,key=lambda b:0 if (b in ('s1','a1','b1','a','b','s2') and not (order[0]!='s0' and b=='s2')) or len(bl)==1 else 1)
        c=1
        for b in chain:
            col[b]=c; c=c^((len(words[b])-1)&1)^1
    cnt={}
    for b in blocks:
        x=sides(words[b]); cnt[b]=[x[0],x[1]] if col[b]==0 else [x[1],x[0]]
    cnt['u']=[1,0]
    real_E=sum(abs(cnt[b][0]-cnt[b][1]) for b in order)
    n=sum(sum(cnt[b]) for b in order); Lr=n-1
    D=max(1,max(abs(sum(cnt[b])-Lr*lam[b]) for b in blocks))
    ok_bound = Lr*mu >= 4*K*D+2*real_E+20
    if not ok_bound: raise Bad('bound %.1f < %.1f'%(Lr*mu,4*K*D+2*real_E+20))
    S={};acc=[0,0]
    for b in order: S[b]=tuple(acc); acc=[acc[0]+cnt[b][0],acc[1]+cnt[b][1]]
    def ecol(b,end):
        if b=='u': return 0
        return col[b] if end==Aend(b) else col[b]^((len(words[b])-1)&1)
    place={}   # (block,end)->local place
    def size(b,end): return cnt[b][ecol(b,end)]
    pos={b:i for i,b in enumerate(order)}
    def pinned(b,end): return b=='u' or pins[b][0]==end
    def pinval(b,end,d): return d if not pins[b][1] else size(b,end)-1-d
    used=set()
    for e,pt in enumerate(pts):
        (x,xe,px),(y,ye,py)=pt
        used|={(x,xe),(y,ye)}
        k=T['lev'][e]; M=sum(sum(cnt[b]) for b in order[:k+1]); cx,cy=ecol(x,xe),ecol(y,ye); assert cx!=cy
        need=M-1-S[x][cx]-S[y][cy]     # local place x + local place y
        px_,py_=pinned(x,xe),pinned(y,ye)
        if px_ and py_:
            if x=='u': p,q=0,need
            elif y=='u': p,q=need,0
            else:
                p=q=None
                for d in (1,2):
                    a=pinval(x,xe,d); b_=need-a
                    for d2 in (1,2):
                        if pinval(y,ye,d2)==b_: p,q=a,b_
                if p is None: raise AssertionError(('pinned-pinned unsolvable',need))
            for (b,end,v) in ((x,xe,p),(y,ye,q)):
                if b!='u': assert v in (pinval(b,end,0),pinval(b,end,1),pinval(b,end,2)),('pinned far',b,v,size(b,end))
                else: assert v==0
        elif px_ or py_:
            if px_: p=0 if x=='u' else pinval(x,xe,1); q=need-p; fb,fe,fv=y,ye,q
            else: q=0 if y=='u' else pinval(y,ye,1); p=need-q; fb,fe,fv=x,xe,p
            assert 5<=fv<=size(fb,fe)-6,('free out',fv,size(fb,fe))
        else:
            p=round((L*0+Lr*px-sum(S[x])-1)/2); q=need-p
            assert 5<=p<=size(x,xe)-6 and 5<=q<=size(y,ye)-6,('free-free out',p,q)
        place[(x,xe)]=p; place[(y,ye)]=q
    # unused ends
    asked=None
    tipb,tipe=('s0',0) if order[0]=='s0' else ('s2',1)
    assert (tipb,tipe) not in used
    c=ecol(tipb,tipe)
    if order[0]=='s0':
        hi=size(tipb,tipe)-6
        t=dict(low=0,high=hi,rand=rng.randrange(hi+1),near=hi)[t_choice]
    else:
        v=(Lr*tau-1)/2
        ts=[x for x in range(int(v)-2,int(v)+3) if abs(2*x+1-Lr*tau)<=1]; t=rng.choice(ts)
    place[(tipb,tipe)]=t-S[tipb][c]; asked=(tipb,tipe,t,c)
    assert 0<=place[(tipb,tipe)]<size(tipb,tipe),'tip outside'
    for b in blocks:
        for end in (0,1):
            if (b,end) not in place:
                place[(b,end)]=pinval(b,end,1) if pins[b][0]==end else size(b,end)//2
    # label pieces, assemble the tree, test from the definition
    colour=[0];label=[S['u'][0]];edges=[];node={}
    for b in order:
        if b=='u': continue
        w=words[b]; a=Aend(b); p=place[(b,a)]; q=place[(b,1-a)]
        loc=oracle(w,p,q)
        base=len(colour); i=0; prev=None; sp=[]
        side=col[b]
        for ch in w:
            v=base+i; colour.append(side); label.append(loc[i]+S[b][side]); i+=1
            if prev is not None: edges.append((prev,v))
            prev=v; sp.append(v); l=int(ch)
            if l:
                m=base+i; colour.append(side^1); label.append(loc[i]+S[b][side^1]); i+=1; edges.append((v,m))
                for _ in range(l-1):
                    colour.append(side); label.append(loc[i]+S[b][side]); edges.append((m,base+i)); i+=1
            side^=1
        assert i==len(loc)
        node[(b,a)]=sp[0]; node[(b,1-a)]=sp[-1]
    node[('u',0)]=0
    for x,y in T['edges']: edges.append((node[x],node[y]))
    check(colour,label,edges)
    tb,te,t,c=asked; v=node[(tb,te)]; assert label[v]==t and colour[v]==c and len([1 for e in edges if v in e])<=2
    return n,real_E,D,mu
def check(colour,label,edges):
    n=len(colour); assert len(edges)==n-1
    par=list(range(n))
    def f(x):
        while par[x]!=x: par[x]=par[par[x]];x=par[x]
        return x
    for a,b in edges:
        assert colour[a]!=colour[b]; x,y=f(a),f(b); assert x!=y; par[x]=y
    n0=colour.count(0)
    # graceful alpha labelling: colour 0 gets its place, colour 1 gets n-1-place
    lab=[label[v] if colour[v]==0 else n-1-label[v] for v in range(n)]
    assert sorted(lab)==list(range(n)),'labels not 0..n-1'
    assert sorted(abs(lab[a]-lab[b]) for a,b in edges)==list(range(1,n)),'differences repeat'
    assert max(lab[v] for v in range(n) if colour[v]==0)<min(lab[v] for v in range(n) if colour[v]==1)
if __name__=='__main__':
    mode,runs,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); rng=random.Random(seed)
    inner,ends=cert.load(); good=0;skip=0;stats=[];fails=[]
    L_=ends if mode=='ends' else inner
    while good+len(fails)<runs:
        cell,T=rng.choice(L_)
        w=[rng.random() for _ in cell]
        if rng.random()<.4: w=[x**8 for x in w]        # near a corner
        p=[sum(wi*v[j] for wi,v in zip(w,cell))/sum(w) for j in range(len(cell[0]))]
        share=cert.sh(p[0],p[1]); tau=None if mode=='ends' else p[2]
        r=cert.solve(T,share,tau)
        if r is None or r[0]<0.004: skip+=1;continue
        mu=r[0]; K=len(T['order'])
        delta=rng.choice((3,3,8,20))
        need=(20+4*K*delta)/mu
        L=int(need*rng.choice((1.3,2,4)))+200
        if L<30/min(v for b,v in r[1].items() if b!='u'): L=int(30/min(v for b,v in r[1].items() if b!='u'))+200
        if L>60000: skip+=1;continue
        try:
            res=build(T,share,tau,L,delta,rng.choice((1.0,1.0,0.6)),rng,rng.choice(('low','high','rand')));good+=1;stats.append(res)
        except Bad: skip+=1
        except AssertionError as ex:
            fails.append((T['id'],share,tau,L,delta,ex.args)); print('FAIL',fails[-1],flush=True)
    ns=[s[0] for s in stats]
    print(mode,'built and checked: %d, failed %d, skipped %d; n %d..%d; E up to %d; max 2E/(L mu) %.2f; Delta up to %.0f'%(good,len(fails),skip,min(ns),max(ns),max(s[1] for s in stats),max(2*s[1]/((s[0]-1)*s[3]) for s in stats),max(s[2] for s in stats)))
