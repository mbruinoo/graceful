import random, sys, time, collections
from common import *
from pieces import Stuck
from build import *
def rword(n,wts=(1,1,1,1),exact=False):
    for attempt in range(10**9):
        if attempt>60: exact=False
        w=[];s=0
        while s<n:
            a=random.choices(range(4),wts)[0]
            if a==0 and w[-2:]==[0,0]: continue
            w.append(a); s+=NODES[a]
        if not exact or s==n: return w
W=[(1,1,1,1),(1,1,1,1),(3,1,1,1),(1,1,1,4),(1,3,3,1),(3,0,3,1),(0,1,0,1),(4,1,4,0.2)]
def rw(): return random.choice(W)
def mword(n,exact=False,wts=None):
    while True:
        w=rword(n,wts or rw(),exact)
        if mixed(w): return w
def lword(n,wts=None):
    for _ in range(2000):
        w=rword(n,wts or rw())
        if long_cuts(w): return w
    return lword(n,(1,1,1,1))
def S_(n,end=None): return Stretch(mword(n),end or random.choice(['first','last']))
def tree_G(depth,big):
    """a member made by S (rooted last) and G"""
    if depth==0: return Stretch(mword(random.randint(26,big)),'last')
    B=tree_G(depth-1 if random.random()<.7 else 0,big)
    T=tree_G(random.randrange(depth),big) if random.random()<.5 else Stretch(mword(random.randint(26,big)),'last')
    need=max(44,len(B.nodes)+18)
    Z=mword(need+random.choice([0,0,1,2,random.randrange(40)]),exact=random.random()<.4)
    return Graft(T,B,Z)

def test_S(k):
    for _ in range(k):
        n=random.choice([26,27,28,random.randint(26,80),random.randint(200,900)])
        T=S_(n)
        qs=range(T.c[0]) if n<40 else [0,4,5,T.c[0]-1,T.c[0]-5,T.c[0]-6,random.randrange(T.c[0])]
        for q in qs: T.lab_place(q); stat['S labellings']+=1
def test_G(k,depth,big,label):
    for _ in range(k):
        T=tree_G(depth,big)
        if not isinstance(T,Graft): continue
        for e in ([0,1,2,3,4] if len(T.nodes)<300 else random.sample(range(5),2)):
            T.lab_depth(e); col=colouring(T.nodes,T.edges,T.root)
            stat[label+' labellings']+=1; stat[f'G m={T.used_m}']+=1
        stat[label+' trees']+=1; span(label,len(T.nodes))
def span(k,n):
    a,b=rng.get(k,(n,n)); rng[k]=(min(a,n),max(b,n))
def arm(lo,hi,wts=None): return LongArm(lword(random.randint(lo,hi),wts))
def gadget(lo=26,hi=60):
    r=random.random()
    if r<.7: return S_(random.randint(lo,hi),'last')
    return tree_G(1,40)
def run_final(G,X,Y,label):
    nodes,edges,res,kind,_=final(G,X,Y)
    stat[label+' trees']+=1; stat['F order '+kind]+=1; span(label,len(nodes))
def test_F(k,lo,hi):
    for _ in range(k):
        G=gadget()
        if random.random()<.5: run_final(G,arm(lo,hi),arm(lo,hi),'F')
        else: run_final(G,arm(lo,random.choice([lo+10,hi,4*hi])),arm(lo,random.choice([lo+10,hi,4*hi])),'F unlike')
def test_F_edge(k):
    """o(X) = r(Y)+3 and r(Y)+4 exactly"""
    got=0
    while got<k:
        X=arm(70,160); col=X.col; ox=sum(1 for v in X.nodes if X.col[v]!=X.col[X.root])
        want=ox-random.choice([3,4])
        for t in range(400):
            w=lword(max(60,int(want*random.uniform(1.4,2.6))))
            n,e,sp=build_stretch(w,0); c=counts(n,colouring(n,e,0))
            if c[0]==want: break
        else: continue
        run_final(gadget(),X,LongArm(w),'F boundary'); got+=1
def mk_H(height,lo):
    """a member of rule H; X, Y arms or members of rule H"""
    for attempt in range(60):
        def part(h,headed):
            if h==0 or random.random()<.35:
                if headed: return arm(57,130,random.choice(W[:5]))
                return random.choice([S_(random.randint(26,140),random.choice(['first','last'])), S_(random.randint(26,70),'last')])
            return mk_H(h,True if headed else False)
        X=part(height-1,True); Y=part(height-1,False)
        if lo:                                    # need a top stretch long from the root
            for _ in range(200):
                R=lword(random.randint(60,200),random.choice(W[:5]))[::-1]
                if long_cuts(R[::-1]): break
        else:
            R=mword(random.choice([32,33,random.randint(32,90)]),exact=random.random()<.5)
        try: return Hung(R,X,Y)
        except AssertionError as ex:
            if str(ex)!='condition': raise
            stat['H refused']+=1
    return mk_H(1,lo)
def test_H(k,height):
    for _ in range(k):
        T=mk_H(height,False)
        qs=range(T.K+1) if (len(T.nodes)<220 and random.random()<.3) else {0,1,T.K,T.K-1,random.randrange(T.K+1)}
        for q in qs:
            if random.random()<.5: T.lab_place(q)
            else:
                lab=T.lab_depth(q); check_alpha(T.nodes,T.edges,lab); assert lab[T.root]==T.c[0]-1-q
            stat['H labellings']+=1
        stat['H trees']+=1; span('H',len(T.nodes))
        if isinstance(T.X,Hung): stat['H with composite X']+=1
        if isinstance(T.Y,Hung): stat['H with composite Y']+=1
def graceful_tree(n):
    """random tree on 0..n-1 whose labels are graceful: one edge of each length"""
    while True:
        E=[(a,a+d) for d in range(1,n) for a in [random.randrange(n-d)]]
        p=list(range(n))
        def f(x):
            while p[x]!=x: p[x]=p[p[x]]; x=p[x]
            return x
        ok=True
        for a,b in E:
            if f(a)==f(b): ok=False;break
            p[f(a)]=f(b)
        if ok: return E
def test_hung(k):
    for _ in range(k):
        T=random.choice([S_(random.randint(26,80)),tree_G(1,45),mk_H(1,False)])
        lab=T.lab_depth(0); col=T.col; n=len(T.nodes); tc=col[T.root]
        L=T.c[1-tc]; h=random.randint(1,12); HE=graceful_tree(h)
        num={v:(lab[v] if col[v]!=tc else n-1-lab[v]+h) for v in T.nodes}
        for i in range(h): num[('H',i)]=L+i
        edges=T.edges+[(('H',a),('H',b)) for a,b in HE]+[(T.root,('H',0))]
        assert sorted(num.values())==list(range(n+h))
        assert sorted(abs(num[a]-num[b]) for a,b in edges)==list(range(1,n+h))
        stat['graceful hung on']+=1
def test_join(k):
    for _ in range(k):
        ms=[random.choice([S_(random.randint(26,90)),tree_G(1,45),mk_H(1,False)]) for _ in range(2)]
        nodes=ms[0].nodes+ms[1].nodes; col=colouring(nodes,ms[0].edges+ms[1].edges+[(ms[0].root,ms[1].root)],ms[0].root)
        lab=assemble([(ms[0].nodes,ms[0].lab_depth(0)),(ms[1].nodes,ms[1].lab_place(0))],col)   # place of upper = depth of lower
        check_alpha(nodes,ms[0].edges+ms[1].edges+[(ms[0].root,ms[1].root)],lab); stat['two joined']+=1

stat=collections.Counter(); rng={}
part,seed=sys.argv[1],int(sys.argv[2]); random.seed(seed)
t=time.time(); stuck=0
jobs={'S':[(test_S,(1,))]*60,
 'G':[(test_G,(1,1,34,'G limit'))]*60+[(test_G,(1,2,60,'G nest'))]*40+[(test_G,(1,4,120,'G deep'))]*25,
 'F':[(test_F,(1,57,200))]*80+[(test_F_edge,(1,))]*40+[(test_F,(1,300,900))]*10,
 'H':[(test_H,(1,1))]*60+[(test_H,(1,2))]*30+[(test_H,(1,4))]*15,
 'C':[(test_hung,(1,))]*60+[(test_join,(1,))]*60}[part]
LIMIT=float(sys.argv[3])
for f,a in jobs:
    if time.time()-t>LIMIT: break
    try: f(*a)
    except Stuck as ex: stuck+=1; print("stuck",ex,flush=True)
print(part,seed,'piece search gave up:',stuck,dict(stat),rng,f'{time.time()-t:.0f}s')
