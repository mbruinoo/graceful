"""The lead (referee A of page two), checked by reader B: a start of 1 to 6 letters instead of the long start.
(1) table: every 000-free word of 6 letters has a prefix s with a labelling of U = u + s, u on a place c in {1,4}
    (c >= 1 + the colour-0 nodes of the first letter), last spine node at depth <= 7.
(2) whole trees built by the rule and tested from the definition."""
exec(open(__file__.replace('lead.py','run_tests.py')).read().split("stat=collections.Counter(); rng={}")[0])
import itertools
from pieces import stretch_lab, Stuck
def small(word,c,d,tries):
    nodes,edges,sp=build_stretch([0]+word,0); col=colouring(nodes,edges,0); cn=counts(nodes,col)
    x=sp[-1]; px=cn[col[x]]-1-d
    if not (c<cn[0] and 0<=px): return None
    lab=search(nodes,edges,col,{0:c,x:px},tries)
    if lab: check_alpha(nodes,edges,lab); assert lab[0]==c and lab[x]==px
    return lab
TABLE={}
def entry(w6):
    other1={0:0,1:1,2:1,3:1}[w6[0]]
    for tries in (1,8):
        for k in range(1,7):
            key=tuple(w6[:k])
            if key in TABLE: return TABLE[key][0],k
        for k in range(1,7):
            for c in (4,1):
                if c<1+other1: continue
                for d in range(8):
                    lab=small(list(w6[:k]),c,d,tries)
                    if lab: TABLE[tuple(w6[:k])]=((c,d,lab),k); return (c,d,lab),k
    return None
t=time.time(); words=[list(w) for w in itertools.product(range(4),repeat=6) if no000(list(w))]
missing=[w for w in words if entry(w) is None]
print('words',len(words),'without an entry',len(missing),missing[:5],'prefixes used',len(TABLE),
      'largest depth',max(v[0][1] for v in TABLE.values()),f'{time.time()-t:.0f}s',flush=True)
stat=collections.Counter(); random.seed(5); t=time.time()
def xword():
    while True:
        head=random.choice([rword(random.randint(6,20),rw()),[0,0,1,0,0,1],[1,1,1,1,1,1],[1,1,1,2,1,1],[3,3,3,3,3,3],[0,0,2,0,0,2]])
        w=head+rword(random.choice([26,30,40,60,60,300]),rw())
        if no000(w) and len(w)>=8 and mixed(w[6:]) and size(w[6:])>=26: return w
while stat['trees']<600 and time.time()-t<250:
    try:
        Gm=Stretch(mword(26,exact=True),'last')
        X=xword(); Yw=mword(random.choice([26,30,40,60,300]))
        XS=Stretch(X,'first'); Y=Stretch(Yw,'first')
        nodes=Gm.nodes+XS.nodes+Y.nodes; u=fresh(1); nodes=nodes+[u]
        edges=Gm.edges+XS.edges+Y.edges+[(u,Gm.root),(u,XS.root),(u,Y.root)]
        col=colouring(nodes,edges,u)
        ox=sum(1 for v in XS.nodes if col[v]==0); ry=sum(1 for v in Y.nodes if col[v]==1)
        (c,d,lu),k=entry(X[:6])
        if ox<=ry+c-1:
            sk=size(X[:k]); start=XS.nodes[:sk]; Un=[u]+start
            un,_,_=build_stretch([0]+X[:k],0)
            lU={Un[i]:lu[i] for i in un}
            Xp=Stretch(X[k:],'first'); base=XS.nodes[sk]
            lx=stretch_lab(X[k:],d,5 if d<=4 else 4); lx={base+i:p for i,p in lx.items()}
            assert 0<=ox-c<=ry-1
            res=assemble([(Gm.nodes,Gm.lab_depth(c)),(Un,lU),(XS.nodes[sk:],lx),(Y.nodes,Y.lab_place(ox-c))],col)
            stat[f'order II c={c}']+=1
        else:
            assert ox>=ry+c
            nd,ed,sp,lab=hand_U(X[:1]); skip=size(X[:1])
            ren=dict(zip(nd,[u]+XS.nodes[:skip]))
            Ub=([ren[v] for v in nd],[(ren[a],ren[b]) for a,b in ed],[ren[v] for v in sp],{ren[v]:p for v,p in lab.items()})
            cU=colouring(Ub[0],Ub[1],u); c1=counts(Ub[0],cU); dd=Ub[3][u]; p=c1[0]-1-dd
            An=XS.nodes[skip:]; cA=counts(An,col)
            da=cA[col[XS.sp[1]]]-1-ry; assert da>=0, ('order I does not reach',ox,ry,X[:1])
            e=5 if da<=4 else 1
            res=order_I(u,Gm,dd,Ub,p,Y,(An,None,XS.sp[1:]),X[1:],0,e,col)
            stat['order I']+=1
        check_alpha(nodes,edges,res); stat['trees']+=1
        if not long_cuts(X): stat['X not long']+=1
        if X[:2]==[0,0]: stat['X begins 0 0']+=1
        span('nodes',len(nodes)) if False else None
    except Stuck as ex: stat['piece search gave up']+=1; print('stuck',ex,flush=True)
print('lead trees',dict(stat),f'{time.time()-t:.0f}s')
