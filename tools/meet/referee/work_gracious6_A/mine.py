import gzip,json,random,sys,itertools,collections
sys.setrecursionlimit(10000)
import os
CERTDIR=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../src/gracious/')
def parse(s):
    st=[[]]
    for ch in s:
        if ch=='(':
            st.append([])
        else:
            c=st.pop(); st[-1].append(''.join(['(']+[x for x in c]+[')']))
    return st[0]
def canon(s):
    st=[[]]
    for ch in s:
        if ch=='(':st.append([])
        else:
            c=sorted(st.pop()); st[-1].append('('+''.join(c)+')')
    return st[0][0]
def kids(s):   # top-level children of a branch string, text order
    out=[];d=0;a=1
    for i in range(1,len(s)-1):
        if s[i]=='(':
            if d==0:a=i
            d+=1
        else:
            d-=1
            if d==0:out.append(s[a:i+1])
    return out
def toplevel(f): return kids('('+f+')')
K=6
L=[]
def load(k,path=None,drop=lambda d:False):
    global K,L,LIM
    K=k; L=[]
    with gzip.open(path or CERTDIR+'cert_k%d.jsonl.gz'%k,'rt') as fh:
        for l in fh:
            d=json.loads(l)
            if drop(d):continue
            assert d['k']==k
            need={j for j,_ in d.get('repair',{}).values()}
            d['_c']=[(c[0],collections.Counter(canon(b) for b in toplevel(c[1])),i in need) for i,c in enumerate(d['cuts'])]
            L.append(d)
    LIM=max(len(b)//2 for d in L for c in d['_c'] for b in c[1])
class T:
    def __init__(s,adj):
        s.adj=adj;n=len(adj);s.memo={}
        order=[0];par={0:None}
        for v in order:
            for w in adj[v]:
                if w!=par[v]:par[w]=v;order.append(w)
        col=[0]*n
        for v in order[1:]:col[v]=1-col[par[v]]
        s.col=col
        s.have=[]
        for v in range(n):
            h={}
            for w in adj[v]:
                b=s.br(v,w)
                if b:h.setdefault(b[0],[]).append(w)
            s.have.append(h)
        s.idx={}
        for v,h in enumerate(s.have):
            for c in h:s.idx.setdefault(c,[]).append(v)
    def br(s,v,w):
        r=s.memo.get((v,w),0)
        if r!=0:return r
        codes=[];nodes={w}
        r=None
        if len(s.adj[w])<=LIM:
            for y in s.adj[w]:
                if y!=v:
                    b=s.br(w,y)
                    if not b:break
                    codes.append(b[0]);nodes|=b[1]
                    if len(nodes)>LIM:break
            else:
                r=('('+''.join(sorted(codes))+')',frozenset(nodes))
        s.memo[(v,w)]=r
        return r
def find(t,rng,order=None):
    order=order or range(len(L))
    for li in order:
        d=L[li];cuts=d['_c']
        if any(c not in t.idx for cu in cuts for c in cu[1]):continue
        cands=[]
        for colour,f,need in cuts:
            rare=min(f,key=lambda c:len(t.idx[c]))
            cs=[v for v in t.idx[rare] if all(len(t.have[v].get(c,()))>=m for c,m in f.items())]
            if need: cs=[v for v in cs if len(t.adj[v])-sum(f.values())==1]
            rng.shuffle(cs);cands.append(cs)
        if not all(cands):continue
        for flip in rng.sample([0,1],2):
            ch=[];budget=[3000]
            def go(i):
                if i==len(cuts):
                    for a,(colour,f,need) in enumerate(cuts):
                        if need:
                            v,br,tk=ch[a]
                            x=next(w for w in t.adj[v] if w not in [y for y,_ in br])
                            if any(x in ch[b][2] for b in range(len(ch)) if b!=a):return False
                    return True
                colour,f,need=cuts[i]
                for v in cands[i]:
                    if t.col[v]!=colour^flip or any(v==q[0] or v in q[2] for q in ch):continue
                    opts=[]
                    for c,m in f.items():
                        ws=t.have[v][c][:];rng.shuffle(ws)
                        opts.append(itertools.islice(itertools.combinations(ws,m),40))
                    for pick in itertools.islice(itertools.product(*opts),60):
                        budget[0]-=1
                        if budget[0]<0:return False
                        br=[(w,c) for c,grp in zip(f,pick) for w in grp]
                        tk=set()
                        for w,c in br:tk|=t.br(v,w)[1]
                        if any(q[0] in tk or tk&q[2] for q in ch):continue
                        ch.append((v,br,tk))
                        if go(i+1):return True
                        ch.pop()
                return False
            if go(0):return li,ch
    return None
def assign(t,text,p,w,out):
    out.append(w)
    rest=[(y,t.br(w,y)[0]) for y in t.adj[w] if y!=p]
    for c in kids(text):
        cc=canon(c)
        j=next(i for i,(y,s) in enumerate(rest) if s==cc)
        y=rest.pop(j)[0]
        assign(t,c,w,y,out)
    assert not rest
def forest_nodes(t,ftext,v,br,out):
    br=br[:]
    for b in toplevel(ftext):
        j=next(i for i,(w,c) in enumerate(br) if c==canon(b))
        w=br.pop(j)[0]
        assign(t,b,v,w,out)
    assert not br
def verify(adj,col,lab):
    n=len(adj);m=n-1;k=K
    assert collections.Counter(x%k for x in lab)==collections.Counter(i%k for i in range(m+1)),'nodes'
    E=[]
    for v in range(n):
        for w in adj[v]:
            assert col[v]!=col[w]
            if col[v]==1:E.append((lab[v]-lab[w])%k)
    assert collections.Counter(E)==collections.Counter(i%k for i in range(1,m+1)),'edges'
BASE={}
def brute(adj,col):
    k=K;n=len(adj);m=n-1
    key=(k,tuple(tuple(x) for x in adj),tuple(col))
    if key in BASE:return BASE[key]
    order=[0];par={0:None}
    for v in order:
        for w in adj[v]:
            if w!=par[v]:par[w]=v;order.append(w)
    nq=collections.Counter(i%k for i in range(m+1));eq=collections.Counter(i%k for i in range(1,m+1))
    lab=[None]*n
    def go(i):
        if i==n:return True
        v=order[i]
        for x in range(k):
            if not nq[x]:continue
            if i:
                u=lab[par[v]];e=(x-u)%k if col[v] else (u-x)%k
                if not eq[e]:continue
                eq[e]-=1
            nq[x]-=1;lab[v]=x
            if go(i+1):return True
            nq[x]+=1
            if i:eq[e]+=1
        return False
    r=list(lab) if go(0) else None
    if r:verify(adj,col,r)
    BASE[key]=r
    return r
stats=collections.Counter();used=set();keys=set()
class NoPiece(Exception):pass
def label(adj,col,rng):
    n=len(adj)
    if n-1<K:
        r=brute(adj,col);assert r is not None,('base',adj,col);return list(r)
    t=T(adj)
    order=list(range(len(L)));
    if rng.random()<.8: rng.shuffle(order)
    f=find(t,rng,order)
    if f is None:raise NoPiece(adj)
    li,ch=f;d=L[li];used.add(li)
    # t colouring vs requested colouring col
    flip=col[0]^t.col[0]
    ccol=[col[v] for v in range(n)]
    taken=set().union(*[q[2] for q in ch])
    keep=[v for v in range(n) if v not in taken];ix={v:i for i,v in enumerate(keep)}
    sub=[[ix[w] for w in adj[v] if w in ix] for v in keep]
    sl=label(sub,[col[v] for v in keep],rng)
    lab=[None]*n
    for v in keep:lab[v]=sl[ix[v]]
    # actual colouring may be the swap of the line's: use line colours or complement labels
    want=[d['_c'][i][0] for i in range(len(ch))]
    sw=col[ch[0][0]]^want[0]
    assert all(col[ch[i][0]]^want[i]==sw for i in range(len(ch)))
    if sw:   # complement: x -> m-x turns a labelling for one colouring into one for the other
        msub=len(sub)-1;m=n-1
        lab=[None if x is None else (msub-x)%K for x in lab]
    r=[lab[q[0]] for q in ch]
    key=','.join(str((x-r[0])%K) for x in r[1:])
    opts=[]
    if key in d['lab']:opts.append('lab')
    if key in d.get('repair',{}):opts.append('rep')
    assert opts
    o=rng.choice(opts);stats[o,len(ch)]+=1;keys.add((li,key,o))
    if o=='lab':
        nodes=[]
        for i,(v,br,tk) in enumerate(ch):forest_nodes(t,d['cuts'][i][1],v,br,nodes)
        vals=d['lab'][key];assert len(vals)==len(nodes)
        for w,x in zip(nodes,vals):
            assert lab[w] is None;lab[w]=(x+r[0])%K
    else:
        j,Ls=d['repair'][key]
        v,br,tk=ch[j]
        others=[w for w in t.adj[v] if w not in [y for y,_ in br]];assert len(others)==1
        x=others[0];assert lab[x] is not None
        cv=d['_c'][j][0]
        b=(lab[v]-lab[x])%K if cv==1 else (lab[x]-lab[v])%K
        nodes=[v]
        forest_nodes(t,d['cuts'][j][1],v,br,nodes)
        for i,(vv,br2,tk2) in enumerate(ch):
            if i!=j:forest_nodes(t,d['cuts'][i][1],vv,br2,nodes)
        vals=Ls[b];assert len(vals)==len(nodes)
        if any(ch[i][0]==x for i in range(len(ch)) if i!=j):stats['x_is_cut']+=1
        lab[v]=None
        base=lab[x]
        for w,y in zip(nodes,vals):
            assert lab[w] is None;lab[w]=(base+y)%K
    assert None not in lab
    if sw:
        lab=[(n-1-x)%K for x in lab]
    verify(adj,col,lab)
    stats['levels']+=1
    return lab
def colouring(adj,flip):
    t=[None]*len(adj);t[0]=flip;s=[0]
    while s:
        v=s.pop()
        for w in adj[v]:
            if t[w] is None:t[w]=1-t[v];s.append(w)
    return t
def run(adj,rng):
    c=colouring(adj,rng.randrange(2))
    verify(adj,c,label(adj,c,rng))
