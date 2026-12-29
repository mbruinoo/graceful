# Referee A2: trees of words, the alpha test from the definition, the count mod 2, the labeller.
import subprocess, os, random
here=os.path.dirname(os.path.abspath(__file__))
P=subprocess.Popen([here+'/lab'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
def shape(w):
    "letters along a path; returns colours, edges, spine; first spine node colour 0"
    col=[];E=[];sp=[]
    for i,ch in enumerate(w):
        s=i&1;v=len(col);col.append(s)
        if sp:E.append((sp[-1],v))
        sp.append(v);k=int(ch)
        if k:
            m=len(col);col.append(1-s);E.append((v,m))
            for _ in range(k-1):E.append((m,len(col)));col.append(s)
    return col,E,sp
def nn(w):return sum(int(c)+1 for c in w)
def solve(col,E,fix,budget=4000,restarts=60,seed=None):
    n=len(col)
    if seed is None:seed=random.randrange(1<<30)
    P.stdin.write(f'{n} {len(E)} {len(fix)} {budget} {restarts} {seed}\n'+' '.join(map(str,col))+'\n'+''.join(f'{a} {b}\n' for a,b in E)+''.join(f'{v} {p}\n' for v,p in fix));P.stdin.flush()
    r=P.stdout.readline().split()
    return None if r==['FAIL'] else list(map(int,r))
def is_alpha(col,E,pl):
    n=len(col)
    if len(E)!=n-1:return False
    # tree
    par=list(range(n))
    def f(x):
        while par[x]!=x:par[x]=par[par[x]];x=par[x]
        return x
    for a,b in E:
        if col[a]==col[b] or f(a)==f(b):return False
        par[f(a)]=f(b)
    k=col.count(0)
    for c,size in ((0,k),(1,n-k)):
        if sorted(pl[v] for v in range(n) if col[v]==c)!=list(range(size)):return False
    lab=[k-1-pl[v] if col[v]==0 else k+pl[v] for v in range(n)]
    return sorted(lab)==list(range(n)) and sorted(abs(lab[a]-lab[b]) for a,b in E)==list(range(1,n))
def rich(w):
    if '000' in w:return False
    for i in range(len(w)-7):
        s=w[i:i+8]
        if set(s)<=set('13') or s in ('02'*4,'20'*4):return False
    return True
def is_open(w):
    m=w[3:-3]
    if not m or set(m)<=set('13'):return False
    return not any(all(c==ab[i&1] for i,c in enumerate(m)) for ab in ('02','20'))
def good(w):return '000' not in w and nn(w)>=26 and is_open(w)

# ---------------- long pieces: a lobster word with its first spine node on place p and its last on place q
def sides(w):
    col=shape(w)[0];return col.count(0),col.count(1)
def rev_back(w,pl_r):
    "labelling of the reversed word, re-indexed to the word"
    st=[0]
    for c in reversed(w):st.append(st[-1]+int(c)+1)
    out=[]
    for i in range(len(w)-1,-1,-1):out+=pl_r[st[i]:st[i+1]]
    return out
memo={}
class Budget(Exception):pass
def direct(w,p,q,restarts,budget=3000):
    col,E,sp=shape(w)
    fix=[(sp[0],p)]+([(sp[-1],q)] if len(sp)>1 else [])
    return solve(col,E,fix,budget=budget,restarts=restarts)
def piece(w,p,q,depth=0,tries=200):
    S=sides(w);e=(len(w)-1)&1
    if p<0 or q<0 or p>=S[0] or q>=S[e] or (not e and p==q and len(w)>1):return None
    key=(w,p,q)
    if key in memo:return memo[key]
    n=nn(w)
    if n>30:
        r=by_chain(w,p,q)
        if r:memo[key]=r;return r
    if n<=44:
        r=direct(w,p,q,60 if depth else 200)
        if r or depth:
            if r:memo[key]=r
            return r
    else:
        r=direct(w,p,q,6 if depth else 20)
        if r:memo[key]=r;return r
    if depth>25 or len(w)<4:return None
    for t in range(tries if depth<2 else 25):
        rv=random.random()<0.5
        v,a0,b0=(w[::-1],q,p) if rv else (w,p,q)
        flip=random.random()<0.3
        Sv=sides(v);ev=(len(v)-1)&1
        if flip:a0,b0=Sv[0]-1-a0,Sv[ev]-1-b0
        k=None
        for _ in range(40):
            k=random.randrange(2,len(v)-1)
            a,b=v[:k],v[k:]
            Sa=sides(a);lc=(k-1)&1;bc=ev
            shift=Sa[bc];qb=b0-shift if k%2==0 else b0-shift
            Sb=sides(b);bl=(len(b)-1)&1
            if a0<Sa[0] and 0<=qb<Sb[bl] and (nn(a)<=40 or nn(b)<=40) and '000' not in v: break
        else:continue
        d=random.randrange(0,6 if t<tries//2 else 12)
        if d>=Sa[lc]:continue
        parts=[(a,a0,Sa[lc]-1-d),(b,d,qb)]
        order=sorted((0,1),key=lambda i:nn(parts[i][0]))
        got=[None,None]
        for i in order:
            got[i]=piece(*parts[i],depth=depth+1)
            if not got[i]:break
        if not(got[0] and got[1]):continue
        ca,_,_=shape(a);cb,_,_=shape(b)
        out=got[0]+[got[1][j]+Sa[cb[j]^(k&1)] for j in range(len(cb))]
        cv=shape(v)[0]
        if flip:out=[Sv[cv[j]]-1-out[j] for j in range(len(out))]
        if rv:out=rev_back(w,out)
        col,E,sp=shape(w)
        assert is_alpha(col,E,out) and out[sp[0]]==p and out[sp[-1]]==q,(w,p,q,v,k,d,rv,flip)
        memo[key]=out;return out
    return None

# ---- chain of short pieces (first place p, last DEPTH d), stacked lowest first
short_memo={}
def short(w,p,d):
    key=(w,p,d)
    if key not in short_memo:
        S=sides(w);e=(len(w)-1)&1;q=S[e]-1-d;r=None
        if 0<=p<S[0] and 0<=q<S[e] and not(e==0 and p==q and len(w)>1):r=direct(w,p,q,12,2000)
        short_memo[key]=r
    return short_memo[key]
dead=set()
def chain(w,p,d,steps=None):
    if steps is None:steps=[1500]
    if len(w)<=7:return short(w,p,d)
    if len(w)<=10:
        r=short(w,p,d)
        if r:return r
    if (w,p,d) in dead:return None
    steps[0]-=1
    if steps[0]<0:return None
    ks=[4,5,6,3,7,2,8];random.shuffle(ks)
    for k in ks:
        if len(w)-k<3:continue
        a,b=w[:k],w[k:];Sa=sides(a);lc=(k-1)&1
        for m in random.sample(range(9),9):
            if m>=Sa[lc]:continue
            x=short(a,p,m)          # x at depth m
            if not x:continue
            y=chain(b,m,d,steps)    # first node of b on place m
            if not y:continue
            cb=shape(b)[0]
            return x+[y[j]+Sa[cb[j]^(k&1)] for j in range(len(cb))]
    if steps[0]>=0:dead.add((w,p,d))
    return None
def by_chain(w,p,q):
    S=sides(w);e=(len(w)-1)&1;cv=shape(w)[0]
    for rv in (False,True):
        v,a0,b0=(w[::-1],q,p) if rv else (w,p,q)
        Sv=sides(v);ev=(len(v)-1)&1;c=shape(v)[0]
        for flip in (False,True):
            x,y=(Sv[0]-1-a0,Sv[ev]-1-b0) if flip else (a0,b0)
            d=Sv[ev]-1-y
            if x>15 or d>15:continue
            out=chain(v,x,d)
            if not out:continue
            if flip:out=[Sv[c[j]]-1-out[j] for j in range(len(c))]
            if rv:out=rev_back(w,out)
            col,E,sp=shape(w)
            assert is_alpha(col,E,out) and out[sp[0]]==p and out[sp[-1]]==q
            return out
    return None
