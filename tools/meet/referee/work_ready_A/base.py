"""Referee A for src/ready: own definitions, no code shared with src/ready.
A line is a dict  leaf/inner node -> slot  plus a list of edges between node names; everything below works on names, not slots."""
import itertools, os, json
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../../..'))
CERT=os.path.join(ROOT,'src/ready/cert')

def skeletons(s):
    """rooted trees on s nodes with root v=0 and one marked node p != v, up to isomorphism fixing v and p.  dict canonical form -> (parent list, p)"""
    out={}
    for par in itertools.product(*[range(s) for _ in range(s-1)]):      # any parent function on 1..s-1, kept if it is a tree rooted at 0
        P=(None,)+par; ok=True
        for u in range(1,s):
            seen=set(); w=u
            while w and w not in seen: seen.add(w); w=P[w]
            if w: ok=False; break
        if not ok: continue
        for p in range(1,s): out.setdefault(canon(P,p),(P,p))
    return out

def canon(P,p):
    def f(u): return (u==p,)+tuple(sorted(f(c) for c in range(len(P)) if P[c]==u))
    return f(0)

def isos(P,p,Q,q):
    """all bijections m (tuple) from skeleton (P,p) to (Q,q) with root->root, p->q, parents->parents"""
    s=len(P); r=[]
    for m in itertools.permutations(range(s)):
        if m[0]==0 and m[p]==q and all(Q[m[u]]==m[P[u]] for u in range(1,s)): r.append(m)
    return r

def least(P,p):
    s=len(P); lo=[0]*s
    for u in range(1,s):
        if u not in P[1:]: lo[u]=1                 # u must be an inner node of T'
    lo[0]=max(0,3-sum(1 for u in range(1,s) if P[u]==0))
    return lo

def length(pos,e): return abs(pos[e[0]]-pos[e[1]])
def over(pos,e,x):
    a,b=pos[e[0]],pos[e[1]]; return min(a,b)<x<max(a,b)
def is_line(pos,edges):
    n=len(pos)
    if len(edges)!=n-1 or sorted(pos.values())!=list(range(n)): return False
    if sorted(length(pos,e) for e in edges)!=list(range(1,n)): return False
    comp={x:x for x in pos}                       # a tree: n-1 edges and connected
    def r(x):
        while comp[x]!=x: x=comp[x]
        return x
    for a,b in edges:
        a,b=r(a),r(b)
        if a==b: return False
        comp[a]=b
    return True
def remove(pos,edges,D):
    q=sorted((x,n) for n,x in pos.items() if n not in D)
    return {n:i for i,(x,n) in enumerate(q)},[e for e in edges if e[0] not in D and e[1] not in D]
def clean(pos,edges,D):
    """c(beta)=r(beta) for every edge (README 29)"""
    own=[length(pos,e) for e in edges if e[0] in D or e[1] in D]
    if len(own)!=len(D): return False
    return all(sum(over(pos,e,pos[d]) for d in D)==sum(o<length(pos,e) for o in own) for e in edges)
def double(pos,edges,D,tag):
    """copy of every d in D immediately beside d, on the side away from its parent; returns the new line"""
    par={}
    for a,b in edges:
        if a in D: par[a]=b
        if b in D: par[b]=a
    order=[]
    for x,n in sorted((x,n) for n,x in pos.items()):
        if n in D:
            c=(tag,n)
            order+= [n,c] if pos[par[n]]<x else [c,n]
        else: order.append(n)
    return {n:i for i,n in enumerate(order)}, edges+[(par[d],(tag,d)) for d in D]

def parse_code(code):
    P=[];lv=[];st=[];p=None;i=0
    code=code.strip()
    while i<len(code):
        c=code[i]; i+=1
        if c in '([':
            P.append(st[-1] if st else None); st.append(len(P)-1)
            if c=='[': assert p is None; p=len(P)-1
            j=i
            while code[j].isdigit(): j+=1
            lv.append(int(code[i:j])); i=j
        elif c in ')]': assert (st.pop()==p)==(c==']')
        else: raise ValueError(code)
    assert not st and p
    return tuple(P),p,lv
def parse_line(P,p,txt):
    """'0:4,5 3:2 1' -> pos, edges, owner. names: inner u, leaves ('L',slot), new leaf 'y'"""
    w=txt.split(); assert len(w)==len(P)+1
    pos={};edges=[];own={}
    for u,t in enumerate(w[:-1]):
        a,b=t.split(':'); pos[u]=int(a)
        for q in b.split(','):
            if q: pos['L',int(q)]=int(q); edges.append((u,('L',int(q)))); own['L',int(q)]=u
    pos['y']=int(w[-1]); edges.append((p,'y'))
    edges+=[(P[u],u) for u in range(1,len(P))]
    return pos,edges,own
def load(s):
    """every stored line for s inner nodes (tri files for s=5): (P,p,leafcounts,pos,edges,own,named sets)"""
    out=[]
    names=[f's{s}.txt']+(['tri.txt','tri_other.txt'] if s==5 else [])
    for f in names:
        for l in open(os.path.join(CERT,f)):
            l=l.rstrip('\n')
            if not l.strip(): continue
            if f=='tri_other.txt': code,x,g='(0(1)(1)[0(1)])',l,''
            else:
                z=l.split('|'); code,x=z[0],z[1]; g=z[2] if len(z)>2 else ''
            P,p,lv=parse_code(code); pos,edges,own=parse_line(P,p,x)
            got=[sum(1 for q in own if own[q]==u) for u in range(len(P))]
            if f=='tri_other.txt': lv=got
            assert got==lv,(f,l)
            sets=[tuple(('L',int(q)) for q in D.split(',')) for r in g.split(';') for D in r.split('+') if D.strip()]
            out.append((f,P,p,lv,pos,edges,own,sets))
    return out
def check_line(P,p,lv,pos,edges):
    """T: graceful tree, v on 0, y clean, T' legal for R, leaves of v and p at the least number"""
    assert is_line(pos,edges) and pos[0]==0
    p2,e2=remove(pos,edges,{'y'}); assert is_line(p2,e2) and p2[0]==0 and clean(pos,edges,{'y'})
    lo=least(P,p); assert all(a>=b for a,b in zip(lv,lo)); assert lv[0]==lo[0] and lv[p]==lo[p]
    assert sum(1 for a,b in e2 if a==0 or b==0)>=3 and sum(1 for e in e2 if p in e)>=2
