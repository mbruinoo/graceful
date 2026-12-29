# Referee A2: whole trees at the smallest sizes by sections 3, 4 and 7 of reader B's page, tested from the definition.
# usage: python3 trees.py 4|7 count seed [BREAK]
import sys,random,json,time,collections
from common import *
import common as C
TAB=json.load(open(here+'/tableB.json'))
mode,N,seed=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);BREAK=len(sys.argv)>4
random.seed(seed);st=collections.Counter()
HAND={'0':(0,0),'1':(0,1),'2':(1,0),'3':(1,0)}
class Fail(Exception):pass
def inD(w,p,q):
    S=sides(w);e=(len(w)-1)&1;A,B=S[0],S[e]
    ok=lambda a,b:min(a,b)<=4 and (min(a,b)>0 or max(a,b)>=5)
    return 0<=p<A and 0<=q<B and not(e==0 and p==q) and (ok(p,q) or ok(A-1-p,B-1-q))
def lab(w,p,q):
    assert inD(w,p,q) and is_open(w) and nn(w)>=26,('request not of D',w,p,q,sides(w))
    for s in range(3):
        r=piece(w,p,q)
        if r:return r
        C.short_memo.clear();C.dead.clear()
    raise Fail((w,p,q))
def atplace(w,t):
    "fact 3: first node on place t"
    S=sides(w);e=(len(w)-1)&1;A,B=S[0],S[e];assert min(S)>=9 and 0<=t<A,(w,t,S)
    q=B-1 if t<=4 else (0 if t>=A-5 else 1)
    return lab(w,t,q)
def atdepth(w,c):return atplace(w,sides(w)[0]-1-c)
def rnd(nmin,extra,style):
    "rich word of at least nmin nodes"
    w=''
    if style==1:w='00'
    while nn(w)<nmin+extra:
        if style==2: c=random.choice('3333331') if len(w)%8!=7 else random.choice('02')     # few breaks
        else:c=random.choice('0123')
        if rich(w+c):w+=c
    return w
def goodword(nmin,extra):
    while True:
        w=rnd(nmin,extra,random.choice([0,0,2]))
        if good(w):return w
def arm_tail6(extra):
    while True:
        pre=''.join(random.choice('0123') for _ in range(6))
        if random.random()<0.3:pre='00'+pre[2:]
        if random.random()<0.3:pre='001001'
        w=pre+rnd(26,extra,random.choice([0,2]))
        if '000' not in w and good(w[6:]):return w
def build(Gw,Xw,Yw,e=None):
    "tree G - u - X, Y; e: depth asked of the far end of G (section 7) or None"
    k_start=next(k for k in range(1,7) if Xw[:k] in TAB);P0=Xw[:k_start];c,delta,first=TAB[P0]
    colX=shape(Xw)[0];oX=1*0;
    oX=sum(1 for x in colX if x==1); rY=shape(Yw)[0].count(0)      # o: X nodes of u's colour (global 0); r: Y nodes of colour of its first node
    # whole tree
    col=[0];E=[];start={}
    def hang(name,w):
        sc,se,sp=shape(w);b=len(col);col.extend(1-x for x in sc);E.extend((a+b,d+b) for a,d in se);E.append((0,b+sp[0]));start[name]=(b,len(sc),b+sp[-1])
    hang('G',Gw);hang('X',Xw);hang('Y',Yw)
    bG,nG,_=start['G'];bX,nX,_=start['X'];bY,nY,_=start['Y']
    def cut(k):return nn(Xw[:k])
    def sub(w,pl_shape,base):return {base+i:p for i,p in enumerate(pl_shape)}
    def farG(near_depth):
        if e is None:return atdepth(Gw,near_depth)
        S=sides(Gw);f=(len(Gw)-1)&1
        return lab(Gw,S[0]-1-near_depth,e)       # upper end on place e
    order2 = oX<=rY+c-1
    if order2:
        st['order II, o-r-c=%d'%max(-3,oX-rY-c)]+=1
        U='0'+P0;ucol,UE,usp=shape(U);x=usp[-1];mx=ucol.count(ucol[x])
        pu=solve(ucol,UE,[(usp[0],c),(x,mx-1-delta)],budget=100000,restarts=20);assert pu and is_alpha(ucol,UE,pu)
        rest=Xw[k_start:];t=oX-c
        assert 0<=t<=rY-1
        if BREAK:t=t+1 if t+1<rY else t-1
        G=farG(c);X=atplace(rest,delta);Y=atplace(Yw,t)
        U_nodes=[0]+list(range(bX,bX+cut(k_start)))
        blocks=[(list(range(bG,bG+nG)),G),(U_nodes,pu),(list(range(bX+cut(k_start),bX+nX)),X),(list(range(bY,bY+nY)),Y)]
    else:
        st['order I, o-r-c=%d'%min(3,oX-rY-c)]+=1
        d,p=HAND[Xw[0]];U='0'+Xw[0];ucol,UE,usp=shape(U);x=usp[-1];mx=ucol.count(ucol[x])
        pu=solve(ucol,UE,[(usp[0],d),(x,mx-1)],budget=100000,restarts=20);assert pu and is_alpha(ucol,UE,pu)
        assert ucol.count(0)-1-pu[0]==p
        rest=Xw[1:];place=rY
        if BREAK:place+=1
        G=farG(d);Y=atplace(Yw,p);A=atplace(rest,place)
        U_nodes=[0]+list(range(bX,bX+cut(1)))
        blocks=[(list(range(bG,bG+nG)),G),(U_nodes,pu),(list(range(bY,bY+nY)),Y),(list(range(bX+cut(1),bX+nX)),A)]
    off=[0,0];pl=[None]*len(col)
    for nodes_,places in blocks:
        assert len(nodes_)==len(places)
        for v,p_ in zip(nodes_,places):pl[v]=p_+off[col[v]]
        for v in nodes_:off[col[v]]+=1
    assert None not in pl
    far=start['G'][2]
    if e is not None:
        # G is lowest: far end keeps place e; turn inside out so that it is at depth e
        size=[col.count(0),col.count(1)];pl=[size[col[v]]-1-pl[v] for v in range(len(col))]
        if size[col[far]]-1-pl[far]!=e:return col,E,pl,False
    return col,E,pl,True
done=bad=gave=0;t0=time.time();mn=10**9;mx=0
for it in range(N):
    try:
        if mode==4:
            Gw=goodword(26,random.choice([0,0,0,5]));Yw=goodword(26,random.choice([0,0,0,8]));Xw=arm_tail6(random.choice([0,0,2,6,10]));e=None
            if it%3==0: # aim at the boundary o(X) - r(Y) near c
                for _ in range(400):
                    Yw2=goodword(26,random.randrange(0,14));k=next(k for k in range(1,7) if Xw[:k] in TAB)
                    if abs(shape(Xw)[0].count(1)-shape(Yw2)[0].count(0)-TAB[Xw[:k]][0])<=1:Yw=Yw2;break
        else:
            Gw=rnd(75,random.choice([0,0,3]),random.choice([0,2]));Xw=rnd(75,random.choice([0,0,0,2]),random.choice([0,1,2,2]));Yw=rnd(75,random.choice([0,0,0,10]),random.choice([0,2]));e=random.randrange(5)
            if it%2==0:
                for _ in range(300):
                    Yw2=rnd(75,random.randrange(0,20),random.choice([0,2]));k=next(k for k in range(1,7) if Xw[:k] in TAB)
                    if abs(shape(Xw)[0].count(1)-shape(Yw2)[0].count(0)-TAB[Xw[:k]][0])<=1:Yw=Yw2;break
            assert len(Xw)>=20 and all(rich(w) and nn(w)>=75 for w in (Gw,Xw,Yw))
        col,E,pl,endok=build(Gw,Xw,Yw,e)
        ok=is_alpha(col,E,pl) and endok
        if ok:done+=1;mn=min(mn,len(col));mx=max(mx,len(col));st['X starts 00']+=Xw.startswith('00')
        else:
            bad+=1
            if not BREAK:print('BAD',Gw,Xw,Yw,e,flush=True)
    except Fail as f:
        gave+=1;print('gave up on piece',f.args[0],flush=True)
    except AssertionError as a:
        if not BREAK:raise
        st["stopped by an assertion before the tester"]+=1
        bad+=1
    if it%20==19:print(it+1,'right',done,'wrong',bad,'gave up',gave,round(time.time()-t0),flush=True)
print('mode',mode,'right',done,'wrong',bad,'gave up',gave,'nodes',mn,mx,dict(st))
