#!/usr/bin/env python3
"""Referee A: whole trees with a tip on every end stretch, from GUESTS.md 'Third part', tested from the definition.
   python3 tips.py H SEED [control]   control: flipG | offbyone.   Env ORACLE = piece labeller (only proposes)."""
import sys, os, random, subprocess
OWN,OTH=(1,1,2,3),(0,1,1,1)
def size(w): return sum(c+1 for c in w)
def word(n,rng,e=1):
    w,diff,tot=[],0,0
    while tot<n:
        cand=[]
        for c in range(4):
            d=diff+(1 if len(w)%2==0 else -1)*(OWN[c]-OTH[c]); t=w[-14:]+[c]
            if abs(d)>e or t[-3:]==[0,0,0]: continue
            if len(t)==15 and (set(t)<={1,3} or (set(t)=={0,2} and all(a!=b for a,b in zip(t,t[1:])))): continue
            cand.append((c,d))
        if not cand:
            for _ in range(min(3,len(w))):
                c=w.pop(); diff-=(1 if len(w)%2==0 else -1)*(OWN[c]-OTH[c]); tot-=c+1
            continue
        c,diff=rng.choice(cand); w.append(c); tot+=c+1
    return w
def graph(w):
    n,es,spine=0,[],[]
    for c in w:
        v=n;n+=1
        if spine: es.append((spine[-1],v))
        spine.append(v)
        if c:
            x=n;n+=1;es.append((v,x))
            for _ in range(c-1): es.append((x,n));n+=1
    return n,es,spine[0],spine[-1]
PROC=None
def oracle(w,p,q):
    global PROC
    if PROC is None: PROC=subprocess.Popen([os.environ['ORACLE']],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    PROC.stdin.write(f"{''.join(map(str,w))} {p} {q}\n");PROC.stdin.flush()
    r=PROC.stdout.readline().split()
    return None if r[0]=='FAIL' else [int(x) for x in r]
def colours(n,es):
    adj=[[] for _ in range(n)]
    for a,b in es: adj[a].append(b);adj[b].append(a)
    col=[None]*n;col[0]=0;st=[0]
    while st:
        v=st.pop()
        for y in adj[v]:
            if col[y] is None: col[y]=1-col[v];st.append(y)
    assert None not in col and len(es)==n-1
    return col
# ---- tips: (n, edges, joining node, places per colour with the joining node on place pi<=4, label)
def tip(kind,g,rng):
    if kind=='starC':                      # star joined at its centre: pi=0, colour difference g-2
        return g,[(0,i) for i in range(1,g)],0,[0]+list(range(g-1)),kind
    if kind=='starL':                      # star joined at a leaf on place pi
        pi=min(4,g-2); f=[0]+list(range(g-1)); return g,[(0,i) for i in range(1,g)],1+pi,f,kind
    if kind=='one': return 1,[],0,[0],kind
    while True:                            # lobster stretch, first spine node on place 4
        w=word(g,rng); n,es,a,b=graph(w); f=oracle(w,4,1) or oracle(w,4,2)
        if f: return n,es,a,f,'word'
class B:
    def __init__(s,lam,word=None,key=None,idx=0,G=None): s.lam,s.word,s.key,s.idx,s.G=lam,word,key,idx,G
class End:
    """end stretch F (word) with tip G"""
    def __init__(s,f,g,kind,rng): s.word=word(f,rng);s.f=size(s.word);s.G=tip(kind,g,rng);s.g=s.G[0];s.n=s.f+s.g
class Jn:
    def __init__(s,w,P,F,rng): s.word=word(w,rng);s.w=size(s.word);s.kids=(P,F);s.n=s.w+P.n+F.n
USED={}
# an edge: [(blk,endname,kind), (blk,endname,kind), low block of its boundary]; kind pin0|pin1|free
def E(a,b,low): return [a,b,low]
def endtop(X,t,m,rng):
    f,g,s=X.f,X.g,X.n
    opts=[]
    if t==s: opts.append('top')
    if m<=t and 2*t<=f-m: opts.append('I')
    if 2*m<=t<=f-3*m: opts.append('II')
    if g+3*m<=t<=g+f-2*m: opts.append('III')
    if m<=s-t<=2*m and g<=f-6*m: opts.append('IV')
    if os.environ.get('AR') and os.environ['AR'] in opts: opts=[os.environ['AR']]
    if not opts: return None
    k=rng.choice(opts);USED[k]=USED.get(k,0)+1
    G=B(g,G=X.G,key=X)
    def P(lam,i): return B(lam,X.word,X,i)
    if k=='top':
        p=P(f,0); return [G,p],[E((p,'last','pin0'),(G,'g','pin1'),G)],(p,'first')
    if k=='I':
        p0,p1=P(t,0),P(f-t,1)
        return [p0,p1,G],[E((p0,'last','pin0'),(p1,'first','free'),p0),E((p1,'last','pin1'),(G,'g','pin0'),p1)],(p0,'first')
    if k=='II':
        p0,p1,p2=P(t,0),P(m,1),P(f-t-m,2)
        return [p0,p1,p2,G],[E((p0,'last','free'),(p1,'first','pin1'),p0),E((p1,'last','pin0'),(p2,'first','free'),p1),
                             E((p2,'last','pin1'),(G,'g','pin0'),p2)],(p0,'first')
    if k=='III':
        c=t-g-m; p0,p2,p1=P(m,0),P(c,2),P(f-m-c,1)
        return [G,p2,p0,p1],[E((G,'g','pin1'),(p2,'last','pin0'),G),E((p1,'last','pin0'),(p2,'first','free'),p2),
                             E((p0,'last','pin0'),(p1,'first','free'),p0)],(p0,'first')
    r=s-t; a=max(g+m,r+m); p2,p0,p1=P(f-r-a,2),P(a,0),P(r,1)
    return [p2,G,p0,p1],[E((p2,'last','pin1'),(G,'g','pin0'),p2),E((p1,'last','pin0'),(p2,'first','free'),G),
                         E((p0,'last','free'),(p1,'first','pin1'),p0)],(p0,'first')
def endfree(X,x,m,rng):
    f,g=X.f,X.g;G=B(g,G=X.G,key=X);p=B(f,X.word,X,0);opts=[]
    if m<=x<=f-m: opts.append('above')
    if g+m<=x<=g+f-m: opts.append('below')
    if not opts: return None
    k=rng.choice(opts);USED[k]=USED.get(k,0)+1
    if k=='above': return [p,G],[E((p,'last','pin1'),(G,'g','pin0'),p)],(p,'first')
    return [G,p],[E((G,'g','pin1'),(p,'last','pin0'),G)],(p,'first')
def top(X,t,m,rng):
    if isinstance(X,End): return endtop(X,t,m,rng)
    w=X.w;rows=[(P,F,ab) for P,F in (X.kids,X.kids[::-1]) for ab in (True,False)];rng.shuffle(rows)
    for P,F,above in rows:
        tt=t-w if above else t-F.n-w; x=P.n+w-tt if above else F.n-tt
        if not(0<=tt<=P.n and 0<=x<=F.n): continue
        p=top(P,tt,m+w,rng)
        if p is None: continue
        fr=free(F,x,m+w,rng)
        if fr is None: continue
        po,pe,(A,an)=p; fo,fe,(Fb,fn)=fr
        u,R=B(0),B(w,X.word,X,0); i=po.index(A)
        order=po[:i+1]+[u,R]+po[i+1:]
        edges=[[a,b,(R if low is A else low)] for a,b,low in pe]+fe
        edges+=[E((A,an,'pin1'),(u,'j','pin0'),A),E((u,'j','pin0'),(R,'first','pin0'),u)]
        low=order[-1] if above else fo[-1]
        edges.append(E((u,'j','pin0'),(Fb,fn,'free'),low))
        return (order+fo if above else fo+order),edges,(R,'last')
    return None
def free(X,x,m,rng):
    if isinstance(X,End): return endfree(X,x,m,rng)
    w=X.w;r=top(X,x+w//2,m,rng)          # root on top, then moved to the middle of its block
    return r
def positions(order):
    q,x={},0
    for b in order: q[b]=x;x+=b.lam
    return q
def check_rough(order,edges,m,rootb):
    q=positions(order);idx={b:i for i,b in enumerate(order)};pt={};kinds={}
    assert len(edges)==len(order)-1 and len({e[2] for e in edges})==len(edges),'one edge per boundary'
    for a,b,low in edges:
        k=idx[low];assert (idx[a[0]]<=k)!=(idx[b[0]]<=k),'edge does not cross'
        bd=q[low]+low.lam
        for me,oth in ((a,b),(b,a)):
            blk,nm,kind=me
            if kind=='free':
                assert oth[2]!='free'
                pos=2*bd-(q[oth[0]]+(oth[0].lam if oth[2]=='pin1' else 0))
                assert q[blk]+m<=pos<=q[blk]+blk.lam-m,('(d)',pos-q[blk],blk.lam,m)
            if blk.word is not None: kinds.setdefault(blk,{})[nm]=kind
        if 'free' not in (a[2],b[2]):
            assert abs(idx[a[0]]-idx[b[0]])==1,'(b) neighbours'
            pa=q[a[0]]+(a[0].lam if a[2]=='pin1' else 0);pb=q[b[0]]+(b[0].lam if b[2]=='pin1' else 0)
            assert pa==bd==pb,'halfway'
    for b,d in kinds.items():
        v=sorted(d.values());assert v.count('free')<=1 and v not in(['pin0','pin0'],['pin1','pin1']),'(c)'
        assert b.lam>=m or b.G,'piece length'
def realise(order,edges,control,rng):
    q=positions(order)
    # words: cut every stretch at the letter boundaries nearest the rough cuts
    byk={}
    for b in order:
        if b.word is not None: byk.setdefault(b.key,[]).append(b)
    words={}
    for key,bs in byk.items():
        bs.sort(key=lambda b:b.idx);w=bs[0].word;pref=[0]
        for c in w: pref.append(pref[-1]+c+1)
        cuts=[0];acc=0
        for b in bs[:-1]:
            acc+=b.lam;cuts.append(min(range(len(pref)),key=lambda i:abs(pref[i]-acc)))
        cuts.append(len(w))
        for k,b in enumerate(bs): words[b]=w[cuts[k]:cuts[k+1]]
    N,tedges,nodes,end=0,[],{},{}
    for b in order:
        if b.G: n,es,j,_,_=b.G;end[b,'g']=N+j
        elif b.word is None: n,es=1,[];end[b,'j']=N
        else:
            n,es,a,z=graph(words[b]);end[b,'first']=N+a;end[b,'last']=N+z
        nodes[b]=range(N,N+n);tedges+=[(N+x,N+y) for x,y in es];N+=n
    tedges+=[(end[a[0],a[1]],end[b[0],b[1]]) for a,b,_ in edges]
    col=colours(N,tedges)
    below,cnt={},{};c0=c1=0
    for b in order:
        below[b]=(c0,c1);k=sum(col[v] for v in nodes[b]);cnt[b]=(len(nodes[b])-k,k);c0+=cnt[b][0];c1+=k
    have=lambda b,nm:cnt[b][col[end[b,nm]]]
    place={};flipG={}
    for a,b,low in edges:
        M=sum(below[low])+len(nodes[low])
        if 'free' not in (a[2],b[2]):
            tipend=next((z for z in (a,b) if z[0].G),None)
            if tipend:
                Gb=tipend[0];_,_,j,f,_=Gb.G;other=b if tipend is a else a
                pi=None
                cj=col[end[Gb,'g']]
                # places of G per colour; joining node's own place
                pi=f[j]
                if tipend[2]=='pin0': flipG[Gb]=False;place[other[0],other[1]]=have(other[0],other[1])-1-pi
                else: flipG[Gb]=True;place[other[0],other[1]]=pi
                if control=='flipG': flipG[Gb]=not flipG[Gb]
            else:
                j_,z=(a,b) if a[0].word is None else (b,a)
                assert j_[0].word is None
                place[j_[0],'j']=0;place[z[0],z[1]]=0 if z[2]=='pin0' else have(z[0],z[1])-1
        else:
            x,y=(b,a) if a[2]=='free' else (a,b)
            px=0 if x[0].word is None else (1 if x[2]=='pin0' else have(x[0],x[1])-2)
            place[x[0],x[1]]=px
            fx=below[x[0]][col[end[x[0],x[1]]]]+px
            place[y[0],y[1]]=M-1-fx-below[y[0]][col[end[y[0],y[1]]]]
    if control=='offbyone':
        a,b,_=next(e for e in edges if 'free' in (e[0][2],e[1][2]))
        y=a if a[2]=='free' else b;place[y[0],y[1]]+=1
    lab=[None]*N;stat=[]
    for b in order:
        if b.G:
            n,es,j,f,_=b.G;loc=[cnt[b][col[v]]-1-f[v-nodes[b][0]] if flipG[b] else f[v-nodes[b][0]] for v in nodes[b]]
        elif b.word is None: loc=[0]
        else:
            for nm,ot in (('last','first'),('first','last')):
                if (b,nm) not in place:          # only the root of the whole tree has an unused end
                    assert (b,ot) in place
                    place[b,nm]=1 if place[b,ot]>have(b,ot)//2 else have(b,nm)-2
            p,qq=place[b,'first'],place[b,'last']
            if not(0<=p<have(b,'first') and 0<=qq<have(b,'last')): return N,False,'place out of range'
            loc=oracle(words[b],p,qq)
            if loc is None: return N,None,f'no piece labelling {len(nodes[b])} {p} {qq} {have(b,"first")} {have(b,"last")}'
        for v,l in zip(nodes[b],loc): lab[v]=below[b][col[v]]+l
    for c in (0,1):
        if sorted(lab[v] for v in range(N) if col[v]==c)!=list(range(col.count(c))): return N,False,'places'
    if sorted(lab[x]+lab[y] for x,y in tedges)!=list(range(N-1)): return N,False,'edge sums'
    g=[lab[v] if col[v]==0 else N-1-lab[v] for v in range(N)]
    assert sorted(g)==list(range(N)) and sorted(abs(g[x]-g[y]) for x,y in tedges)==list(range(1,N))
    return N,True,''
def mkend(f,m,rng):
    k=rng.choice(os.environ.get('TIPS','starC,starL,one,big,big,big,mid').split(','))
    if k=='big': return End(f,int(0.9*f),'word',rng)
    if k=='mid': return End(f,rng.randrange(100,f//2),'word',rng)
    if k=='one': return End(f,1,'one',rng)
    return End(f,rng.randrange(8,int(os.environ.get('DMAX','60'))),k,rng)
def run(H,seed,control):
    rng=random.Random(seed);m=int(os.environ.get('MU','260'));w=5*m
    def junction(wj,f):
        return Jn(wj,mkend(f,m,rng),mkend(int(f*rng.uniform(.95,1.05)),m,rng),rng)
    if H==1: T=junction(w+rng.randrange(40),int(os.environ.get('F','20000')))
    else:
        J=junction(8*w+600,150000 if False else 60000)
        T=Jn(w,J,End(int(J.n*.55),int(J.n*.55*.8),'word',rng),rng)
    zz=os.environ.get('ZTOP')
    r=None
    for tries in range(3000):
        # root places for the whole tree, with preference for the ends of the ranges
        z=rng.choice([rng.randrange(T.w,T.n),rng.randrange(T.w,T.n),rng.randrange(T.w,T.n),T.n-rng.randrange(0,3*m),T.w+rng.randrange(0,6*m),T.n])
        if zz: z=rng.choice(T.kids).n+T.w-rng.choice([m+1,2*m,rng.randrange(m+1,2*m)])
        r=top(T,z,m,rng) if 0<=z<=T.n else None
        if r: break
    if not r: print(H,seed,'no rough labelling');return
    order,edges,root=r
    check_rough(order,edges,m,root[0])
    pieces=[b for b in order if b.word is not None];tips=[b for b in order if b.G]
    d=[abs(2*sum(colours(b.G[0],b.G[1]))-b.G[0]) for b in tips]
    K=len(order);Ecol=2*len(pieces)+(K-len(pieces)-len(tips))+sum(d)
    assert m>=8*K+2*Ecol+20,('margin',K,Ecol)
    n,ok,why=realise(order,edges,control,rng)
    desc=[(b.G[4],b.G[0]) for b in tips]
    print(f"H={H} seed={seed} {control or ''} n={n} K={K} z={z} {desc} ->",'right' if ok else ('WRONG '+why if ok is False else 'SKIP '+why),flush=True)
if __name__=='__main__':
    sys.setrecursionlimit(10000)
    run(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3] if len(sys.argv)>3 else None)
    print('arr',USED,file=sys.stderr)
