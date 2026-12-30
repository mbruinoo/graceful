# Unavoidability by closure: pieces cut at up to 3 nodes, plus the paper's repair (relabel the node next to a cut).
# python3 close3.py k Q1 Q2 [maxsize]   (Q1: edges in a one-node piece, Q2: in a 2- or 3-node piece)
import sys, itertools, functools, time, ctypes, os, math
k, Q1, Q2 = map(int, sys.argv[1:4]); MAX = int(sys.argv[4]) if len(sys.argv) > 4 else 200
REPAIR = not os.environ.get('NOREPAIR')
def size(c): return c.count('(')
@functools.lru_cache(None)
def parse(code):
    st=[[]]
    for ch in code:
        if ch=='(': st.append([])
        else: x=st.pop(); st[-1].append(tuple(x))
    return tuple(st[0])
lib=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'search.so'))
def search(roots, ex=None):
    # roots: (forest, residue, colour). new nodes/edges take each residue p times, plus one extra (a,b) if ex
    par=[]; col=[]; fix=[]; twin=[]
    def walk(f, p, c, r):
        prev={}
        for ch in f:
            i=len(par); par.append(p); col.append(c^1); fix.append(r or 0); twin.append(prev.get(ch,-1)); prev[ch]=i
            walk(ch,i,c^1,None)
    for f,r,c in roots: walk(parse(f), -1, c, r)
    m=len(par); A=ctypes.c_int*m
    # necessary condition: sum of edge remainders minus node remainders = sum of (+-degree - 1) * number over new nodes + root terms
    deg=[1]*m; rest=0; g=k; p0=0
    for p in par:
        if p>=0: deg[p]+=1
    for i in range(m): g=math.gcd(g, (deg[i] if col[i] else -deg[i])-1)
    for i in range(m):
        if par[i]<0: rest += (-1 if col[i] else 1)*fix[i]   # root has the other colour
    if ex: rest -= ex[1]-ex[0]
    if rest % g: return False
    return bool(lib.solve(k,m,A(*par),A(*col),A(*fix),A(*twin),*(ex if ex else (-1,-1))))
# a cut: (forest code, colour of its node, full = it takes all the children of that node)
@functools.lru_cache(None)
def good(cuts):
    tot=sum(size(c[0]) for c in cuts)
    if tot%k: return False
    if len(cuts)==1: return tot<=Q1 and search([(cuts[0][0],0,cuts[0][1])])
    if tot>Q2: return False
    base=cuts[0]
    for rs in itertools.product(range(k), repeat=len(cuts)-1):
        if search([(base[0],0,base[1])]+[(c[0],r,c[1]) for c,r in zip(cuts[1:],rs)]): continue
        if not REPAIR: return False
        # repair: move one cut up by one edge
        ok=False
        for j,v in enumerate(cuts):
            if not v[2]: continue
            res=[0]+list(rs); others=[i for i in range(len(cuts)) if i!=j]
            xcol=v[1]^1; good_all=True
            # shift: the old node v had number res[j]; x gets res[j] -+ b
            for b in range(k):
                a_minus_x = b if v[1]==1 else (-b)%k
                x=(res[j]-a_minus_x)%k
                roots=[('('+v[0]+')', 0, xcol)]+[(cuts[i][0], (res[i]-x)%k, cuts[i][1]) for i in others]
                if not search(roots, (a_minus_x, b)): good_all=False; break
            if good_all: ok=True; break
        if not ok: return False
    return True
def subforests(F, cap):
    # sub-multisets of the child shapes F with at most cap edges: (forest code, takes all?, what is left)
    out={}
    items=sorted(set(F)); cnt=[F.count(i) for i in items]
    for ch in itertools.product(*[range(c+1) for c in cnt]):
        s=sum(n*size(i) for n,i in zip(ch,items))
        if 0<s<=cap:
            out[''.join(i*n for i,n in zip(items,ch))]=(list(ch)==cnt)
    return out
# planted type: (code or None, one-cuts, pairs of disjoint cuts), colours relative to the parent.
# state at node w (colour 0): (F = small child shapes, has a big child, D1 = {(cut, host)}, D2 = {(pair, hosts)}, witness)
# host = shape of the child the cut lives in (None if big): a cut at w may only use children that are not hosts.
def fits(o, F, hosts):
    left=list(F)
    for h in hosts:
        if h is not None:
            if h not in left: return False
            left.remove(h)
    for t in split(o):
        if t not in left: return False
        left.remove(t)
    return True
def bad(cs): return good(tuple(sorted(cs)))
def combine(state, child):
    F, nk, D1, D2, w = state
    h, C1, C2, cw = child
    newF = tuple(sorted(F+(h,))) if h else F
    big = 1 if (nk or not h) else 0
    nodes = [(f,0,False) for f in subforests(newF, max(Q1,Q2))]     # "takes all" is only decided when the node is complete
    olds = set((f,0,False) for f in subforests(F, max(Q1,Q2)))
    for c in nodes:
        if c not in olds and good((c,)): return None
    # deeper cuts of the new child against old ones
    for a in C1:
        for b,hb in D1:
            if bad((a,b)): return None
        for p,hp in D2:
            if bad((a,)+p): return None
    for p in C2:
        for b,hb in D1:
            if bad(p+(b,)): return None
    every = [(a,h) for a in C1] + list(D1)
    pairs = set((p,(h,)) for p in C2) | set(D2)
    for a in C1:
        for b,hb in D1: pairs.add((tuple(sorted((a,b))), (h,hb)))
    base = list(pairs)                       # pairs made of deeper cuts only
    for o in nodes:
        if size(o[0])>=Q2: continue
        for p,hs in base:
            if fits(o[0],newF,hs) and bad((o,)+p): return None
        for a,ha in every:
            if fits(o[0],newF,(ha,)):
                if bad((o,a)): return None
                pairs.add((tuple(sorted((o,a))), (ha,)))     # o's children are inside this node too
    nD1 = frozenset(set(D1)|set((a,h) for a in C1))
    nD2 = frozenset((p,hs) for p,hs in pairs if size(p[0][0])+size(p[1][0])<Q2)
    return (newF, big, nD1, nD2, w+cw)
def plant(state):
    F,nk,D1,D2,w = state
    code = '('+''.join(F)+')' if not nk and 1+sum(map(size,F))<=max(Q1,Q2) else None
    nodecuts=[(f,0,not nk and len(f)==sum(map(len,F))) for f in subforests(F,max(Q1,Q2-1))]
    flip=lambda c:(c[0],c[1]^1,c[2])
    fp=lambda p:tuple(sorted(map(flip,p)))
    C1=frozenset(map(flip, set(c for c,_ in D1)|set(nodecuts)))
    C2=frozenset(fp(p) for p,_ in D2)
    if code and size(code)<=Q1 and good(((code,0,False),)): return None
    return (code, C1, C2, '('+w+')')
def split(f):
    out=[];d=0;s=0
    for i,ch in enumerate(f):
        d+=1 if ch=='(' else -1
        if d==0: out.append(f[s:i+1]); s=i+1
    return out
# kinds are merged only when identical, so a repeating step found below is a real family of trees
def dom(a,b): return a==b
def sdom(a,b): return a[:4]==b[:4]
def add(lst,s,d):
    for t in lst:
        if d(t,s): return False
    lst.append(s); return True
states={0:[((),0,frozenset(),frozenset(),'')]}; allst=[states[0][0]]; types={}; allty=[]
last=0; t0=time.time()
for s in range(MAX):
    if s:
        states[s]=[]
        for c in range(1,s+1):
            for ty in types.get(c,[]):
                for st in states.get(s-c,[]):
                    n=combine(st,ty)
                    if n is not None and add(allst,n,sdom): states[s].append(n)
    types[s+1]=[]
    for st in states[s]:
        t=plant(st)
        if t is not None and add(allty,t,dom): types[s+1].append(t)
    if states[s] or types[s+1]: last=s
    if s%5==0 or states[s]:
        ex=states[s][0][4] if states[s] else ''
        print(f"size {s}: new states {len(states[s])} new types {len(types[s+1])}  totals {len(allst)} {len(allty)}  checks {good.cache_info().currsize}  {ex[:90]}  t={time.time()-t0:.0f}s",flush=True)
    if s>2*last+2:
        print(f"saturated: {len(allst)} node states, {len(allty)} branch types, none new after {last} edges",flush=True)
        break
else: sys.exit("not saturated")
# pumping check: a cycle means arbitrarily large trees with no piece
idx=lambda lst,x,d: next(i for i,t in enumerate(lst) if d(t,x))
G={}
for i,st in enumerate(allst):
    t=plant(st)
    if t is not None: G.setdefault(('s',i),set()).add(('t',idx(allty,t,dom)))
    for j,ty in enumerate(allty):
        n=combine(st,ty)
        if n is not None:
            m=('s',idx(allst,n,sdom))
            G.setdefault(('s',i),set()).add(m); G.setdefault(('t',j),set()).add(m)
sys.setrecursionlimit(100000); seen={}; 
def size_of(v):   # largest number of edges of a tree mapped to v; raises on a cycle
    pass
colour={}
stack=[]
def dfs(v):
    colour[v]=1; stack.append(v)
    for u in G.get(v,()):
        if colour.get(u)==1:
            cyc=stack[stack.index(u):]
            print("NOT CLOSED: a repeating step through", len(cyc), "kinds:")
            for kind,i in cyc: print(" ", "node" if kind=='s' else "branch", (allst[i][4] if kind=='s' else allty[i][3]) or "(bare node)", "" if kind=='t' else "small-children %s big %d" % (allst[i][0], allst[i][1]))
            sys.exit(1)
        if u not in colour: dfs(u)
    stack.pop(); colour[v]=2
for v in list(G):
    if v not in colour: dfs(v)
print(f"CLOSED k={k} Q1={Q1} Q2={Q2}: no repeating step; every large tree has a piece (checks {good.cache_info().currsize})")
