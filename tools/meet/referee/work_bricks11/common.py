# referee A: trees from the definition (written from BRICKS11 / README text only)
import random, subprocess, sys, time
LET={ # children-nested description of what hangs at the spine node
 'd':[[[[]]]], 'g':[[[],[[]]]], 'i':[[[[]],[[]]]], 'j':[[[[]],[[],[]]]],
 '0':[], '1':[[]], '2':[[[]]], '3':[[[],[]]]}
SIZE={}
def _sz(t): return 1+sum(_sz(c) for c in t)
for k,v in LET.items(): SIZE[k]=_sz(v)
class Tree:
    def __init__(s): s.adj=[]
    def node(s): s.adj.append([]); return len(s.adj)-1
    def edge(s,a,b): s.adj[a].append(b); s.adj[b].append(a)
    def hang(s,x,kids,out):
        for k in kids:
            y=s.node(); out.append(y); s.edge(x,y); s.hang(y,k,out)
    def stretch(s,word):
        "returns list of letters: (spine node, [all nodes of letter])"
        res=[];prev=None
        for c in word:
            x=s.node(); out=[x]; s.hang(x,LET[c],out)
            if prev is not None: s.edge(prev,x)
            prev=x; res.append((x,out))
        return res
    def colours(s):
        col=[None]*len(s.adj); col[0]=0; st=[0]
        while st:
            a=st.pop()
            for b in s.adj[a]:
                if col[b] is None: col[b]=1-col[a]; st.append(b)
        assert None not in col
        return col
def nodes(st): return [v for _,o in st for v in o]

def check_alpha(T,col,pl):
    "definition: places fill each colour, sums 0..n-2 once; and the graceful labels too"
    n=len(T.adj)
    if len(pl)!=n: return False
    k=[col.count(0),col.count(1)]
    for c in (0,1):
        if sorted(pl[v] for v in range(n) if col[v]==c)!=list(range(k[c])): return False
    E=[(a,b) for a in range(n) for b in T.adj[a] if a<b]
    assert len(E)==n-1
    if sorted(pl[a]+pl[b] for a,b in E)!=list(range(n-1)): return False
    lab=[k[0]-1-pl[v] if col[v]==0 else k[0]+pl[v] for v in range(n)]
    return sorted(lab)==list(range(n)) and sorted(abs(lab[a]-lab[b]) for a,b in E)==list(range(1,n))

_P=None
def solver():
    global _P
    if _P is None: _P=subprocess.Popen(['./solve'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    return _P
class PieceFail(Exception): pass
def search(T,col,S,fixed):
    "label the induced forest on node set S, global colours, fixed {v:place}"
    idx={v:i for i,v in enumerate(S)}
    E=[(idx[a],idx[b]) for a in S for b in T.adj[a] if b in idx and idx[a]<idx[b]]
    s=f"{len(S)} {len(E)} {len(fixed)}\n"+" ".join(str(col[v]) for v in S)+"\n"+" ".join(f"{a} {b}" for a,b in E)+"\n"+" ".join(f"{idx[v]} {p}" for v,p in fixed.items())+"\n"
    P=solver();t=time.time();P.stdin.write(s);P.stdin.flush()
    r=P.stdout.readline().split()
    if time.time()-t>2: print('slow',len(S),len(fixed),round(time.time()-t,1),r[0]=='FAIL',file=sys.stderr,flush=True)
    if r[0]=='FAIL': return None
    return {v:int(x) for v,x in zip(S,r)}
def count(col,S): 
    c=[0,0]
    for v in S: c[col[v]]+=1
    return c

def isD(col,a,b,p,q):
    lo,hi=sorted((p,q))
    return lo<=4 and not (lo==0 and hi<5) and not (col[a]==col[b] and p==q)

def stretch_label(T,col,st,p,q,depth=0):
    """label stretch st with first spine node on place p, last on place q (None = free).
    Uses the cut tool (Kotzig) on long words so that only small searches are needed."""
    S=nodes(st); a=st[0][0]; b=st[-1][0]; k=count(col,S)
    if p>q and len(S)>40: return stretch_label(T,col,st[::-1],q,p,depth)
    if p>=k[col[a]] or q>=k[col[b]] or p<0 or q<0: raise PieceFail(('noplace',p,q,k))
    if len(S)<=48:
        r=search(T,col,S,{a:p,b:q})
        if r: return r
    if not isD(col,a,b,p,q) and isD(col,a,b,k[col[a]]-1-p,k[col[b]]-1-q):
        r=stretch_label(T,col,st,k[col[a]]-1-p,k[col[b]]-1-q,depth)
        return {v:k[col[v]]-1-x for v,x in r.items()}
    # cut: beginning x of L letters
    cand=[]
    for L in range(2,min(9,len(st)-3)):
        x=st[:L]; y=st[L:]
        X=nodes(x); Y=nodes(y)
        if len(Y)<22 or len(X)<12: continue
        xl=x[-1][0]; yf=y[0][0]
        kx=count(col,X); ky=count(col,Y)
        z=kx[col[xl]]; g=kx[col[b]]
        for d in range(0,8):
            if not(0<=z-1-d<kx[col[xl]] and d<ky[col[yf]] and 0<=q-g<ky[col[b]] and p<kx[col[a]]): continue
            if isD(col,yf,b,d,q-g) and (a!=xl) and not(col[a]==col[xl] and p==z-1-d): cand.append((L,d))
    random.shuffle(cand)
    for L,d in cand[:4]:
        x=st[:L]; y=st[L:]; X=nodes(x); Y=nodes(y); xl=x[-1][0]; yf=y[0][0]
        kx=count(col,X); z=kx[col[xl]]
        rx=search(T,col,X,{a:p,xl:z-1-d})
        if rx is None: continue
        ry=stretch_label(T,col,y,d,q-kx[col[b]])
        for v in Y: ry[v]+=kx[col[v]]
        rx.update(ry); return rx
    # block tool (both ends), for small q
    for L in (2,3,4):
        if len(st)-2*L<6: break
        x=st[:L]; y=st[-L:]; M=st[L:-L]
        if len(nodes(M))<22: break
        X=nodes(x)+nodes(y); xl=x[-1][0]; yf=y[0][0]; mf=M[0][0]; ml=M[-1][0]
        kx=count(col,X); km=count(col,nodes(M))
        if not(p<kx[col[a]] and q<kx[col[b]]): continue
        tried=0
        for da,db,P2,Q2 in [(1,5,0,5),(5,1,5,0),(2,5,1,5),(5,2,5,1),(3,6,2,6),(6,3,6,2),(1,6,1,5),(6,1,5,1),(4,7,3,7),(7,4,7,3),(1,2,1,1),(2,1,1,1),(2,3,2,2),(3,2,2,2),(1,3,0,3),(3,1,3,0)]:
            if not isD(col,mf,ml,P2,Q2): continue
            ea=kx[col[xl]]-1-da; eb=kx[col[yf]]-1-db
            if ea<0 or eb<0: continue
            fx={a:p,b:q}
            if (xl in fx and fx[xl]!=ea) or (yf in fx and fx[yf]!=eb): continue
            fx[xl]=ea; fx[yf]=eb
            if len({(col[v],z) for v,z in fx.items()})<len(fx): continue
            r=search(T,col,X,fx)
            tried+=1
            if r is None:
                if tried>5: break
                continue
            rm=stretch_label(T,col,M,P2,Q2)
            for v in rm: rm[v]+=kx[col[v]]
            r.update(rm)
            # own test of the joined piece
            E=[(u,v) for u in S for v in T.adj[u] if v in r and u<v]
            assert sorted(r[u]+r[v] for u,v in E)==list(range(len(S)-1)),'block tool wrong'
            return r
    for _ in range(5 if len(S)>=40 else 1):
        r=search(T,col,S,{a:p,b:q})
        if r: return r
    raise PieceFail(('nolabel',len(S),p,q,len(cand)))

def stretch_ask(T,col,st,end0,end1):
    """end = ('p',place) | ('t',depth) | None(free). Free ends are chosen to form a D pair."""
    S=nodes(st); k=count(col,S); a=st[0][0]; b=st[-1][0]
    def val(e,v): return None if e is None else (e[1] if e[0]=='p' else k[col[v]]-1-e[1])
    p=val(end0,a); q=val(end1,b)
    for x,v in ((p,a),(q,b)):
        if x is not None and not 0<=x<k[col[v]]: raise PieceFail(('noplace',x,k[col[v]]))
    def options(known,v):
        side=k[col[v]]
        if known is None: return [(1,6),(6,1),(2,7)]
        out=[]
        for o in (5,4,6,1,2,0,side-1,side-2,side-6):
            if 0<=o<side: out.append(o)
        return out
    if p is None and q is None: trials=[(1,6),(2,7)]
    elif p is None: trials=[(o,q) for o in options(q,a)]
    elif q is None: trials=[(p,o) for o in options(p,b)]
    else: trials=[(p,q)]
    kmax=lambda v:k[col[v]]-1
    good=[(x,y) for x,y in trials if (isD(col,a,b,x,y) or isD(col,a,b,kmax(a)-x,kmax(b)-y))]
    err=None
    for x,y in good:
        try: return stretch_label(T,col,st,x,y)
        except PieceFail as e: err=e
    raise PieceFail(('ask',len(S),end0,end1,p,q,trials,err))

def assemble(T,col,blocks):
    "blocks: list of dicts node->place (own block), lowest first"
    pl=[None]*len(T.adj); base=[0,0]
    for B in blocks:
        for v,x in B.items(): assert pl[v] is None; pl[v]=x+base[col[v]]
        for v in B: base[col[v]]+=1
    assert None not in pl
    return pl
