import random, subprocess, sys
rnd=random.Random(int(sys.argv[2]) if len(sys.argv)>2 else 1)
S=subprocess.Popen('./s',stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
class Fail(Exception): pass
class T:  # global tree
    def __init__(s): s.adj=[];s.col=[]
    def node(s,c): s.adj.append([]);s.col.append(c);return len(s.col)-1
    def edge(s,a,b):
        assert s.col[a]!=s.col[b];s.adj[a].append(b);s.adj[b].append(a)
def solve(t,ids,pins):
    ix={v:i for i,v in enumerate(ids)}
    E=[(ix[a],ix[b]) for a in ids for b in t.adj[a] if b in ix and a<b]
    assert len(E)==len(ids)-1
    pr=[]
    side=[sum(t.col[v]==c for v in ids) for c in (0,1)]
    for v,kind,x in pins:
        if kind=='d': x=side[t.col[v]]-1-x
        if not 0<=x<side[t.col[v]]: raise Fail('pin range')
        pr.append((ix[v],x))
    msg="%d %d\n%s\n%s\n%s\n"%(len(ids),len(pr)," ".join(str(t.col[v]) for v in ids)," ".join("%d %d"%e for e in E)," ".join("%d %d"%q for q in pr))
    S.stdin.write(msg);S.stdin.flush();r=S.stdout.readline().split()
    if r[0]=='FAIL': raise Fail('solver %d %s'%(len(ids),pr))
    return {v:int(r[i]) for i,v in enumerate(ids)}
def side(t,lab,v): return sum(t.col[w]==t.col[v] for w in lab)
def turn(t,lab):
    N=[sum(t.col[v]==c for v in lab) for c in (0,1)];return {v:N[t.col[v]]-1-x for v,x in lab.items()}
def stack(t,blocks):
    out={};N=[0,0]
    for b in blocks:
        for v,x in b.items():
            assert v not in out; out[v]=x+N[t.col[v]]
        for v in b: N[t.col[v]]+=1
    return out
def check(t,lab,ids=None):
    ids=list(lab) if ids is None else ids
    assert set(ids)==set(lab)
    n=len(ids);seen=set();sums=set()
    N=[sum(t.col[v]==c for v in ids) for c in (0,1)]
    for v in ids:
        k=(t.col[v],lab[v])
        if not 0<=lab[v]<N[t.col[v]] or k in seen: return False
        seen.add(k)
    E=[(a,b) for a in ids for b in t.adj[a] if a<b and b in lab]
    if len(E)!=n-1: return False
    s=sorted(lab[a]+lab[b] for a,b in E)
    return s==list(range(n-1))
# ---- runs: chunk = list of letters (letter, ids) ; ids[0] = spine node
W={0:1,1:2,2:3,3:4}
def rich(w):
    for i in range(len(w)-2):
        if w[i:i+3]==[0,0,0]: return False
    for i in range(len(w)-7):
        x=w[i:i+8]
        if all(a in (1,3) for a in x): return False
        if set(x)<={0,2} and all(x[j]!=x[j+1] for j in range(7)): return False
    return True
def word(minn,style=None):
    while True:
        w=[];n=0
        style_=style or rnd.choice(['u','13','02','0','3'])
        while n<minn:
            p={'u':[1,1,1,1],'13':[1,6,1,6],'02':[5,1,5,1],'0':[6,3,2,1],'3':[1,1,1,8]}[style_]
            c=rnd.choices(range(4),p)[0]
            if c==0 and w[-2:]==[0,0]: continue
            w.append(c);n+=W[c]
        if len(w)>=14 and rich(w): return w
def chunk(t,w,prev):   # build nodes; prev = node the first spine node hangs from
    ch=[]
    for c in w:
        col=1-t.col[prev] if prev is not None else 0
        s=t.node(col)
        if prev is not None: t.edge(prev,s)
        ids=[s]
        if c:
            m=t.node(1-col);t.edge(s,m);ids.append(m)
            for k in range(c-1):
                l=t.node(col);t.edge(m,l);ids.append(l)
        ch.append((c,ids));prev=s
    return ch,prev
ids_of=lambda ch:[v for _,I in ch for v in I]
def run_label(t,ch,first,last):
    return solve(t,ids_of(ch),[(ch[0][1][0],)+first,(ch[-1][1][0],)+last])
# ---- guests: (edges, u, labelling) on fresh ids
def cat_guest(t,u_node,spec,upick):
    # caterpillar: spec = leaf counts along a path; non-crossing drawing gives alpha labelling
    k=len(spec);adj=[[] for _ in range(k)];order=[]
    for i in range(k-1): adj[i].append(i+1);adj[i+1].append(i)
    def add(p): adj.append([p]);adj[p].append(len(adj)-1);return len(adj)-1
    leaves=[[add(i) for _ in range(spec[i])] for i in range(k)]
    order=[0]
    for i in range(k):
        order+=leaves[i]
        if i+1<k: order.append(i+1)
    col=[None]*len(adj);col[0]=0;st=[0]
    for v in st:
        for w in adj[v]:
            if col[w] is None: col[w]=1-col[v];st.append(w)
    cnt=[0,0];f={}
    for v in order: f[v]=cnt[col[v]];cnt[col[v]]+=1
    u=upick(adj,col,f,cnt)
    return adj,col,f,u
def embed(t,spine,g):
    adj,col,f,u=g;flip=t.col[spine]^col[u];ids={u:spine}
    for v in range(len(adj)):
        if v!=u: ids[v]=t.node(col[v]^flip)
    for v in range(len(adj)):
        for w in adj[v]:
            if v<w: t.edge(ids[v],ids[w])
    return (spine,{ids[v]:f[v] for v in range(len(adj))})
def mid(adj,col,f,cnt):
    return max(range(len(adj)),key=lambda v:(min(f[v],cnt[col[v]]-1-f[v]),rnd.random()))
def anyu(adj,col,f,cnt): return rnd.randrange(len(adj))
def guest(M):
    kind=rnd.choice(['star','broom','double','cat','path','star'])
    pick=rnd.choice([mid,mid,anyu])
    if kind=='star': spec=[M-1]
    elif kind=='broom': h=rnd.randrange(2,max(3,M-1));spec=[0]*h+[0];spec=[0]*(h); spec[-1]=max(0,M-h)
    elif kind=='double': a=rnd.randrange(0,M-1);spec=[a,M-2-a]
    elif kind=='path': spec=[0]*M
    else:
        k=rnd.randrange(1,max(2,M//2));spec=[0]*k
        for _ in range(M-k): spec[rnd.randrange(k)]+=1
    return cat_guest(None,None,spec,pick)
def orient(t,u,lab):
    pi=lab[u];de=side(t,lab,u)-1-pi
    if pi>de: lab=turn(t,lab);pi,de=de,pi
    return lab,pi,de
# stretch = [run, guest, run, ..., run] ; run = list of chunks ; guest=(u,lab)
def chain(t,chunks,first,last):
    k=len(chunks);j=[]
    out=[];prev=None
    for i,c in enumerate(chunks):
        f=first if i==0 else ('p',prev)
        if i==k-1: out.append(run_label(t,c,f,last));break
        for d in (1,2,3):
            try: out.append(run_label(t,c,f,('d',d)));prev=d;break
            except Fail:
                if d==3: raise
    return out
def thm(t,st,first_p,last,control=None):
    """last=('d',e) Theorem 1, ('q',q) Theorem 2"""
    runs=st[0::2];G=[orient(t,*g) for g in st[1::2]];k=len(G);blocks=[]
    for i,run in enumerate(runs):
        f0=('p',first_p) if i==0 else ('p',G[i-1][2])
        l0=('d',G[i][1]) if i<k else ('d',last[1])
        if i==k and last[0]=='q':
            run_b,a=run[:-1],run[-1]
            assert run_b
            aset=set(ids_of(a))
            colour=t.col[a[-1][1][0]]
            allv=[v for b in st[0::2] for c in b for v in ids_of(c)]+[v for g in G for v in g[0]]
            allv=set(allv)
            Gn=sum(t.col[v]==colour for v in allv if v not in aset)
            rest=last[1]-Gn
            d=1
            if t.col[a[0][1][0]]==colour and rest==1: d=2
            blocks+=chain(t,run_b,f0,('d',d))
            blocks.append(run_label(t,a,('p',d),('p',rest)))
        else:
            blocks+=chain(t,run,f0,l0)
        if i<k: blocks.append(G[i][0])
    return stack(t,blocks)
